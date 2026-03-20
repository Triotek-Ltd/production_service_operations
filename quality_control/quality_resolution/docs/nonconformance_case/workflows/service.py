"""Workflow service seed for nonconformance_case."""

from __future__ import annotations

from typing import Any, cast


DOC_ID = "nonconformance_case"
ARCHETYPE = "workflow_case"
INITIAL_STATE = 'opened'
STATES = ['opened', 'contained', 'in_review', 'resolved', 'closed', 'archived']
TERMINAL_STATES = ['closed', 'archived']
ACTION_RULES: dict[str, dict[str, Any]] = {'create': {'allowed_in_states': ['opened', 'contained', 'in_review', 'resolved'], 'transitions_to': None}, 'contain': {'allowed_in_states': ['opened', 'contained', 'in_review', 'resolved'], 'transitions_to': None}, 'review': {'allowed_in_states': ['opened', 'contained', 'in_review', 'resolved'], 'transitions_to': 'in_review'}, 'disposition': {'allowed_in_states': ['opened', 'contained', 'in_review', 'resolved'], 'transitions_to': None}, 'close': {'allowed_in_states': ['opened', 'contained', 'in_review', 'resolved'], 'transitions_to': 'closed'}, 'archive': {'allowed_in_states': ['opened', 'contained', 'in_review', 'resolved'], 'transitions_to': 'archived'}}

STATE_FIELD = 'workflow_state'
WORKFLOW_HINTS = {'business_objective': 'inspect inputs and outputs, capture quality results, contain nonconformance, and verify corrective action', 'actors': ['inspector', 'quality lead', 'process owner', 'corrective-action owner'], 'start_condition': 'material, process output, or service output requires inspection', 'ordered_steps': ['Open a nonconformance case if quality fails.'], 'primary_actions': ['create', 'contain', 'review', 'disposition', 'close'], 'primary_transitions': ['nonconformance_case: opened -> contained -> in_review -> resolved -> closed'], 'downstream_effects': ['feeds process improvement, supplier review, service recovery, and audit evidence'], 'action_actors': {'create': ['inspector'], 'review': ['quality lead'], 'close': ['process owner'], 'archive': ['process owner']}}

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
