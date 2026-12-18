
REFLECTION OVERVIEW - my-ai-portfolio
=====================================

1. WHAT THE REPOSITORY CONTAINS
-------------------------------
1-prompt-templates
  - Three prompt tasks saved as Word files (mostly screenshots).
  - Task 1: structured prompt asking for an explanation of how a diode works
    (role, audience, 5 bullet points, one analogy, max 150 words, "if unsure,
    say so"), run in ChatGPT.
  - Task 2: Positive / Negative / Neutral feedback classification, run in
    Claude, first as a plain instruction and then with few-shot examples.
  - Task 3: a prompt asking for a poster for a digital accessories business.

2-ai-coding
  - SentimentAnalysis.ipynb: Hugging Face sentiment pipeline plus GPT-2 text
    generation.
  - Tokenizer.ipynb: tiktoken (cl100k_base) comparison of English, code and
    Tamil text.
  - textgenerator.ipynb: deterministic GPT-2 text generation (fixed seed,
    no sampling).

3-productivity
  - Email_generator.ipynb: rule-based result emails from marks and attendance.
  - spreadsheet_analysis.ipynb: pandas / matplotlib sales analysis by month
    and region.
  - Presentation_generation.ipynb: builds a 13-slide deck from a CSV with
    python-pptx.

4-ai-mini-project  (Research Abstract Topic Classifier)
  - Streamlit app (app.py) using openai/gpt-oss-20b through the Groq API.
  - Tags and summarises abstracts in batches of 5, validates the JSON, then
    writes a literature-survey paragraph and checks its citations.
  - generate_data.py builds a synthetic 62-paper dataset (with edge cases),
    prompts.md holds the prompts, test-log.md holds the test plan.


2. SUGGESTED OUTLINE FOR reflection.md
--------------------------------------
A. Overview
   One paragraph on the progression: prompting -> using AI to write code ->
   automating routine work -> a full app with guardrails.

B. What I learned, by section
   - Prompting: specific constraints (role, audience, format, word limit,
     "say so if unsure") gave tighter output than a bare question. Compare the
     one-line classification prompt with the few-shot version.
   - AI coding: tokenization is uneven across languages. In the notebook, the
     7-character Tamil word took 11 tokens, versus 7 tokens for a 25-character
     English sentence. This matters for cost and context length. Also note
     that the sentiment pipeline fell back to a default model (DistilBERT),
     which is why models and seeds should be pinned.
   - Productivity: plain pandas and rules are often better than an LLM when
     the logic is deterministic (emails, grouped sales, slides from rows).
   - Mini project: the AI is used only where language understanding is
     needed (tagging, summarising, survey writing). Counts, validation and
     filters come from pandas.

C. Mini-project design decisions
   - Batches of 5 papers with JSON output; the parser drops unknown IDs and
     any tag outside the taxonomy.
   - "Other" as the fallback tag (tested with the pottery paper, P061).
   - A 350-word truncation limit (tested with the very long abstract, P062).
   - Abstract text is treated as data, not instructions (prompt-injection
     awareness).
   - Survey checks: only IDs that were sent may be cited; DOIs, URLs,
     "et al." and author-name patterns are rejected.
   - "Retry failed papers only", plus handling for rate-limit and
     authentication errors.

D. Responsible AI
   - Tags and summaries can be wrong and must be checked against the abstract.
   - Author-name detection is heuristic only (the code says so).
   - Data is synthetic or public only.
   - The API key lives in .env / Streamlit Secrets and is not committed.

E. Challenges and what I would change
   - Fill in from the real test runs (see section 3). Use measured results,
     not guesses.

F. Next steps
   - Larger or real public dataset, evaluation against my own labels, a
     stricter survey check, and a deployed live app link.


3. GAPS TO FIX BEFORE SUBMITTING
--------------------------------
  - test-log.md is blank: the 13 tests have no Actual / Pass-Fail results, and
    the "AI tags vs my judgement" table is empty. Run the tests and fill them
    in; the reflection should be written from those results.
  - The mini-project README still has placeholders: Test Results, Improvement
    and Re-test (old prompt, new prompt, measured results) and Live App Link.
  - The README refers to prompts/prompts.md, but the file is
    4-ai-mini-project/prompts.md.
  - Duplicates: 4-ai-mini-project repeats notebooks from 2-ai-coding, has
    paper_abstracts.csv twice (root and data/), and has three README variants
    (README.MD, README.md, readme.md). text.ipynb is an empty notebook.
  - The root README.md contains only a heading.
  - SentimentAnalysis.ipynb has "pip install - q" (stray space, causes an
    error), and the GPT-2 generation call sits inside the review loop.
  - Email_generator and spreadsheet_analysis read student.csv / sales.csv,
    which are not in the repository, so they will not run for a reviewer.
