def demonstrate_report():
    def prepare_report(checks):
        heading = "Raport pomiarów"

        def format_check(check):
            return f"- {check}"

        def render():
            lines = [heading]
            for check in checks:
                lines.append(format_check(check))
            return "\n".join(lines)

        return render()

    print(prepare_report(["temperatura: 20", "temperatura: 22"]))
    print("format_check w module:", "format_check" in globals())


demonstrate_report()
