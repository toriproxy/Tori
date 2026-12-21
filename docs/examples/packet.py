import struct
from urllib.parse import urlsplit

from tori import inspector, views


def matches(flow, side):
    return (
        side == "response"
        and flow.response is not None
        and urlsplit(flow.request.url).path == "/packet"
    )


@inspector("Packet", match=matches)
def packet(flow, side):
    try:
        data = flow.body(side)
    except Exception:
        return views.text("Body unavailable.")
    if len(data) < 4:
        return views.text("Incomplete header.")
    version, length = struct.unpack_from(">HH", data)
    if length != len(data) - 4:
        return views.text("Payload length mismatch.")
    return views.stack([
        views.kv({"Version": version, "Payload bytes": length}),
        views.hex(data[4:68]),
    ])
