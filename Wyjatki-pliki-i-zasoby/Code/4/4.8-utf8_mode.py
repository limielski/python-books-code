import locale
import os
import subprocess
import sys

# Wybieramy istniejace locale UTF-8 inne niz C/POSIX.
previous = locale.setlocale(locale.LC_CTYPE)
chosen = None
try:
    for candidate in ("C.UTF-8", "en_US.UTF-8", "UTF-8"):
        try:
            locale.setlocale(locale.LC_CTYPE, candidate)
        except locale.Error:
            continue
        if locale.getencoding().lower().replace("-", "") == "utf8":
            chosen = candidate
            break
finally:
    locale.setlocale(locale.LC_CTYPE, previous)

if chosen is None:
    print("No UTF-8 locale for default comparison")
else:
    env = {k: v for k, v in os.environ.items() if not k.startswith("PYTHON")}
    env.update(LC_ALL=chosen, PYTHONCOERCECLOCALE="0")
    probe = (
        "import sys, os, codecs\n"
        "f = open(os.devnull, 'r')\n"
        "print(sys.flags.utf8_mode, codecs.lookup(f.encoding).name)\n"
        "f.close()\n"
    )
    for label, flags in (("Default", []), ("Off", ["-X", "utf8=0"]),
                         ("On", ["-X", "utf8=1"])):
        p = subprocess.run([sys.executable, *flags, "-c", probe],
                           env=env, capture_output=True, text=True,
                           check=True, timeout=10)
        print(label + ":", p.stdout.strip())
    env["LC_ALL"] = "C"
    p = subprocess.run([sys.executable, "-X", "utf8=0", "-c", probe],
                       env=env, capture_output=True, text=True,
                       check=True, timeout=10)
    print("C/off:", p.stdout.strip())
