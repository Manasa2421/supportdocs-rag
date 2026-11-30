# SupportDocs baseline review

Source: `eval_baseline_test_20261127T202124_222941Z.json`

Review date: 2026-11-28. Reviewer: ChatGPT. This is a single AI-assisted review of the supplied answers against their five retrieved passages; independent human validation is pending. The source JSON was not edited. The CSV preserves every original question and generated answer. Suggested reference answers are separate guidance, not improved model outputs or measured results.

## Findings

| Metric | Result | Meaning |
| --- | --- | --- |
| Document hit rate among top 5 chunks | 20/20 = 100% | Recomputed from expected document IDs and retrieved IDs |
| Fully supported whole answers | 5/20 = 25% | AI-assisted rubric; IDs q03, q20, q35, q36, q39 |
| Correct and sufficient whole answers | 3/20 = 15% | AI-assisted rubric; IDs q03, q20, q35 |
| Passed citation check | 3/20 = 15% | AI-assisted rubric; IDs q03, q36, q39 |
| Passed all three checks | 1/20 = 5% | q03; derived diagnostic, not an independent metric |
| Mean retrieval time | 28.92 ms | Warm, serial local test |
| p95 retrieval time | 34.49 ms | Nearest-rank p95 over 20 queries |
| Mean completed-answer time | 3.94 seconds | Includes retrieval plus generation |
| p95 completed-answer time | 6.55 seconds | Includes retrieval plus generation; not production API latency |

Timing aggregates were recomputed from per-question durations and match the report. No before/after improvement can be established from this baseline report alone. The original build screenshot showed 10 documents and 194 baseline chunks; those counts are prior-session ingestion evidence, not counts encoded in this evaluation report.

## Rubric used

This review uses binary, whole-response judgments. It is intentionally stricter than checking whether the first sentence mentions the right concept. These percentages are reviewer judgments, not objective benchmark accuracy or an independently validated score.

- **Fully supported:** all material factual/procedural claims and examples follow from the retrieved passages or valid direct applications of them. Unsupported additions, contradictions and invalid claimed code behavior fail. Citation presence is scored separately. An answer may be grounded but irrelevant or incomplete.
- **Correct and sufficient:** the full response answers the question without material factual errors, misleading instructions or invalid presented code examples. Some answers start correctly but fail due to later errors. Comment-only try suites in q28 count as invalid code under this rubric; the basic exception class definition is correct.
- **Citation check:** at least one numbered evidence citation is present, all cited numbers refer to this answer's ranked passages, and attributed claims are supported. A source list without in-answer references does not pass. An irrelevant answer can still cite its irrelevant text correctly; q39 demonstrates this. This is a whole-answer check, not a per-citation precision calculation.
- Missing citations count as no rather than being excluded from the denominator. None of the 20 answers is an explicit abstention; q16 hedges but still answers.
- q36 is supported but insufficient: it describes preparing docstrings without explaining running/comparing examples. q20 passes despite its generic syntax because the following sentence correctly explains leading dots. Human reviewers can reasonably disagree on borderline cases; preserve any changed rating and reason.

## What went wrong

Retrieval of the correct document is a broad measure: q08 retrieves the introduction page, but the returned excerpt discusses multiline strings rather than item assignment. Other questions retrieve useful evidence and the generator still contradicts it: q11 says break does not prevent loop else; q32 says exhausted generators return None. q39 retrieves the Mac activation command first but emits creation/background text instead. Several responses cite unrelated passages or add unsupported details after a correct beginning.

Answers q08, q32 and q39 visibly end mid-sentence. The starter's output cap is one possible explanation, but this JSON does not record a stop reason or token counts, so truncation due to that cap is not established. The 1B model is a plausible contributor, not a proven causal diagnosis.

## Ratings and explanations

### q03: How do I exit the interactive Python interpreter?

Supported: **yes**; correct/sufficient: **yes**; citations: **yes**.

EOF shortcuts are supported by passage [1]; quit() is supported by [2]. The command text is awkwardly formatted but the instructions are sufficient.

Suggested reference answer (not a model rerun): Use quit(), or send EOF at the primary prompt: Control-D on Unix/macOS or Control-Z on Windows. [1][2]

### q04: How do I run a Python module as a script from the command line?

Supported: **no**; correct/sufficient: **no**; citations: **no**.

Passage [1] supports python -m module. The answer invents --module and says merely defining add() prints its result. Its python -i example also omits the example.py filename. No numbered evidence citations.

Suggested reference answer (not a model rerun): Run python -m example to execute the module named example. Function definitions alone do not call the functions. Use python -i example.py if you want an interactive session after running that script. [1]

### q07: How can I write a string over multiple lines?

Supported: **no**; correct/sufficient: **no**; citations: **no**.

Passage [2] supports triple-quoted strings, but examples are single-line strings. end="" suppresses a trailing newline; the answer claims it adds one. Several citations refer to passages that do not support their claims.

Suggested reference answer (not a model rerun): Use triple-quoted string literals to include actual line breaks, for example s = """first line
second line""". [2]

### q08: What happens if I try to change a character inside a string?

Supported: **no**; correct/sufficient: **no**; citations: **no**.

String immutability is the correct core concept, but none of the five retrieved passages explicitly establishes the item-assignment error. The example computes xello, not xxello; output visibly ends mid-sentence. Citations do not support those claims.

Suggested reference answer (not a model rerun): Correct concept for a future answer: strings are immutable; item assignment raises TypeError. Construct a new string instead. This run needs the actual immutability passage before citing that claim. Its slice example evaluates to xello.

### q11: When does the else clause of a for loop run?

Supported: **no**; correct/sufficient: **no**; citations: **no**.

The answer contradicts passage [1]: break skips loop else. It provides no numbered citation.

Suggested reference answer (not a model rerun): A for-loop else runs when iteration finishes normally without break; a return or raised exception also skips it. [1]

### q12: Why can a mutable default argument cause unexpected results?

Supported: **no**; correct/sufficient: **no**; citations: **no**.

Passage [1] supports evaluation once at definition and reuse across calls. The answer substitutes an unsupported thread-safety explanation and unrelated inheritance text. [2]-[5] do not support the attributed claims.

Suggested reference answer (not a model rerun): A mutable default is created once and reused. Mutations can therefore persist into later calls that omit that argument. [1]

### q15: How do I iterate over dictionary keys and values together?

Supported: **no**; correct/sufficient: **no**; citations: **no**.

The items() loop is correct and supported by [1], but the get() alternative is incorrect and items() returns a view, not an iterator. No numbered citations.

Suggested reference answer (not a model rerun): Use for key, value in dictionary.items(): to iterate over each key/value pair. [1]

### q16: Why is collections.deque preferable to a list for a queue?

Supported: **no**; correct/sufficient: **no**; citations: **no**.

Passages [1]-[2] explain the reason explicitly. The answer wrongly says operations at the end of a list are slow; removing/inserting at the beginning requires shifting elements. No numbered citations.

Suggested reference answer (not a model rerun): deque supports fast appends and pops at both ends. Removing the front item of a list is slow because remaining elements must shift. [1][2]

### q19: How can code run only when a module is executed as a script?

Supported: **no**; correct/sufficient: **no**; citations: **no**.

Passage [1] supports the __main__ guard, but the answer incorrectly describes the if statement itself as importing the module. No numbered citation.

Suggested reference answer (not a model rerun): Put script-only code inside if __name__ == "__main__":. The guarded block runs when the module is the main program and is skipped on import. [1]

### q20: What are relative imports inside packages?

Supported: **yes**; correct/sufficient: **yes**; citations: **no**.

The explanation of the from-import form and leading dots follows passage [1] and sufficiently describes relative imports. The generic syntax would be clearer with a dotted example, but the next sentence supplies that distinction. No numbered citation.

Suggested reference answer (not a model rerun): Relative imports use leading dots to refer to the current package and its parents, such as from . import echo or from .. import formats. [1]

### q23: Why should I open a file using a with statement?

Supported: **no**; correct/sufficient: **no**; citations: **no**.

The cleanup explanation is supported by [1]-[2]. The fourth reason incorrectly attributes handling multiple unrelated exceptions to with; it appears to confuse the adjacent section heading with the cleanup section. No numbered citations.

Suggested reference answer (not a model rerun): Use with open(...) as f: so the file closes when the block ends, including when an exception occurs. [1][2]

### q24: What does opening a file in w mode do to existing contents?

Supported: **no**; correct/sufficient: **no**; citations: **no**.

The first sentence correctly says w erases existing contents, but it then conflates w with append mode and makes contradictory claims about preserving contents. Citations [1]-[5] do not support those conclusions.

Suggested reference answer (not a model rerun): Opening an existing file in w mode truncates its contents. Use a for appending instead. [1]

### q27: When does the finally clause execute?

Supported: **no**; correct/sufficient: **no**; citations: **no**.

The first part is mostly correct, but the second attributes loop-else behavior to finally. Passage [4] is about else, not finally. Overall citation check fails despite a supported quote from [2].

Suggested reference answer (not a model rerun): finally runs as the last task before the try statement completes, whether or not an exception occurred, including before a pending return, break or continue takes effect. [2][3]

### q28: How do I define a custom exception class?

Supported: **no**; correct/sufficient: **no**; citations: **no**.

The core Exception subclass and added-attributes idea are supported by [5], and the class definitions are useful. However, both try examples have only a comment as their body and cannot parse. Strict whole-answer/code-example checks fail; no numbered citations.

Suggested reference answer (not a model rerun): Define class CustomException(Exception): with pass as its body. Raise an instance with raise CustomException("message"). If illustrating try/except, include a real statement in the try suite. [5]

### q31: How can a subclass override a method?

Supported: **no**; correct/sufficient: **no**; citations: **no**.

Passage [1] supports overriding a method of the same name. Identical return types/signatures are not required by Python, and sound() = lambda self: "Woof!" is invalid syntax. Citation [2] does not establish that example.

Suggested reference answer (not a model rerun): Define a method with the same name in the subclass, for example def sound(self): return "Woof!" inside class Dog(Animal). [1]

### q32: How does yield work in a generator?

Supported: **no**; correct/sufficient: **no**; citations: **no**.

The answer confuses a class-based iterator with a generator and says exhaustion returns None. Passages [1]-[2] describe suspension/resumption, saved state and StopIteration. Other cited passages are unrelated; the answer ends mid-sentence.

Suggested reference answer (not a model rerun): yield produces a value and suspends execution while preserving state. The next next() call resumes after that yield; exhaustion raises StopIteration. [1][2]

### q35: What does the glob module do?

Supported: **yes**; correct/sufficient: **yes**; citations: **no**.

The concise description is supported by passage [1] and answers the question. It omits a numbered source citation.

Suggested reference answer (not a model rerun): glob finds pathnames matching wildcard patterns, such as glob.glob("*.py"). [1]

### q36: How can doctest check examples inside documentation strings?

Supported: **yes**; correct/sufficient: **no**; citations: **yes**.

The quoted preparation step and citation [1] are supported. The answer omits the essential execution/output-comparison step; merely inserting examples does not run doctest. Rated grounded but insufficient, not a factual contradiction.

Suggested reference answer (not a model rerun): Put interactive examples and expected output in docstrings, then run doctest.testmod() to execute and check them against the documented output. [1]

### q39: How do I activate a virtual environment on a Mac?

Supported: **yes**; correct/sufficient: **no**; citations: **yes**.

The text is supported by its cited passages [2]-[3], but it describes creation/background and omits the requested activation command present in [1]. It visibly ends mid-sentence. Supported irrelevant text is not a successful answer.

Suggested reference answer (not a model rerun): On macOS, activate the environment with source tutorial-env/bin/activate, substituting your environment directory name. [1]

### q40: How can I save installed package versions and install them elsewhere?

Supported: **no**; correct/sufficient: **no**; citations: **no**.

Passage [5] supports freeze and install -r, but the answer omits the install command and wrongly says upgrade does not remove the existing package; [3] shows uninstalling the older version. Citations [2], [4] and the final [5] do not support their associated claims.

Suggested reference answer (not a model rerun): Save versions with python -m pip freeze > requirements.txt; install them in another environment with python -m pip install -r requirements.txt. [5]

## Next steps on your Mac

1. Extract this ZIP. Open `BASELINE_REVIEW.md` to read the explanation. You do not need to change the original JSON or fill all review cells from scratch.
2. Copy `baseline_ai_review.csv` into Desktop/supportdocs-rag/reports. Keep its name so the review is clearly identified as AI-assisted. Read the judgments and compare them with the passages before claiming personal review.
3. Optionally run `python finish_project.py review-summary reports/baseline_ai_review.csv` in the existing activated project terminal. It should print 25%, 15%, 15%. Those numbers remain AI-assisted ratings unless you personally verify them. The helper's generic sentence describing manual ratings does not change the CSV's reviewer provenance.
4. Keep a copy of the original baseline JSON and this review as the baseline evidence. Do not replace original answers with suggested answers.
5. Share the candidate answer JSON `eval_candidate_test_20261125T053423_566565Z.json` and the final retrieval-comparison JSON to establish a before/after comparison. A screenshot of their filenames is not enough for quality review.
6. Before modifying code, preserve the current version. Use development questions for prompt/model experiments. Consider concise answers limited to the relevant passage, correctly numbered citations, and checking generated code examples. Model changes need new evaluation and timing; no improvement is assumed.
7. This test set has now been inspected. It can serve as a regression set, but create a new source-reviewed test set before claiming an unseen final score for changes motivated by these failures. Avoid merely rewording the same questions.

## Resume wording supported now

Personal project: **SupportDocs RAG Assistant**. Technologies evidenced by the project: Python, Ollama, Streamlit, embeddings, cosine-similarity search, evaluation and incremental ingestion. Do not label this implementation FastAPI, LangChain or a managed vector database unless those are subsequently implemented.

- Built and evaluated an AI-assisted local RAG prototype over 10 public Python documentation pages, creating a baseline index of 194 chunks with source metadata, deduplication and incremental ingestion.
- Measured 100% document hit rate among the top five retrieved chunks on a 20-question test set, with 3.94-second mean retrieval-plus-generation time; reviewed answer grounding and citations to identify generation failures.

The first bullet's counts come from the previously supplied ingestion screenshot. The second uses this uploaded evaluation; describe the answer review as AI-assisted in your documentation and interviews. For a shorter version, omit the review clause rather than calling it manual. No resume claim of 100% answer accuracy, improvement, production adoption, user time savings or Lenovo impact is supported. A ten-document AI-drafted dataset is a small portfolio experiment, not an independent enterprise benchmark.

## Evidence identity

Source SHA-256: `e99863c0c2fd629cba2b98e453d443d948633c53a42ded717febf90ebd51f823`

Corpus hash: `3feebfe957bf9aa55cf05b797f023a0cb6e758f118c5fa4e34641c7790f3265b`

Questions hash: `70a113337a97b903d15358875972fab9d5528a71df840f5ed0e1b523ed447619`

Embedding model: `nomic-embed-text:v1.5`; generator: `llama3.2:1b`. Chunking: 160 words, zero overlap. Exact model digests are preserved in baseline_review_summary.json.
