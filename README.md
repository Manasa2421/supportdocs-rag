# SupportDocs RAG Assistant

A local retrieval-augmented generation (RAG) assistant that answers questions over public Python documentation and shows the source passages behind every answer. It runs fully offline with Ollama, and every result below comes from a saved report in this repo.

**Why I built it:** to learn how a RAG system behaves end to end, measured rather than assumed. That means how chunking affects retrieval and answer quality, how to keep an index current without re-embedding everything, and where a small local model fails.

## At a glance

| | |
|---|---|
| Corpus | 10 pages of the official Python 3.12 tutorial (HTML) |
| Index | 194 chunks (baseline), 256 chunks (40-word overlap) |
| Embeddings | `nomic-embed-text:v1.5` via Ollama, normalized, cosine similarity |
| Answer model | `llama3.2:1b` via Ollama (local, no paid API) |
| Interface | Streamlit web app + command line |
| Evaluation | 20 test questions, document hit rate@5, AI-assisted answer review |

## How it works

```
Python docs (HTML) ──► download + text extraction ──► data/*.json
                                                          │
                            incremental ingestion ◄───────┘
              (content hash → skip duplicates; fingerprint → skip unchanged;
               removed files → drop their chunks)
                                                          │
                     160-word chunks (+ optional 40-word overlap)
                     title + chunk ──► embeddings ──► local JSON index
                                                          │
Question ──► embed ──► top-5 chunks by cosine similarity ──┤
                                                          ▼
                 llama3.2:1b answers from the excerpts with numbered citations
                                                          ▼
                 answer + retrieved source passages shown side by side
```

**Key design decisions**

- **Show the sources, not just the answer.** The app displays the retrieved passages next to each answer so a user can check it. A small local model makes mistakes, so this is a safety feature, not decoration.
- **Incremental ingestion by fingerprint.** Each document gets a fingerprint (id, title, URL, text). On rebuild, unchanged documents are reused, changed ones are re-embedded, duplicates (same normalized text under a different id) are skipped, and deleted files have their chunks removed. If the embedding model or chunking settings change, the index is rebuilt from scratch.
- **Change one variable at a time.** The chunking comparison changes only the overlap (0 vs. 40 words). The corpus, questions, embedding model and answer model are identical and recorded by hash in each report.
- **Separate dev and test questions.** Settings were explored on dev questions, and the final comparison ran on the test split.

## Results

### Retrieval and answer quality (20 test questions)

| Metric | Baseline (160 words, no overlap) | Candidate (160 words, 40-word overlap) |
|---|---|---|
| Expected document in top 5 chunks | 20/20 (100%) | 20/20 (100%) |
| Fully supported answers (AI-assisted review) | 5/20 | 9/20 |
| Correct and sufficient answers (AI-assisted review) | 3/20 | 9/20 |
| Passed citation check (AI-assisted review) | 3/20 | 3/20 |
| Mean retrieval time | 28.9 ms | 34.4 ms |
| Mean retrieval + generation time | 3.94 s | 3.37 s |

**What this shows:** retrieval was never the bottleneck. The right document came back every time in both setups. Overlap improved whole-answer quality in this review, but citations stayed weak and 11 of 20 candidate answers still failed a strict correctness check. The main limit is the 1B-parameter answer model and its citation behavior, not retrieval.

### Incremental ingestion (measured on a MacBook Air)

| Scenario | Documents re-embedded | Time |
|---|---|---|
| One document changed, incremental build | 1 (9 skipped) | 0.90 s |
| Same corpus, full rebuild | 10 | 7.12 s |
| Duplicate document added | 0 (1 duplicate skipped) | 0.08 s |
| Document deleted | 0 (chunks 194 → 188) | 0.10 s |

For a one-document change, incremental ingestion was about **8× faster** than a full rebuild. Timings cover local processing, embedding calls and the index write, and exclude downloads.

## Limitations

- **Small corpus and question set.** With only 10 documents, a 100% document hit rate is easy. Passage-level relevance would be a harder, more useful metric.
- **AI-assisted review.** Answer quality was judged by an AI reviewer against a strict rubric. Human validation is pending, and small-sample percentages could shift with a different reviewer.
- **The test questions were AI-drafted**, then checked against the source pages with AI assistance. They are not real user questions.
- **Weak citations.** Only 3 of 20 answers passed the citation check in either setup.
- **Not production software.** It uses a local JSON index (not a vector database) and a 1B model, and has no authentication or monitoring.
- In a live check, both setups labeled the macOS virtual-environment activation command as a Windows command. Always check the retrieved passages.

## Next steps

1. Improve the answer prompt for consistent numbered citations and clean "I don't know" answers. Evaluate it on a new, unseen question set.
2. Compare `llama3.2:1b` against a larger local model on the same questions.
3. Expand the corpus and measure passage-level hit rate.
4. Human-review the AI-judged answers.

## Run it

Requirements: macOS 14+, Python 3.11 or 3.12, [Ollama](https://ollama.com/download).

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt

ollama pull nomic-embed-text:v1.5
ollama pull llama3.2:1b

python rag.py download                         # fetch the 10 tutorial pages
python rag.py build --variant baseline         # build the index
python rag.py ask "How do I create a virtual environment?"
python -m streamlit run app.py                 # web app at http://localhost:8501
```

Evaluate and compare:

```bash
python rag.py evaluate --variant baseline --split test
python rag.py evaluate --variant candidate --split test
python rag.py compare reports/<baseline_report>.json reports/<candidate_report>.json
```

## Evidence

All numbers above come from files in `reports/`:

- `eval_baseline_test_*.json`, `eval_candidate_test_*.json`: retrieval results and timings
- `ingest_baseline_20261130*.json`: incremental, full, duplicate and delete ingestion runs
- `RESULTS_COMPARISON.md`: the full comparison, review method and per-question notes

## Notes

This is a personal learning project built with AI assistance for the starter code and the answer review. I ran the experiments and recorded the results; the question set was checked against the source pages with AI assistance. It is not affiliated with any employer's work.
