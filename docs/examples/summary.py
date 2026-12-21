from collections import Counter

from tori import action, views


@action("Count responses")
def count_responses(flows):
    statuses = Counter(
        str(flow.response.status) if flow.response else "No response"
        for flow in flows
    )
    return views.table(["Status", "Sessions"], sorted(statuses.items()))
