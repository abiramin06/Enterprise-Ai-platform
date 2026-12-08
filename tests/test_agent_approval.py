import json
from types import SimpleNamespace

import pytest

from src.agent.operations_agent import OperationsAgent


def create_update_request(agent):
    tool_call = SimpleNamespace(
        function=SimpleNamespace(
            name="update_customer_status",
            arguments=json.dumps({
                "customer_id": "C001",
                "status": "inactive"
            })
        )
    )

    result = agent._execute_tool(tool_call)
    return json.loads(result)


def test_customer_update_waits_for_approval(monkeypatch):
    agent = OperationsAgent()
    monkeypatch.setattr(agent, "_write_audit", lambda *args: None)

    executed = []

    monkeypatch.setattr(
        agent.registry,
        "execute",
        lambda *args: executed.append(args)
    )

    result = create_update_request(agent)

    assert result["approval_required"] is True
    assert result["status"] == "pending"
    assert executed == []


def test_approved_customer_update_executes(monkeypatch):
    agent = OperationsAgent()
    monkeypatch.setattr(agent, "_write_audit", lambda *args: None)

    executed = []

    def fake_execute(name, arguments):
        executed.append((name, arguments))
        return {"message": "Update recorded."}

    monkeypatch.setattr(agent.registry, "execute", fake_execute)

    result = create_update_request(agent)
    action = agent.approve_and_execute(result["action_id"])

    assert action["message"] == "Update recorded."
    assert len(executed) == 1


def test_rejected_customer_update_does_not_execute(monkeypatch):
    agent = OperationsAgent()
    monkeypatch.setattr(agent, "_write_audit", lambda *args: None)

    executed = []

    monkeypatch.setattr(
        agent.registry,
        "execute",
        lambda *args: executed.append(args)
    )

    result = create_update_request(agent)
    agent.reject_pending_action(result["action_id"])

    with pytest.raises(ValueError):
        agent.approve_and_execute(result["action_id"])

    assert executed == []