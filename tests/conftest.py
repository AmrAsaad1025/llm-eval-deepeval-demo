import json
from pathlib import Path

import pytest

CASES_PATH = Path(__file__).parent.parent / "data" / "cases.json"


def load_cases():
    return json.loads(CASES_PATH.read_text(encoding="utf-8"))


@pytest.fixture(scope="session")
def cases():
    return load_cases()
