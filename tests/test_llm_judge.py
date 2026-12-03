"""LLM-as-a-Judge checks with DeepEval.

Needs a judge model, e.g. OPENAI_API_KEY in the environment. Skipped otherwise.

Rule per case:
  expect_pass = true   -> every metric must pass
  expect_pass = false  -> at least one metric must fail (the eval has to catch it)
"""
import os

import pytest
from deepeval.metrics import AnswerRelevancyMetric, FaithfulnessMetric, HallucinationMetric
from deepeval.test_case import LLMTestCase

from conftest import load_cases

pytestmark = pytest.mark.skipif(
    not os.getenv("OPENAI_API_KEY"), reason="set OPENAI_API_KEY to run the LLM judge"
)


def build(case) -> LLMTestCase:
    return LLMTestCase(
        input=case["question"],
        actual_output=case["actual_output"],
        context=case["context"],
        retrieval_context=case["context"],
    )


def run_metrics(test_case: LLMTestCase) -> dict:
    metrics = {
        "faithfulness": FaithfulnessMetric(threshold=0.7),
        "answer_relevancy": AnswerRelevancyMetric(threshold=0.7),
        # Hallucination passes when its score stays at or below the threshold.
        "hallucination": HallucinationMetric(threshold=0.5),
    }
    results = {}
    for name, metric in metrics.items():
        metric.measure(test_case)
        results[name] = (metric.is_successful(), metric.score, metric.reason)
    return results


@pytest.mark.parametrize("case", load_cases(), ids=lambda c: c["id"])
def test_judge_verdict(case):
    results = run_metrics(build(case))
    passed = [ok for ok, _, _ in results.values()]
    detail = {k: (ok, round(score, 2)) for k, (ok, score, _) in results.items()}
    if case["expect_pass"]:
        assert all(passed), f"expected a clean pass, got {detail}"
    else:
        assert not all(passed), f"bad answer slipped through every metric: {detail}"
