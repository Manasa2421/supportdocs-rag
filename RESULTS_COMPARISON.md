# SupportDocs RAG — Baseline and Candidate Results

## Project scope

AI-assisted personal prototype using Python, Ollama and Streamlit over public Python documentation. A local JSON index stores normalized embeddings, searched with cosine similarity. This is not Lenovo production work. Earlier ingestion evidence recorded 10 source pages and 194 baseline chunks; the candidate chunk count is not available in the uploaded evaluation report.

## Recorded comparison

| Metric | Baseline | Candidate |
| --- | --- | --- |
| Chunk size / overlap | 160 words / 0 | 160 words / 40 |
| Test questions | 20 | 20 |
| Document hit among top 5 chunks | 20/20 (100%) | 20/20 (100%) |
| Fully supported whole answers, AI review | 5/20 (25%) | 9/20 (45%) |
| Correct and sufficient whole answers, AI review | 3/20 (15%) | 9/20 (45%) |
| Passed citation check, AI review | 3/20 (15%) | 3/20 (15%) |
| Mean retrieval | 28.92 ms | 34.38 ms |
| p95 retrieval | 34.49 ms | 36.12 ms |
| Mean retrieval plus generation | 3.94 s | 3.37 s |
| p95 retrieval plus generation | 6.55 s | 6.67 s |

Corpus hash, question hash, embedding-model digest, generation-model digest and test split match. The recorded chunking change is the addition of 40-word overlap. Per-question hits and timing aggregates were recomputed and agree with the stored reports. The files do not contain a full code/prompt/runtime fingerprint; matching recorded metadata does not prove all conditions were identical.

The candidate has six more answers passing correctness overall: seven gains and one regression (q03). This is a 30-percentage-point difference in a single AI-assisted comparison, not a validated general accuracy improvement. Retrieval is tied. Citation pass rate is tied, although the passing questions differ. The candidate has a lower observed mean generation-inclusive duration but a slightly higher p95 and slower mean retrieval. These different-date runs do not establish a general performance speedup.

## Review method and limitations

Reviewer: ChatGPT, 2026-11-28. Human validation is pending. The same strict whole-response rubric as the baseline review was used. Any material unsupported or incorrect claim, invalid presented code example, or missing essential answer step can fail the entire answer, even when its opening sentence is correct. A citation pass requires numbered references supporting their associated claims; missing citations count as no. Support, correctness and citations are assessed separately. The baseline q28 and candidate q28 both fail because their try suites contain comments only, despite correct core class definitions.

Some judgments are borderline and are documented in the CSV. q07 passes because triple quotes answer the question correctly; its newline placement wording could be clearer. q19 assumes the surrounding fib example from the source. q20's extra sentence is treated as vague rather than a material error. q23's efficiency language is treated as qualitative maintenance commentary rather than a performance claim. Reviewer disagreement could change these small-sample percentages.

No output was rewritten before scoring. Suggested improvements are not measured fixes. There are no clean abstentions: q08 admits insufficient evidence then speculates. q12 repeats source labels; q15 and q40 end with incomplete code. Stop reasons were not logged, so the cause of incomplete output is unconfirmed.

## Conclusion

The candidate is more promising for further development on this reviewed sample, but 11 of 20 answers still fail the strict correctness check. It is not a reliable general-purpose support assistant yet. Keep both versions and their evidence. This is a retrospective assessment, not a claim that candidate was selected before the test was inspected.

## Question-by-question candidate review

### q03 — How do I exit the interactive Python interpreter?

Supported: no; correct/sufficient: no; citations: no.

Fails: passage [1] identifies Control-P as a line-editing check, not an exit shortcut. quit() is supported, but the additional incorrect instruction makes the whole answer fail. exit() is not established by these excerpts. No numbered citations.

### q04 — How do I run a Python module as a script from the command line?

Supported: no; correct/sufficient: no; citations: no.

Fails: python -m syntax is correct, but defining add() does not call it or print results; python -m math_utils add 2 3 does not automatically invoke add.py or its function. Passages [1] and [3] support module execution, not this invented example. No numbered citations.

### q07 — How can I write a string over multiple lines?

Supported: yes; correct/sufficient: yes; citations: no.

Passes support and correctness: [2] and [5] support triple-quoted multiline literals; [2] also supports newline escapes. The phrase at the end is imprecise (a trailing newline terminates a line rather than placing further text on another line), but the triple-quote method directly answers the question. No numbered citations.

### q08 — What happens if I try to change a character inside a string?

Supported: no; correct/sufficient: no; citations: no.

Fails: acknowledges that the excerpts lack the relevant information, then speculates about error or unexpected behavior. The returned introduction passage [5] concerns multiline literals, not immutability/item assignment. This is not a clean abstention and does not sufficiently answer the question. No citations.

### q11 — When does the else clause of a for loop run?

Supported: no; correct/sufficient: no; citations: no.

Fails: the claim regardless of whether a break occurred directly contradicts passage [1], which says break skips else. No citations.

### q12 — Why can a mutable default argument cause unexpected results?

Supported: no; correct/sufficient: no; citations: no.

Fails: [1] states the default is evaluated at definition time; the answer says the list is created when the first call occurs. It explains accumulation partly correctly but contains that material timing error and a long repetition loop. Citation [1] does not support its creation-time claim.

### q15 — How do I iterate over dictionary keys and values together?

Supported: no; correct/sufficient: no; citations: no.

Fails: the items() loop is useful, but items() returns a view rather than an iterator. The join() suggestion is unsupported and absent from its own example. The last code block is unfinished. Citations do not support all attributed claims.

### q16 — Why is collections.deque preferable to a list for a queue?

Supported: yes; correct/sufficient: yes; citations: yes.

Passes all checks: correctly explains fast operations at both deque ends and slow list-front operations requiring shifts. Citation [1] directly supports the explanation.

### q19 — How can code run only when a module is executed as a script?

Supported: yes; correct/sufficient: yes; citations: no.

Passes support and correctness: [1] and [4] show the __main__ guard and the same fib/sys.argv example. The example assumes fib exists and an argument is supplied, as in the source context. No claim that the if itself imports the module. No numbered citations.

### q20 — What are relative imports inside packages?

Supported: yes; correct/sufficient: yes; citations: no.

Passes support and correctness: [1]-[2] establish leading dots for current/parent package references. The second sentence is vague and unnecessary but is treated as imprecise phrasing rather than a materially false procedural claim; remove it in a future answer. No numbered citations.

### q23 — Why should I open a file using a with statement?

Supported: yes; correct/sufficient: yes; citations: no.

Passes support and correctness: [1], [2] and [5] support automatic cleanup even on exceptions, avoiding indefinitely open files, and shorter code than explicit try/finally. Readability/efficiency is interpreted as qualitative code-maintenance commentary, not a measured speed claim. No numbered citations.

### q24 — What does opening a file in w mode do to existing contents?

Supported: no; correct/sufficient: no; citations: no.

Fails: [1] explicitly states that w erases an existing file; the answer instead describes a/append mode and says contents are unaffected. No citations.

### q27 — When does the finally clause execute?

Supported: yes; correct/sufficient: yes; citations: no.

Passes support and correctness: [1]-[3] support execution of finally as the try statement completes, whether or not an exception occurs. Concise and sufficient for the question. No numbered citations.

### q28 — How do I define a custom exception class?

Supported: no; correct/sufficient: no; citations: no.

Fails under the same strict code-example rule used for baseline: the basic Exception subclass is correct and supported by [2], but the try suites contain comments only and are invalid Python. Additional attributes are permitted; they do not repair the invalid examples. No citations.

### q31 — How can a subclass override a method?

Supported: no; correct/sufficient: no; citations: no.

Fails: claims an identical signature/return type and access to the same variables are required/guaranteed. Python overriding does not impose those requirements; [5] even shows an overriding method with a changed signature. Repeated citations do not support these claims.

### q32 — How does yield work in a generator?

Supported: no; correct/sufficient: no; citations: no.

Fails: mixes a class iterator example into generic generator behavior, incorrectly says __iter__ resumes execution, and assumes a decrementing index for all generators. [1]-[2] support resumption by next()/__next__ and saved state. No citations.

### q35 — What does the glob module do?

Supported: yes; correct/sufficient: yes; citations: yes.

Passes all checks: correct concise explanation of wildcard file searches, supported by citation [1].

### q36 — How can doctest check examples inside documentation strings?

Supported: yes; correct/sufficient: yes; citations: yes.

Passes all checks: identifies doctest.testmod() as the function validating examples embedded in module docstrings, directly supported by [1]. This supplies the execution step missing from baseline.

### q39 — How do I activate a virtual environment on a Mac?

Supported: yes; correct/sufficient: yes; citations: no.

Passes support and correctness: correctly gives source tutorial-env/bin/activate and explains activation, all supported by [1]-[2]. No numbered citations.

### q40 — How can I save installed package versions and install them elsewhere?

Supported: no; correct/sufficient: no; citations: no.

Fails: does not give the complete freeze-to-file/install-from-file workflow. Copies a malformed Requires field from flattened source text; mixes package details with workflow instructions and ends with an unfinished code fence. [2] is introductory background and does not support its attributed installation command. [3] contains install -r, but the overall claims/citations remain insufficient.

## Recommended next work

1. Save these comparison files in the existing project; preserve both original JSONs.
2. Check the AI review yourself, especially borderline judgments, and record any changed rating with a reason.
3. Document the comparison as an experiment. Do not claim 100% answer accuracy, production reliability, user adoption or Lenovo impact.
4. Improve concise source-based answer generation and citation behavior using development questions. Preserve a version before changing it. To diagnose failures, log the exact prompt, model options, stop reason and token counts in future reports.
5. Use the inspected questions as regression checks. For a new final score after tuning on these failures, create genuinely new source-reviewed questions. Do not relabel the same inspected set as unseen.

## Resume wording supported now

**SupportDocs RAG Assistant — Personal Project**  
Python, Ollama, Streamlit, embeddings, cosine-similarity search, RAG evaluation

- Built and evaluated a local RAG prototype over 10 public Python documentation pages, indexing 194 baseline chunks with source metadata, deduplication and incremental ingestion.
- Compared non-overlapping and overlapping chunking on 20 test questions, measuring 100% document hit rate@5 for both configurations and auditing answer grounding and citations through AI-assisted review.

Optional more detailed experiment wording, only with the limitation retained: Compared 0- and 40-word overlap, observing whole-answer correctness rise from 3/20 to 9/20 in a strict AI-assisted review of one saved run per configuration. Avoid presenting this as independently validated accuracy or a universal effect of overlap.

The 194 count is baseline only. No candidate chunk count or storage-cost reduction is inferred. The test set was AI-drafted and the corpus is small. Describe your own contributions and AI assistance honestly.

## Evidence files

Baseline: `eval_baseline_test_20261127T202124_222941Z.json`  
Candidate: `eval_candidate_test_20261125T053423_566565Z.json`

See comparison_summary.json for exact hashes, model digests, full timing values and paired gains/losses. Original question text and answers are preserved in candidate_ai_review.csv; source passages remain in the uploaded JSONs.
