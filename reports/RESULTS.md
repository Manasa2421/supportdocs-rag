# SupportDocs RAG — Project Results

## Purpose
Built an AI-assisted personal project that answers questions using
public Python documentation.

## Tools
Python, Ollama, Streamlit, embeddings and cosine-similarity search.
Embeddings are stored in a local JSON index.

## Baseline setup
- Documents: 10 public Python documentation pages.
- Indexed chunks: 194.
- Chunk size: 160 words.
- Chunk overlap: 0 words.
- Embedding model: nomic-embed-text:v1.5.
- Answer model: llama3.2:1b.

## Measured results
- Evaluation: 20 test questions.
- Document hit rate among the top 5 retrieved chunks: 100%.
- Average retrieval time: approximately 29 milliseconds.
- Average retrieval plus answer-generation time: 3.94 seconds.
- p95 retrieval plus answer-generation time: 6.55 seconds.

## Answer-quality review
A strict AI-assisted review of the 20 generated answers found:
- Fully supported answers: 5/20.
- Correct and sufficient whole answers: 3/20.
- Answers passing the citation check: 3/20.

These ratings have not been independently human-validated.
Some answers began correctly but added incorrect information.

## What I learned
Finding the expected document does not guarantee a correct answer.
Retrieval quality, answer correctness and citation quality must
be checked separately.

## Limitations
This is a small local experiment using AI-drafted questions.
The 100% score measures document retrieval, not answer accuracy.
No improvement from the candidate version has been established.
These are personal-project results, not Lenovo work metrics.

## Next improvement
Compare the candidate answers with the baseline, investigate
generation errors, and evaluate future changes on fresh questions.