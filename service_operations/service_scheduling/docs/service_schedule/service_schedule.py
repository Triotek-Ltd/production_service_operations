"""Doc runtime hooks for service_schedule."""

class DocRuntime:
    doc_key = "service_schedule"

    def validate(self, payload):
        return payload

    def allowed_actions(self):
        return ['create', 'assign', 'dispatch', 'complete', 'cancel', 'archive']
