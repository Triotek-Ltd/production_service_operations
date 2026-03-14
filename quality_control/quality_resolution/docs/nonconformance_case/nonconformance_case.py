"""Doc runtime hooks for nonconformance_case."""

class DocRuntime:
    doc_key = "nonconformance_case"

    def validate(self, payload):
        return payload

    def allowed_actions(self):
        return ['create', 'contain', 'review', 'disposition', 'close', 'archive']
