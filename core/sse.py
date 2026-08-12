import json


def format_sse(event: dict) -> str:
    output = []

    if "event" in event and event["event"]:
        output.append(f"event: {event['event']}")

    data = event.get("data")
    if isinstance(data, (dict, list)):
        data = json.dumps(data, separators=(",", ":"))
    elif data is None:
        data = ""

    for line in str(data).splitlines() or [""]:
        output.append(f"data: {line}")

    output.append("")
    return "\n".join(output) + "\n"
