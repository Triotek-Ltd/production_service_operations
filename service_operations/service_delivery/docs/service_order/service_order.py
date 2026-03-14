"""Doc runtime hooks for service_order."""

class DocRuntime:
    doc_key = "service_order"

    def validate(self, payload):
        return payload

    def allowed_actions(self):
        return ['create', 'schedule', 'start', 'complete', 'bill', 'close', 'archive']
