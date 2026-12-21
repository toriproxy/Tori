import json
from urllib.parse import urlsplit

from tori import inspector, views


def matches(flow, side):
    if side != "response" or not flow.response:
        return False
    url = urlsplit(flow.request.url)
    media = flow.response.headers.get("content-type", "").split(";")[0]
    return (
        url.hostname == "api.example.test"
        and url.path == "/books"
        and flow.response.status == 200
        and media.strip().lower() == "application/json"
    )


@inspector("Books", match=matches, priority=10)
def books(flow, side):
    try:
        data = flow.body(side)
        if len(data) > 256_000:
            return views.text("Choose a smaller catalog.")
        items = json.loads(data)["books"]
        if not isinstance(items, list):
            return views.text("Expected a list of books.")
        rows = [[item["id"], str(item["title"])[:120]] for item in items[:100]]
    except Exception as error:
        print("Cannot read catalog", type(error).__name__)
        return views.text("Check the response body and the books field.")

    tags = flow.request.query.getall("tag", [])
    return views.tabs({
        "Summary": views.kv({"Books": len(items), "Tags": ", ".join(tags)}),
        "Titles": views.table(["ID", "Title"], rows),
    })
