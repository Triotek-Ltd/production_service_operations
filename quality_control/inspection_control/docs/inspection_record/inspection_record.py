"""Doc runtime hooks for inspection_record."""

class DocRuntime:
    doc_key = "inspection_record"

    def validate(self, payload):
        return payload

    def allowed_actions(self):
        return ['create', 'perform', 'review', 'accept', 'reject', 'close', 'archive']
