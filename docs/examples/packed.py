from urllib.parse import urlsplit

import msgpack
from tori import inspector, views


def matches(flow, side):
    return (
        side == "response"
        and flow.response is not None
        and urlsplit(flow.request.url).path == "/packed"
        and flow.response.headers.get("content-type") == "application/msgpack"
    )


@inspector("MessagePack", match=matches)
def packed(flow, side):
    try:
        data = flow.body(side)
    except Exception:
        return views.text("Response unavailable or too large.")
    if len(data) > 64_000:
        return views.text("Expected a small message.")
    try:
        return views.tree(msgpack.unpackb(data, raw=False))
    except (ValueError, TypeError, msgpack.UnpackException):
        return views.stack([
            views.text("Unexpected data. First 64 bytes"),
            views.hex(data[:64]),
        ])
