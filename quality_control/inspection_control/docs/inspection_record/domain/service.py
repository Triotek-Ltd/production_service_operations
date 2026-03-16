"""Business-domain service seed for Inspection Record."""

from __future__ import annotations


ARCHETYPE_PROFILE = {'workflow_profile': {'mode': 'transaction_flow', 'supports_submission': True}, 'reporting_profile': {'supports_snapshots': True, 'supports_outputs': True}, 'integration_profile': {'external_sync_enabled': True, 'tracks_external_refs': True}, 'lifecycle_states': ['draft', 'completed', 'accepted', 'rejected', 'closed', 'archived'], 'is_transactional': True}

CONTRACT = {'title_field': 'title', 'status_field': 'workflow_state', 'reference_field': 'reference_no', 'required_fields': ['title', 'workflow_state', 'transaction_date'], 'field_purposes': {'workflow_state': 'lifecycle_state', 'transaction_date': 'transaction_date', 'party': 'primary_party', 'currency': 'currency_code', 'total_amount': 'total_amount', 'inspection_date': 'schedule_marker', 'related_quality_standard': 'relation_collection', 'related_nonconformance_case': 'relation_collection', 'related_corrective_action': 'relation_collection', 'related_goods_receipt': 'relation_collection', 'related_process_run': 'relation_collection', 'related_service_order': 'relation_collection'}, 'search_fields': ['title', 'reference_no', 'description', 'inspection_code', 'inspection_date', 'inspected_object'], 'list_columns': ['title', 'reference_no', 'transaction_date', 'party', 'total_amount', 'workflow_state'], 'initial_state': 'draft', 'lifecycle_states': ['draft', 'completed', 'accepted', 'rejected', 'closed', 'archived'], 'terminal_states': ['closed', 'archived'], 'action_targets': {'create': None, 'perform': None, 'review': None, 'accept': None, 'reject': 'rejected', 'close': 'closed', 'archive': 'archived'}}

WORKFLOW_HINTS = {'business_objective': 'inspect inputs and outputs, capture quality results, contain nonconformance, and verify corrective action', 'actors': ['inspector', 'quality lead', 'process owner', 'corrective-action owner'], 'start_condition': 'material, process output, or service output requires inspection', 'ordered_steps': ['Perform the inspection.', 'Accept or reject the inspected result.'], 'primary_actions': ['create', 'perform', 'review', 'accept', 'reject', 'close'], 'primary_transitions': ['inspection_record: draft -> completed', 'inspection_record: completed -> accepted or rejected -> closed'], 'downstream_effects': ['feeds process improvement, supplier review, service recovery, and audit evidence'], 'action_actors': {'create': ['inspector'], 'review': ['quality lead'], 'reject': ['quality lead'], 'close': ['process owner'], 'archive': ['process owner']}}

SIDE_EFFECT_HINTS = {'downstream_effects': ['feeds process improvement, supplier review, service recovery, and audit evidence'], 'related_docs': ['quality_standard', 'nonconformance_case', 'corrective_action', 'goods_receipt', 'process_run', 'service_order'], 'action_targets': {'create': None, 'perform': None, 'review': None, 'accept': None, 'reject': 'rejected', 'close': 'closed', 'archive': 'archived'}, 'action_side_effects_file': 'side_effects.json'}

class DomainService:
    doc_id = "inspection_record"
    archetype = "transaction"
    doc_kind = "transaction"

    def required_fields(self) -> list[str]:
        return CONTRACT.get("required_fields", [])

    def state_field(self) -> str | None:
        return CONTRACT.get("status_field")

    def default_state(self) -> str | None:
        return CONTRACT.get("initial_state")

    def list_columns(self) -> list[str]:
        return CONTRACT.get("list_columns", [])

    def validate_invariants(self, payload: dict, *, partial: bool = False) -> dict:
        if partial:
            required_scope = [field for field in self.required_fields() if field in payload]
        else:
            required_scope = self.required_fields()
        missing_fields = [field for field in required_scope if not payload.get(field)]
        if missing_fields:
            raise ValueError(f"Missing required business fields: {', '.join(missing_fields)}")
        state_field = self.state_field()
        allowed_states = set(CONTRACT.get("lifecycle_states", []))
        if state_field and payload.get(state_field) and allowed_states and payload[state_field] not in allowed_states:
            raise ValueError(f"Invalid state '{payload[state_field]}' for {state_field}")
        return payload

    def prepare_create_payload(self, payload: dict, context: dict | None = None) -> dict:
        payload = dict(payload)
        state_field = self.state_field()
        if state_field and not payload.get(state_field) and self.default_state():
            payload[state_field] = self.default_state()
        title_field = CONTRACT.get("title_field")
        reference_field = CONTRACT.get("reference_field")
        if title_field and not payload.get(title_field) and reference_field and payload.get(reference_field):
            payload[title_field] = str(payload[reference_field])
        payload = self.validate_invariants(payload)
        return payload

    def after_create(self, instance, serialized_data: dict, context: dict | None = None) -> dict:
        return serialized_data

    def prepare_update_payload(self, instance, payload: dict, context: dict | None = None) -> dict:
        payload = dict(payload)
        payload = self.validate_invariants(payload, partial=True)
        return payload

    def after_update(self, instance, serialized_data: dict, context: dict | None = None) -> dict:
        return serialized_data

    def after_action(
        self,
        instance,
        action_id: str,
        payload: dict,
        action_result: dict,
        context: dict | None = None,
    ) -> dict:
        return {
            "updates": {},
            "side_effects": [],
        }

    def shape_retrieve_data(self, instance, serialized_data: dict, context: dict | None = None) -> dict:
        serialized_data.setdefault("_business_capabilities", self.business_capabilities())
        return serialized_data

    def workflow_objective(self) -> str | None:
        return WORKFLOW_HINTS.get("business_objective")

    def side_effect_hints(self) -> dict:
        return SIDE_EFFECT_HINTS

    def business_capabilities(self) -> dict:
        return {
            **ARCHETYPE_PROFILE,
            "required_fields": self.required_fields(),
            "state_field": self.state_field(),
            "default_state": self.default_state(),
        }
