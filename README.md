# llm-eval-deepeval-demo

A small demo of evaluating LLM answers with [DeepEval](https://github.com/confident-ai/deepeval) using the LLM-as-a-Judge approach.

Three metrics are applied to question / context / answer cases:

| Metric | What it checks |
| --- | --- |
| Faithfulness | Does the answer stick to the provided context? |
| Hallucination | Does the answer contradict or invent facts versus the context? |
| Answer relevancy | Does the answer actually address the question? |

The dataset (`data/cases.json`) mixes good answers with deliberately bad ones (invented refund period, off-topic reply). A useful eval has to **fail the bad answers**, so each case carries an `expect_pass` flag.

## Run

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt

pytest tests/test_dataset_integrity.py -q     # offline, no key needed

export OPENAI_API_KEY=...                      # judge model
pytest tests/test_llm_judge.py -q              # LLM judge tests
```

Without a key the judge tests are skipped, not failed.

## Notes

- Judge scores vary a little between runs; thresholds (0.7 / 0.5) are a starting point to tune.
- The cases are invented examples for a generic support bot, not data from any real product.
- Swap `actual_output` with a real call to your own model to turn this into a regression suite.
