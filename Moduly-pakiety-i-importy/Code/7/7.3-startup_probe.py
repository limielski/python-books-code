from pathlib import Path
from tempfile import TemporaryDirectory
import subprocess
import sys


def run(python, *args, cwd):
    result = subprocess.run(
        [str(python), "-I", "-B", *args],
        cwd=cwd, capture_output=True,
        text=True, encoding="utf-8", check=True,
        timeout=60,
    )
    if result.stderr:
        raise RuntimeError(result.stderr)
    return result.stdout.strip()


if not __debug__:
    raise SystemExit("Uruchom bez -O i -OO")

def main():
    with TemporaryDirectory() as name:
        work = Path(name).resolve()
        run(sys.executable, "-m", "venv", "--without-pip",
            str(work / "env"), cwd=work)
        python = work / "env/bin/python"
        site = Path(run(python, "-c",
            "import sysconfig; print(sysconfig.get_path('purelib'))",
            cwd=work)).resolve()
        assert site.is_relative_to(work / "env")
        extra = site / "probe_extra"
        extra.mkdir()
        (extra / "t7r07_hook.py").write_text(
            'seen = set()\n\n'
            'def emit(label):\n'
            '    if label not in seen:\n'
            '        seen.add(label)\n'
            '        print(label)\n\n'
            'def legacy():\n    emit("Legacy")\n'
            'def modern():\n    emit("Modern")\n',
            encoding="utf-8",
        )
        pth = site / "probe.pth"
        pth.write_text("probe_extra\n", encoding="utf-8")
        code = ("import importlib.util; "
                "print(importlib.util.find_spec('t7r07_hook') is not None)")
        print("Path:", run(python, "-c", code, cwd=work))
        pth.write_text(
            "probe_extra\nimport t7r07_hook; t7r07_hook.legacy()\n",
            encoding="utf-8",
        )
        print("Legacy only:", run(python, "-c", 'print("Body")',
                                 cwd=work).replace("\n", " | "))
        (site / "probe.start").write_text(
            "t7r07_hook:modern\n", encoding="utf-8",
        )
        print("Paired:", run(python, "-c", 'print("Body")',
                            cwd=work).replace("\n", " | "))
        print("Without site:", run(python, "-S", "-c", 'print("Body")',
                                  cwd=work))


if __name__ == "__main__":
    main()
