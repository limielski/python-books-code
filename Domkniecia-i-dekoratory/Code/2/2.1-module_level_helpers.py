def format_check(check):
    return f"- {check}"


def prepare_report(checks):
    lines = ["Raport pomiarów"]
    for check in checks:
        lines.append(format_check(check))
    return "\n".join(lines)


print(prepare_report(["temperatura: 20", "temperatura: 22"]))
