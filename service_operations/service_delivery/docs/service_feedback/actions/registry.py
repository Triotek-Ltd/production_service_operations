"""Action registry seed for service_feedback."""

from __future__ import annotations

from typing import Any


DOC_ID = "service_feedback"
ALLOWED_ACTIONS = ['capture', 'review', 'escalate', 'close', 'archive']
ACTION_RULES: dict[str, dict[str, Any]] = {'capture': {'allowed_in_states': ['open', 'received', 'reviewed'], 'transitions_to': None}, 'review': {'allowed_in_states': ['open', 'received', 'reviewed'], 'transitions_to': 'reviewed'}, 'escalate': {'allowed_in_states': ['open', 'received', 'reviewed'], 'transitions_to': None}, 'close': {'allowed_in_states': ['open', 'received', 'reviewed'], 'transitions_to': 'closed'}, 'archive': {'allowed_in_states': ['open', 'received', 'reviewed'], 'transitions_to': 'archived'}}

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
