# Research Abstract Topic Classifier

## Problem and Dataset Source
Students need to find relevant papers quickly. The data is synthetic, made by `generate_data.py`.

## AI Workflow and Prompts
Validate with pandas, tag and summarise in batches of 5, validate the JSON, then write a survey
paragraph and check its citations. Prompts are in `prompts/prompts.md`.

## Model Used
openai/gpt-oss-20b via Groq API

## Test Results
See `test-log.md`. (Add your summary after testing.)

## Improvement and Re-test
(Add the old prompt, new prompt and your measured results.)

## Responsible AI Checks
Tags are limited to the taxonomy, citations are checked against sent IDs, and counts come from pandas.
Author-name detection is partial, so read every paragraph. Use synthetic or public data only.

## Live App Link
(Paste your Streamlit URL here.)
