"""Doc runtime hooks for demand_plan."""

class DocRuntime:
    doc_key = "demand_plan"

    def validate(self, payload):
        return payload

    def allowed_actions(self):
        return ['create', 'review', 'approve', 'revise', 'archive']
