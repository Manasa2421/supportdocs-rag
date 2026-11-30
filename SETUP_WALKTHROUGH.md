# SupportDocs RAG Assistant — Manasa's project walkthrough

Build a small local assistant over 10 official Python tutorial pages. Measure real document counts, chunk counts, retrieval quality, incremental ingestion, and answer latency. Start with 10 pages so setup is manageable; expand later if useful. Ten source pages count as ten documents, regardless of how many chunks they produce.

This starter was prepared with AI assistance. Read and understand each component, review the dataset, run the experiments yourself, and explain your own changes honestly. Use measured results under **Projects**, not Lenovo experience. No measured RAG results are included in this starter.

## 1. Check your Mac

Open Apple menu → About This Mac. This walkthrough uses Ollama locally, which currently requires macOS Sonoma 14 or newer. Apple Silicon uses CPU/GPU; Intel Macs use CPU and may be slow. If macOS is older, share your version before following the local model steps. Python 3.11 or 3.12 is a good choice for this project. Leave a few GB free for model downloads and dependencies.

Open VS Code → Terminal → New Terminal and run:

```bash
python3 --version
sw_vers -productVersion
uname -m
```

If Python is missing or older than 3.10, install a current supported Python from https://www.python.org/downloads/macos/ and restart the terminal. If you already use Python 3.12, keep it.

## 2. Open this project

Unzip `supportdocs-rag-starter.zip`. In VS Code choose File → Open Folder → the extracted `supportdocs-rag` folder. Open a new integrated terminal. Its working directory should be that folder. Run `ls`; you should see `rag.py`, `app.py`, `questions.csv`, and this README.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

The core command-line pipeline uses Python's standard library. Streamlit is the only installed project dependency and is needed only for the web interface. In VS Code use Python: Select Interpreter and select `.venv/bin/python`.

## 3. Install and open Ollama

Download from https://ollama.com/download/mac, move Ollama to Applications, open it, and allow its command-line setup if prompted. Restart the VS Code terminal if `ollama` is not found, then activate `.venv` again.

```bash
ollama --version
ollama pull nomic-embed-text:v1.5
ollama pull llama3.2:1b
ollama list
```

`nomic-embed-text:v1.5` creates embeddings. `llama3.2:1b` generates answers. This is a deliberately small starting model: assess answer quality rather than assuming correctness. Model weights download once; inference runs locally, with no paid model API key. Downloads require internet. Do not change either model during your baseline/candidate comparison.

## 4. Download the documents

```bash
python rag.py download
```

This downloads 10 pages from the official Python 3.12 tutorial and extracts their main article text. Look in `data/`. Each JSON file includes title, source URL, download time, and extracted text. Open two files and check that the text is readable. The download command skips existing files, preserving your evaluation corpus.

The sources cover interpreter usage, introductory syntax, control flow, data structures, modules, file handling, exceptions, classes, the standard library, and virtual environments. Source links are in `sources.json`. These are HTML sources, not PDFs: do not claim PDF parsing for this version.

## 5. Build the baseline index

```bash
python rag.py build --variant baseline
```

The baseline uses fixed chunks of 160 whitespace-separated words and no overlap. Counts are words, not tokens. Each chunk is embedded with its document title. Embeddings are normalized and stored in a local JSON index; search uses cosine similarity. This is a small local vector index, not Pinecone/Chroma or a production database.

Keep Ollama open. The initial embedding run can take time; each completed document is printed. The command saves `indexes/baseline.json` plus a timestamped ingestion report under `reports/`. Read the report to find your actual documents, chunks, and processing duration.

## 6. Ask your first question

```bash
python rag.py ask "How do I create a virtual environment?"
```

The program retrieves five chunks and passes them to the local model. It asks the model to answer from those excerpts with numbered citations. Inspect the source text: citations and an instruction to abstain do not guarantee a correct or fully grounded answer.

For the web page:

```bash
python -m streamlit run app.py
```

Open the local URL printed in the terminal, normally http://localhost:8501. Ask a question and expand the retrieved sources. Stop the app with Control+C before running more commands in that terminal, or use another terminal with the virtual environment activated.

## 7. Review your evaluation questions BEFORE scoring

Open `questions.csv` in VS Code or a spreadsheet app. It contains 40 AI-drafted questions: 20 `dev` questions for experiments and 20 `test` questions for the final comparison. They are not an independent benchmark or real user feedback.

For each row:

1. Open the corresponding page from `sources.json` and find the `section_hint`.
2. Confirm that the document really answers the question. Check the local downloaded text too.
3. Correct ambiguous questions or missing alternative sources before evaluating. Use `|` between multiple acceptable document IDs.
4. Add a short `evidence_note` in your own words, identifying the section and what it establishes.
5. Set `verified` from `no` to `yes` only after checking it. Save as CSV, preserving the column names and split.

The script intentionally refuses to score unreviewed questions. Do not mark all rows yes without reading them. Freeze the question set and documents after review. Avoid near-duplicate dev/test questions if you add or rewrite questions. Do not inspect test failures while choosing settings.

## 8. Measure your baseline on the practice questions

```bash
python rag.py evaluate --variant baseline --split dev
```

Open the new `reports/eval_baseline_dev_...json`. Each row contains the question, retrieved text, source IDs, hit/miss, and timing.

Metric: document hit rate@5 = questions whose labeled document occurs among the top five retrieved CHUNKS ÷ questions evaluated × 100. Multiple chunks may be from the same document. This is a broad source-document metric, not passage relevance, answer accuracy, or hallucination rate. With only ten documents it may be easy to score highly; disclose corpus and test size. Inspect whether the actual answer passage was retrieved, even on document-level hits.

## 9. Test one change

The starter candidate adds 40 words of overlap while retaining the 160-word chunk size, embedding model, title metadata, and ranking method. The question is whether overlap preserves answer context across boundaries. Overlap can help, have no effect, or worsen results by filling the top five with similar chunks.

```bash
python rag.py build --variant candidate
python rag.py evaluate --variant candidate --split dev
```

Compare the development reports. Inspect failures, read the chunking function, and write down your reasoning. If you try a different candidate, change only its entry in `CONFIGS` in `rag.py`, rebuild, and keep every report. Preserve the baseline configuration. Do not seek a particular percentage.

## 10. Run the final comparison

Once your candidate is chosen, freeze it. Run both versions on the same held-out questions:

```bash
python rag.py evaluate --variant baseline --split test
python rag.py evaluate --variant candidate --split test
```

Use the exact paths printed by those commands:

```bash
python rag.py compare reports/BASELINE_TEST_FILENAME.json reports/CANDIDATE_TEST_FILENAME.json
```

The uppercase names above are placeholders; replace them with actual filenames. The command checks corpus, question, split, and embedding model identity. It reports percentage-point change. If the candidate is worse or tied, report that honestly and retain the better setting. After tuning on this test set it is no longer held out; create a new reviewed set for another final evaluation.

For a less forgiving follow-up, label answer-containing passages and measure passage hits, expand topic coverage, add genuinely unanswerable questions to a separate abstention test, and have someone else review the labels. Do not mix unanswerable questions into the source-hit denominator.

## 11. Verify incremental ingestion

```bash
python rag.py build --variant baseline
```

With unchanged documents and the same model/configuration, the report should show all indexed documents skipped and zero re-embedded documents. Counts describe this run, not hypothetical production traffic.

Now test changes one at a time in a COPY of the project, to avoid changing your frozen evaluation corpus:

- Duplicate: duplicate a JSON file and change its `id` to a unique value while keeping `text` unchanged. Rebuild. Check `duplicate_documents_skipped` and that the chunk count does not grow for the duplicate.
- Edit: modify one original document's text (label it as a synthetic test fixture). Rebuild. Check that one document was processed and old chunks were replaced.
- Delete: remove a document file from the copied `data/`. Rebuild. Check `removed_document_ids` and that its chunks disappeared.
- Add: create a valid JSON document with a new ID, title, URL and unique text. Rebuild and check that only that document was embedded.

Do not claim validation failures were quarantined: this starter rejects malformed document records and stops the run. Deleted files are removed from the local index; the downloader does not monitor websites for deleted pages.

For a timing comparison, in the copied project first build the original corpus, then make one defined update. Warm the embedding model with a query. Measure the incremental update, then run a full build against that SAME updated corpus:

```bash
python rag.py build --variant baseline
python rag.py build --variant baseline --full
```

Compare the two timestamped ingestion reports and describe exactly how many files changed. Repeat the controlled scenario if needed to assess timing variation; alternate order across repeats and record hardware/cache conditions. A no-change rerun and a full rebuild perform different workloads: call it a no-change rerun saving, not a universal speedup. Timing excludes source downloads. Keep correctness checks as well as durations.

## 12. Review answer quality and latency

After choosing your final version, generate answers for its test questions (substitute baseline if baseline won):

```bash
python rag.py evaluate --variant candidate --split test --answers
```

This can take substantially longer than retrieval-only evaluation. The report includes average/p95 completed-answer latency with model warm-up excluded; it is serial local testing, not production concurrency or uptime. It also creates a CSV with blank review columns. Read each answer AND its retrieved excerpts in the JSON. Mark separately whether it answers the question, whether every factual claim is supported, and whether the cited excerpts support the claims. A refusal is not a correct answer when the requested answer exists. Do not score the model with itself and present that as human review.

Fully supported answer percentage = yes rows ÷ all reviewed answers × 100. Also report answer correctness/completeness and refusal counts so short refusals cannot inflate apparent quality. Keep notes about failures.

## 13. Save and understand your work

Run offline behavior checks:

```bash
python -m unittest -v
python -m pip freeze > requirements-lock.txt
ollama list > model-versions.txt
```

The tests use fake embeddings solely to test update/deletion/deduplication logic. Test outputs are not model quality scores. Preserve `rag.py`, `sources.json`, your reviewed questions, the chosen configuration, exact dependency/model versions, and the relevant reports. Keep a private copy of the downloaded corpus and indexes so future website changes do not alter your experiment.

Before uploading a repository, review its contents. `data/` and `indexes/` are excluded from Git to avoid committing bulky source copies. This starter includes only a source download script, not third-party document copies. Respect Python documentation attribution and license if you redistribute source material. Do not add employer documents.

Write a short RESULTS.md explaining purpose, architecture, your changes, test conditions, measured results, limitations, and what you would improve. Use only tools actually present here in the skills list: Python, embeddings, cosine similarity, RAG, Streamlit, Ollama, evaluation, and incremental ingestion. Add LangChain/FastAPI only after implementing them yourself.

## 14. Write your resume bullets AFTER the measurements

- Built a local RAG assistant over **[actual document count] public Python guides**, indexing **[actual chunk count] chunks** with source metadata, document deduplication and incremental ingestion.
- Evaluated **[N] held-out questions**, achieving **[measured]% document hit rate@5**; **[if improved: raised it from A% to B% by the actual change]**.

If quality does not improve, describe the comparison and supported final result without an improvement claim. A small personal-project benchmark is not enterprise scale, production adoption, or Lenovo performance.

## Common fixes

| Symptom | Action |
|---|---|
| `python` not found | Activate `.venv`; use `python3` to create it first. |
| `ollama` not found | Open the Ollama application, finish CLI setup, and restart the terminal. |
| Connection refused | Open Ollama; its local API must be running. |
| Model missing | Run the matching `ollama pull` command. |
| Embedding input too long | Reduce chunk words in BOTH configurations, rebuild, and rerun evaluation; do not silently truncate. |
| Questions not reviewed | Read the sources, add evidence notes, and mark the reviewed rows yes. |
| Documents changed | Rebuild the affected indexes; use identical corpus snapshots for comparisons. |
| Download certificate error | If using python.org's Mac installer, run its bundled Install Certificates.command, then retry. Do not disable HTTPS verification. |
| Answers slow or poor | Start with one question, close heavy apps, record hardware, and review retrieved chunks. A small local model has limitations. |

## Official references

- Ollama Mac requirements: https://docs.ollama.com/macos
- Embeddings endpoint: https://docs.ollama.com/api/embed
- Chat endpoint: https://docs.ollama.com/api/chat
- Embedding model: https://ollama.com/library/nomic-embed-text
- Nomic task prefixes: https://huggingface.co/nomic-ai/nomic-embed-text-v1.5
- Answer model: https://ollama.com/library/llama3.2:1b
- Streamlit setup: https://docs.streamlit.io/get-started/installation/command-line
- Python source documentation: https://docs.python.org/3.12/tutorial/index.html
## Known limitations

This is a local personal prototype using public Python documentation.

Retrieving the expected document does not guarantee a correct answer.
In a live check, both configurations incorrectly labeled the Unix/macOS
virtual-environment activation command as a Windows command.

Evaluation results use a small question set and AI-assisted answer review.
Users should check the retrieved passages before following generated instructions.