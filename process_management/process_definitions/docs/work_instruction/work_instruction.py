"""Doc runtime hooks for work_instruction."""

class DocRuntime:
    doc_key = "work_instruction"

    def validate(self, payload):
        return payload

    def allowed_actions(self):
        return ['create', 'update', 'review', 'publish', 'archive']
