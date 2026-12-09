from pathlib import PurePosixPath, PureWindowsPath

examples = (
    "/dane/odczyty.txt",
    "C:/dane/odczyty.txt",
    "C:dane/odczyty.txt",
    "//server/share/odczyty.txt",
)
for text in examples:
    print(text, PurePosixPath(text).is_absolute(),
          PureWindowsPath(text).is_absolute())
