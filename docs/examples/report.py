from tori import action, views


@action("Export status report")
def export_report(flows):
    lines = ["method\tstatus"]
    for flow in flows:
        status = str(flow.response.status) if flow.response else "missing"
        lines.append(f"{flow.request.method}\t{status}")
    return views.file("status.txt", ("\n".join(lines) + "\n").encode("utf-8"))
