from pathlib import PurePosixPath, PureWindowsPath

print(PurePosixPath("ODCZYTY.TXT") == PurePosixPath("odczyty.txt"))
print(PureWindowsPath("ODCZYTY.TXT") == PureWindowsPath("odczyty.txt"))
