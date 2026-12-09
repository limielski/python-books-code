class Report:
    def render(self, body):
        return body


class HeaderReport(Report):
    def render(self, body):
        return "Raport\n" + super().render(body)


class FooterReport(Report):
    def render(self, body):
        return super().render(body) + "\nKoniec"


class FullReport(Report):
    def render(self, body):
        return "Raport\n" + super().render(body) + "\nKoniec"
