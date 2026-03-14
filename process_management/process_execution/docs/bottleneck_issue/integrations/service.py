"""Integration-service seed for bottleneck_issue."""

from __future__ import annotations


DOC_ID = "bottleneck_issue"
INTEGRATION_RULES = {'external_refs': [], 'sync_rules': []}

class IntegrationService:
    def sync_rules(self) -> list:
        return INTEGRATION_RULES.get("sync_rules", [])

    def integration_profile(self) -> dict:
        return {'external_sync_enabled': False}
