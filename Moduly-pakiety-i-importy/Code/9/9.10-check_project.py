"""Minimalna kontrola kontraktów bez dodatkowych bibliotek."""
import sys
from contextlib import redirect_stdout
from io import StringIO
from unittest.mock import patch

from t7r09_lab import Meter, cli
from t7r09_lab.measurement import measure
from t7r09_lab.settings import make_meter


def check():
    assert "t7r09_lab.report" not in sys.modules
    first = make_meter()
    second = make_meter()
    assert isinstance(first, Meter)
    assert first is not second
    assert first.readings is not second.readings
    assert measure(first, [40, 41]) == ["Północ: 42", "Północ: 43"]
    assert first.readings == [42, 43]
    assert second.readings == []
    from t7r09_lab import report
    assert report.summary(first) == "Pomiary: 2; średnia: 42.5"
    assert report.summary(second) == "Brak pomiarów"
    assert report.total(first) == "Suma: 85"
    assert report.total(second) == "Suma: 0"

    output = StringIO()
    with (
        patch.object(cli, "make_meter", wraps=make_meter) as factory,
        patch.object(cli, "measure", wraps=measure) as operation,
        patch.object(report, "summary", wraps=report.summary) as summary,
        patch.object(report, "total", wraps=report.total) as total,
        redirect_stdout(output),
    ):
        cli.main(["--summary", "--total", "--extra-reading"])
    factory.assert_called_once_with()
    meter = operation.call_args_list[0].args[0]
    assert operation.call_count == 2
    assert operation.call_args.args[0] is meter
    assert summary.call_args.args[0] is meter
    assert total.call_args.args[0] is meter
    assert meter.readings == [42, 43, 52]
    assert output.getvalue().splitlines() == [
        "Północ: 42", "Północ: 43", "Pomiary: 2; średnia: 42.5", "Suma: 85",
        "Północ: 52",
    ]
    print("Kontrakty: OK")


if __name__ == "__main__":
    check()
