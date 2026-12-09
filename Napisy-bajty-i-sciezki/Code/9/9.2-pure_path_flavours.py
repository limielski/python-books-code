from pathlib import PurePosixPath, PureWindowsPath

text = r"dane\odczyty.txt"
print(PurePosixPath(text).parts)
print(PureWindowsPath(text).parts)
