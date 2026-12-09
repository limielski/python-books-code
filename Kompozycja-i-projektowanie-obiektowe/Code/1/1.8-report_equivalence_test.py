import pytest
from reports import (
    Report, HeaderReport, FooterReport, FullReport,
    ComposedReport, Header, Footer,
)

@pytest.mark.parametrize("old,header,footer,expected", [
    (Report, None, None, "Wynik"),
    (HeaderReport, "Raport", None, "Raport\nWynik"),
    (FooterReport, None, "Koniec", "Wynik\nKoniec"),
    (FullReport, "Raport", "Koniec", "Raport\nWynik\nKoniec"),
])
def test_render(old, header, footer, expected):
    new = ComposedReport(
        Header(header) if header is not None else None,
        Footer(footer) if footer is not None else None,
    )
    assert old().render("Wynik") == expected
    assert new.render("Wynik") == expected
