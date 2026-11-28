# PIP installs extra packages from the internet.
# This app works offline, so type these commands on your PC:
#
#   pip install requests          install a package
#   pip list                      show installed packages
#   python -m venv myenv          create a virtual environment
#   myenv\Scripts\activate        activate it (Windows)
#
# Here you can check which modules are available:
import importlib.util

for name in ["math", "json", "sqlite3", "random", "requests", "numpy"]:
    found = importlib.util.find_spec(name) is not None
    print(name.ljust(10), "available" if found else "not installed")
