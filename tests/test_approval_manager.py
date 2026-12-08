import pytest

from src.agent.approval_manager import ApprovalManager


def test_request_starts_as_pending():
    manager = ApprovalManager()

    request = manager.request_approval(
        "update_customer_record",
        {"customer_id": "CUST001"}
    )

    assert request["status"] == "pending"


def test_approve_action():
    manager = ApprovalManager()

    request = manager.request_approval(
        "update_customer_record",
        {"customer_id": "CUST001"}
    )

    result = manager.approve_action(request["action_id"])

    assert result["status"] == "approved"


def test_reject_action():
    manager = ApprovalManager()

    request = manager.request_approval(
        "delete_customer_record",
        {"customer_id": "CUST002"}
    )

    result = manager.reject_action(request["action_id"])

    assert result["status"] == "rejected"


def test_cannot_approve_reviewed_action():
    manager = ApprovalManager()

    request = manager.request_approval(
        "update_customer_record",
        {"customer_id": "CUST001"}
    )

    manager.approve_action(request["action_id"])

    with pytest.raises(ValueError):
        manager.approve_action(request["action_id"])


def test_unknown_approval_request():
    manager = ApprovalManager()

    with pytest.raises(ValueError):
        manager.approve_action("unknown-id")