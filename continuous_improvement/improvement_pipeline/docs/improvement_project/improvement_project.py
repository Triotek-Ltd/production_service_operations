"""Doc runtime hooks for improvement_project."""

class DocRuntime:
    doc_key = "improvement_project"

    def validate(self, payload):
        return payload

    def allowed_actions(self):
        return ['create', 'assign', 'activate', 'track', 'validate', 'close', 'archive']
