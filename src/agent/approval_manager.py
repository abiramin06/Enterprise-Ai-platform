import uuid
from datetime import datetime, timezone


class ApprovalManager:

    def __init__(self):
        self.pending_actions = {}

    def request_approval(self, action_name, action_details):
        action_id = str(uuid.uuid4())

        request = {
            "action_id": action_id,
            "action_name": action_name,
            "action_details": action_details,
            "status": "pending",
            "created_at": datetime.now(timezone.utc).isoformat()
        }

        self.pending_actions[action_id] = request

        return request

    def approve_action(self, action_id):
        action = self.pending_actions.get(action_id)

        if not action:
            raise ValueError("Approval request not found.")

        if action["status"] != "pending":
            raise ValueError("This action has already been reviewed.")

        action["status"] = "approved"
        return action

    def reject_action(self, action_id):
        action = self.pending_actions.get(action_id)

        if not action:
            raise ValueError("Approval request not found.")

        if action["status"] != "pending":
            raise ValueError("This action has already been reviewed.")

        action["status"] = "rejected"
        return action