"""Offline behavior tests. Fake embeddings here are NOT project metrics."""
import contextlib
import io
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
import rag


class PipelineTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.patches = [patch.object(rag, name, self.root / folder) for name, folder in
                        [('DATA', 'data'), ('INDEX', 'indexes'), ('REPORTS', 'reports')]]
        self.patches += [patch.object(rag, 'model_digest', return_value='test-model'),
                         patch.object(rag, 'embeddings', side_effect=lambda texts, query=False: [[1., 0.] for _ in texts])]
        for item in self.patches:
            item.start()
        self.output = contextlib.redirect_stdout(io.StringIO())
        self.output.__enter__()
        self.doc('a', 'first document ' * 170)

    def tearDown(self):
        self.output.__exit__(None, None, None)
        for item in reversed(self.patches):
            item.stop()
        self.temp.cleanup()

    def doc(self, name, text):
        rag.write_json(rag.DATA / (name + '.json'), {'id': name, 'title': name, 'url': 'https://example.com/' + name, 'text': text})

    def test_repeat_run_reuses_embeddings(self):
        first = rag.build('baseline')
        rag.embeddings.reset_mock()
        second = rag.build('baseline')
        self.assertEqual(first, second)
        rag.embeddings.assert_not_called()

    def test_changed_document_replaces_old_chunks(self):
        rag.build('baseline')
        self.doc('a', 'replacement text')
        result = rag.build('baseline')
        self.assertEqual(result['documents']['a']['chunks'], ['replacement text'])

    def test_duplicate_removed_and_deleted_document_removed(self):
        self.doc('b', 'first document ' * 170)
        self.doc('c', 'different content')
        result = rag.build('baseline')
        self.assertEqual(set(result['documents']), {'a', 'c'})
        (rag.DATA / 'c.json').unlink()
        result = rag.build('baseline')
        self.assertEqual(set(result['documents']), {'a'})

    def test_stale_index_rejected(self):
        rag.build('baseline')
        self.doc('a', 'changed')
        with self.assertRaisesRegex(ValueError, 'Documents changed'):
            rag.load_index('baseline')

    def test_config_change_reembeds(self):
        rag.build('baseline')
        rag.embeddings.reset_mock()
        with patch.dict(rag.CONFIGS, {'baseline': {'words': 80, 'overlap': 10}}):
            rag.build('baseline')
        self.assertTrue(rag.embeddings.called)

    def test_chunking_preserves_words(self):
        text = ' '.join(str(i) for i in range(400))
        result = rag.chunks(text, 160, 40)
        self.assertEqual(set(' '.join(result).split()), set(text.split()))
        self.assertEqual(result[0].split()[-40:], result[1].split()[:40])

    def test_parser_excludes_navigation(self):
        parser = rag.MainText()
        parser.feed('<nav>wrong</nav><div role="main"><h1>Title</h1><div><p>Correct text</p></div></div><footer>wrong</footer>')
        self.assertIn('Correct text', parser.text())
        self.assertNotIn('wrong', parser.text())

    def test_comparison_rejects_changed_questions(self):
        a = self.root / 'a.json'
        b = self.root / 'b.json'
        rag.write_json(a, {'corpus_hash': 'same', 'questions_hash': 'one', 'split': 'test'})
        rag.write_json(b, {'corpus_hash': 'same', 'questions_hash': 'two', 'split': 'test'})
        with self.assertRaisesRegex(ValueError, 'questions_hash'):
            rag.compare(a, b)


if __name__ == '__main__':
    unittest.main()
