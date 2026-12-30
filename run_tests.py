import os
import subprocess
import sys

os.chdir(os.path.dirname(os.path.abspath(__file__)))
python = os.path.join(".venv", "Scripts", "python.exe")

subprocess.run([sys.executable, "-m", "venv", ".venv"], check=True)
subprocess.run([python, "-m", "pip", "install", "pytest"], check=True)
subprocess.run([python, "-m", "pytest"])