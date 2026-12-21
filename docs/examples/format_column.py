from tori import column


@column("Format")
def format_column(flow):
    values = flow.request.query.getall("format", [])
    return ", ".join(values)
