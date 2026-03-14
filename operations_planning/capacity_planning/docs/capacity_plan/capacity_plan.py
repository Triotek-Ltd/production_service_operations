"""Doc runtime hooks for capacity_plan."""

class DocRuntime:
    doc_key = "capacity_plan"

    def validate(self, payload):
        return payload

    def allowed_actions(self):
        return ['create', 'review', 'approve', 'activate', 'archive']
