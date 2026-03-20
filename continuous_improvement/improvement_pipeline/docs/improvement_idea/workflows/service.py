"""Workflow service seed for improvement_idea."""

from __future__ import annotations

from typing import Any, cast


DOC_ID = "improvement_idea"
ARCHETYPE = "workflow_case"
INITIAL_STATE = 'submitted'
STATES = ['submitted', 'reviewed', 'approved', 'rejected', 'closed', 'archived']
TERMINAL_STATES = ['closed', 'archived']
ACTION_RULES: dict[str, dict[str, Any]] = {'create': {'allowed_in_states': ['submitted', 'reviewed', 'approved', 'rejected'], 'transitions_to': None}, 'review': {'allowed_in_states': ['submitted', 'reviewed', 'approved', 'rejected'], 'transitions_to': 'reviewed'}, 'approve': {'allowed_in_states': ['submitted', 'reviewed', 'approved', 'rejected'], 'transitions_to': 'approved'}, 'reject': {'allowed_in_states': ['submitted', 'reviewed', 'approved', 'rejected'], 'transitions_to': 'rejected'}, 'close': {'allowed_in_states': ['submitted', 'reviewed', 'approved', 'rejected'], 'transitions_to': 'closed'}, 'archive': {'allowed_in_states': ['submitted', 'reviewed', 'approved', 'rejected'], 'transitions_to': 'archived'}}

STATE_FIELD = 'workflow_state'
WORKFLOW_HINTS = {'business_objective': 'capture improvement ideas, run improvement initiatives, and verify the realized benefit', 'actors': ['improvement lead', 'sponsor', 'team participants'], 'start_condition': 'an operational gap or improvement idea is identified', 'ordered_steps': ['Capture and review the improvement idea.'], 'primary_actions': ['create', 'review', 'approve', 'reject'], 'primary_transitions': ['improvement_idea: draft -> in_review -> approved or rejected'], 'downstream_effects': ['feeds planning, quality, and management performance improvement'], 'action_actors': {'create': ['improvement lead'], 'review': ['sponsor'], 'approve': ['sponsor'], 'reject': ['sponsor'], 'close': ['improvement lead'], 'archive': ['improvement lead']}}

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
        return {'mode': 'case_flow', 'supports_assignment': True, 'supports_escalation': True}
