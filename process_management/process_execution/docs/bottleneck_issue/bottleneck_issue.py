"""Doc runtime hooks for bottleneck_issue."""

class DocRuntime:
    doc_key = "bottleneck_issue"

    def validate(self, payload):
        return payload

    def allowed_actions(self):
        return ['create', 'assign', 'investigate', 'mitigate', 'escalate', 'close', 'archive']
