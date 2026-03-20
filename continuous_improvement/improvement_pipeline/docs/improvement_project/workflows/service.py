"""Workflow service seed for improvement_project."""

from __future__ import annotations

from typing import Any, cast


DOC_ID = "improvement_project"
ARCHETYPE = "workflow_case"
INITIAL_STATE = 'planned'
STATES = ['planned', 'active', 'validated', 'closed', 'archived']
TERMINAL_STATES = ['closed', 'archived']
ACTION_RULES: dict[str, dict[str, Any]] = {'create': {'allowed_in_states': ['planned', 'active', 'validated'], 'transitions_to': None}, 'assign': {'allowed_in_states': ['planned', 'active', 'validated'], 'transitions_to': None}, 'activate': {'allowed_in_states': ['planned'], 'transitions_to': 'active'}, 'track': {'allowed_in_states': ['planned', 'active', 'validated'], 'transitions_to': None}, 'validate': {'allowed_in_states': ['planned', 'active', 'validated'], 'transitions_to': None}, 'close': {'allowed_in_states': ['planned', 'active', 'validated'], 'transitions_to': 'closed'}, 'archive': {'allowed_in_states': ['planned', 'active', 'validated'], 'transitions_to': 'archived'}}

STATE_FIELD = 'workflow_state'
WORKFLOW_HINTS = {'business_objective': 'capture improvement ideas, run improvement initiatives, and verify the realized benefit', 'actors': ['improvement lead', 'sponsor', 'team participants'], 'start_condition': 'an operational gap or improvement idea is identified', 'ordered_steps': ['Launch the improvement project.'], 'primary_actions': ['create', 'assign', 'start'], 'primary_transitions': ['improvement_project: opened -> assigned -> in_progress'], 'downstream_effects': ['feeds planning, quality, and management performance improvement'], 'action_actors': {'create': ['improvement lead'], 'assign': ['improvement lead'], 'activate': ['improvement lead'], 'track': ['improvement lead'], 'close': ['improvement lead'], 'archive': ['improvement lead']}}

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
