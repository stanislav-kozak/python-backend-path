"""Print basic info about a env"""

import platform
import sys


def show_info() -> None:
    print(f"Python version: {sys.version}")
    print(f"Operating system: {platform.system()} {platform.release()}")
    print(f"Path to the running interpreter: {sys.executable}")
    print(f"Environment info for {sys.argv[1] if len(sys.argv) > 1 else 'default'}")


def main() -> None:
    show_info()


main()
