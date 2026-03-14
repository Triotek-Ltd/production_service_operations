"""Doc runtime hooks for service_delivery_record."""

class DocRuntime:
    doc_key = "service_delivery_record"

    def validate(self, payload):
        return payload

    def allowed_actions(self):
        return ['record', 'review', 'confirm', 'archive']
