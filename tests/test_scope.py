import hashlib
import json
import re
import sys
from itertools import product
from pathlib import Path

import pytest


ROOT = Path(__file__).resolve().parents[1]
PREFIX = "stoneforger10/scope-stack-index/" + "a" * 40 + "/fixtures/"
OPENING = ["OPEN_EXCEPTION", "OPEN_EXAMPLE", "TEXT"]
CLOSING = ["CLOSE_EXAMPLE", "CLOSE_EXCEPTION"]


@pytest.fixture
def index(direct_deploy):
    instance = direct_deploy(str(ROOT / "contracts/ScopeStackIndex.py"))
    return instance, sys.modules[type(instance._instance).__module__]


def mock(vm, name, labels, tampered=False):
    body = (ROOT / "fixtures" / (name + ".json")).read_bytes()
    path = PREFIX + name + ".json"
    vm.clear_mocks()
    vm.mock_web(re.escape("https://raw.githubusercontent.com/" + path) + "$", {
        "method": "GET", "response": {"status": 200, "headers": {}, "body": body + (b" " if tampered else b"")},
    })
    vm.mock_llm(r".*SCOPE STACK EXTRACTION.*", json.dumps({"labels": labels}))
    return path, hashlib.sha256(body).hexdigest()


def test_composable_pages_and_order_witness(index, direct_vm):
    contract, _ = index
    opening = contract.index_page(*mock(direct_vm, "opening", OPENING))
    assert direct_vm.run_validator()
    assert contract.get_page(opening)["labels"] == OPENING
    closing = contract.index_page(*mock(direct_vm, "closing", CLOSING))
    assert direct_vm.run_validator()
    assert contract.get_page(closing)["effect"]["required"] == [["EXAMPLE", 0], ["EXCEPTION", 1]]
    assert contract.audit(opening + "," + closing) == {"status": "BALANCED"}
    assert contract.audit(closing + "," + opening) == {
        "status": "UNDERFLOW", "page": 0, "paragraph": 0, "actual": "EXAMPLE",
    }
    assert contract.audit(opening) == {"status": "UNCLOSED", "openings": [
        {"kind": "EXCEPTION", "page": 0, "paragraph": 0},
        {"kind": "EXAMPLE", "page": 0, "paragraph": 1},
    ]}


def test_validator_rejects_changed_boundary_and_bytes(index, direct_vm):
    contract, _ = index
    args = mock(direct_vm, "closing", CLOSING)
    contract.index_page(*args)
    mock(direct_vm, "closing", ["TEXT", "CLOSE_EXCEPTION"])
    assert not direct_vm.run_validator()
    mock(direct_vm, "closing", CLOSING, tampered=True)
    assert not direct_vm.run_validator()
    assert contract.index_page(*args) == args[1]


def test_unknown_and_wrong_type_stop_audit(index, direct_vm):
    contract, _ = index
    key = contract.index_page(*mock(direct_vm, "opening", ["OPEN_EXCEPTION", "UNKNOWN", "CLOSE_EXCEPTION"]))
    assert direct_vm.run_validator()
    assert contract.audit(key) == {"status": "UNKNOWN", "page": 0, "paragraph": 1}
    wrong = contract.index_page(*mock(direct_vm, "closing", ["OPEN_EXCEPTION", "CLOSE_EXAMPLE"]))
    assert contract.audit(wrong) == {"status": "MISMATCH", "page": 0, "paragraph": 1,
                                    "expected": "EXCEPTION", "actual": "EXAMPLE"}
    with direct_vm.expect_revert("Expected one to six page digests"):
        contract.audit("invalid")


def literal_scan(pages):
    opened = []
    for page, labels in enumerate(pages):
        for paragraph, label in enumerate(labels):
            position = {"page": page, "paragraph": paragraph}
            if label == "UNKNOWN":
                return {"status": "UNKNOWN", **position}
            if label.startswith("OPEN_"):
                opened.append({"kind": label[5:], **position})
            if label.startswith("CLOSE_"):
                actual = label[6:]
                if not opened:
                    return {"status": "UNDERFLOW", "actual": actual, **position}
                expected = opened.pop()["kind"]
                if actual != expected:
                    return {"status": "MISMATCH", "expected": expected, "actual": actual, **position}
    return {"status": "UNCLOSED", "openings": opened} if opened else {"status": "BALANCED"}


def test_compositions_match_full_scan(index):
    _, module = index
    for labels in product(module.LABELS, repeat=4):
        for split in range(1, len(labels)):
            pages = (labels[:split], labels[split:])
            assert module.compose([module.stack_effect(page) for page in pages]) == literal_scan(pages)
