from pathlib import Path
from urllib.parse import urlsplit

from tori import decode_proto, inspector, views

SCHEMA = Path(__file__).with_name("greeting.proto")


def matches(flow, side):
    return (
        side == "response"
        and flow.response is not None
        and urlsplit(flow.request.url).path == "/greeting"
        and flow.response.headers.get("content-type", "").split(";")[0]
        in {"application/x-protobuf", "application/protobuf"}
    )


@inspector("Greeting", match=matches)
def greeting(flow, side):
    try:
        message = decode_proto(SCHEMA, "example.Greeting", flow.body(side))
        return views.tree(message)
    except Exception as error:
        print("Greeting decoder", type(error).__name__)
        return views.text("Check the schema, message name and payload.")
