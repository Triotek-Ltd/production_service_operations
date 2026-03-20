"""Workflow service seed for service_order."""

from __future__ import annotations

from typing import Any, cast


DOC_ID = "service_order"
ARCHETYPE = "transaction"
INITIAL_STATE = 'draft'
STATES = ['draft', 'scheduled', 'in_service', 'completed', 'billed', 'closed', 'archived']
TERMINAL_STATES = ['closed', 'archived']
ACTION_RULES: dict[str, dict[str, Any]] = {'create': {'allowed_in_states': ['draft', 'scheduled', 'in_service', 'completed', 'billed'], 'transitions_to': None}, 'schedule': {'allowed_in_states': ['draft', 'scheduled', 'in_service', 'completed', 'billed'], 'transitions_to': None}, 'start': {'allowed_in_states': ['draft', 'scheduled', 'in_service', 'completed', 'billed'], 'transitions_to': None}, 'complete': {'allowed_in_states': ['draft', 'scheduled', 'in_service', 'completed', 'billed'], 'transitions_to': None}, 'bill': {'allowed_in_states': ['draft', 'scheduled', 'in_service', 'completed', 'billed'], 'transitions_to': None}, 'close': {'allowed_in_states': ['draft', 'scheduled', 'in_service', 'completed', 'billed'], 'transitions_to': 'closed'}, 'archive': {'allowed_in_states': ['draft', 'scheduled', 'in_service', 'completed', 'billed'], 'transitions_to': 'archived'}}

STATE_FIELD = 'workflow_state'
WORKFLOW_HINTS = {'business_objective': 'receive a service request, schedule resources, deliver the service, confirm completion, and collect service feedback', 'actors': ['service coordinator', 'assigned technician or team', 'customer', 'supervisor'], 'start_condition': 'a customer service request or order is received', 'ordered_steps': ['Create the service order and confirm requirements.', 'Deliver the service.', 'Bill and close the service order where applicable.'], 'primary_actions': ['create', 'schedule', 'start', 'complete', 'bill', 'close'], 'primary_transitions': ['service_order: draft -> scheduled', 'service_order: scheduled -> in_service -> completed', 'service_order: completed -> billed -> closed'], 'downstream_effects': ['service history feeds billing, customer support, quality review, and continuous improvement', 'consulting narratives', 'backend implementation walkthroughs', 'demo scripts', 'operational manuals', 'financial reporting', 'inventory management', 'warehouse operations', 'quality control', 'sales forecasting'], 'action_actors': {'create': ['service coordinator'], 'close': ['supervisor'], 'archive': ['supervisor']}}

class WorkflowService:
    def allowed_actions_for_state(self, state: str | None) -> list[str]:
        if not state:
            return list(ACTION_RULES.keys())
        allowed = []
        for action_id, rule in ACTION_RULES.items():
            states = rule.get("allowed_in_states") or []
            if not states or state in states:
                allowed.append(action_id)
        return allowed

    def is_action_allowed(self, action_id: str, state: str | None) -> bool:
        return action_id in self.allowed_actions_for_state(state)

    def next_state_for(self, action_id: str) -> str | None:
        rule = ACTION_RULES.get(action_id, {})
        return cast(str | None, rule.get("transitions_to"))

    def apply_action(self, action_id: str, state: str | None) -> dict:
        if not self.is_action_allowed(action_id, state):
            raise ValueError(f"Action '{action_id}' is not allowed in state '{state}'")
        next_state = self.next_state_for(action_id)
        updates = {STATE_FIELD: next_state} if STATE_FIELD and next_state else {}
        return {
            "action_id": action_id,
            "current_state": state,
            "next_state": next_state,
            "updates": updates,
        }

    def is_terminal(self, state: str | None) -> bool:
        return bool(state and state in TERMINAL_STATES)

    def workflow_summary(self) -> dict:
        return {
            "initial_state": INITIAL_STATE,
            "states": STATES,
            "terminal_states": TERMINAL_STATES,
            "business_objective": WORKFLOW_HINTS.get("business_objective"),
            "ordered_steps": WORKFLOW_HINTS.get("ordered_steps", []),
        }

    def workflow_profile(self) -> dict:
        return {'mode': 'transaction_flow', 'supports_submission': True}
