"""Action registry seed for improvement_project."""

from __future__ import annotations

from typing import Any


DOC_ID = "improvement_project"
ALLOWED_ACTIONS = ['create', 'assign', 'activate', 'track', 'validate', 'close', 'archive']
ACTION_RULES: dict[str, dict[str, Any]] = {'create': {'allowed_in_states': ['planned', 'active', 'validated'], 'transitions_to': None}, 'assign': {'allowed_in_states': ['planned', 'active', 'validated'], 'transitions_to': None}, 'activate': {'allowed_in_states': ['planned'], 'transitions_to': 'active'}, 'track': {'allowed_in_states': ['planned', 'active', 'validated'], 'transitions_to': None}, 'validate': {'allowed_in_states': ['planned', 'active', 'validated'], 'transitions_to': None}, 'close': {'allowed_in_states': ['planned', 'active', 'validated'], 'transitions_to': 'closed'}, 'archive': {'allowed_in_states': ['planned', 'active', 'validated'], 'transitions_to': 'archived'}}

STATE_FIELD = 'workflow_state'

def get_action_handler_name(action_id: str) -> str:
    return f"handle_{action_id}"

def get_action_module_path(action_id: str) -> str:
    return f"actions/{action_id}.py"

def action_contract(action_id: str) -> dict:
    return {
        "state_field": STATE_FIELD,
        "rule": ACTION_RULES.get(action_id, {}),
    }
