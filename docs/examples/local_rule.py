from tori import change, on_request, on_response

TARGET = "http://127.0.0.1:8090/demo?format=text"


def local_demo(flow):
    return flow.request.method == "GET" and flow.request.url == TARGET


@on_request
def annotate(flow):
    if local_demo(flow):
        return change(
            tag="Demo",
            highlight="blue",
            headers={"X-Tori-Demo": "yes"},
        )


@on_response
def replace_greeting(flow):
    if not local_demo(flow) or not flow.response or flow.response.status != 200:
        return None
    if flow.response.headers.get("Content-Type") != "text/plain":
        return None
    return change(
        headers={"X-Tori-Edited": "yes"},
        body=b"Hello from the plugin",
    )
