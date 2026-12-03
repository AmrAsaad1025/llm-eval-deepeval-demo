"""Offline checks on the evaluation dataset. No API key needed."""
from conftest import load_cases

REQUIRED = {"id", "question", "context", "actual_output", "expect_pass"}


def test_cases_have_required_fields():
    for case in load_cases():
        assert REQUIRED <= case.keys(), case["id"]


def test_case_ids_are_unique():
    ids = [c["id"] for c in load_cases()]
    assert len(ids) == len(set(ids))


def test_dataset_has_both_good_and_bad_answers():
    flags = {c["expect_pass"] for c in load_cases()}
    assert flags == {True, False}, "a useful eval set needs passing and failing examples"
