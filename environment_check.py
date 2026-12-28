"""Check whether Python and Git are available on this computer."""
import platform
import shutil
import sys

print("ADOBE CHALLENGE 2 – ENVIRONMENT CHECK")
print("Operating system:", platform.platform())
print("Python version:", sys.version.split()[0])
print("Python executable:", sys.executable)
print("Git available:", "Yes" if shutil.which("git") else "No")
print("\nIDE check: Open your chosen IDE (for example, VS Code) and record its name/version in learning_log.md.")
