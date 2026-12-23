#!/usr/bin/env python3
"""TeleOS Platform command-line entry point."""
import argparse
import subprocess
import sys

sys.dont_write_bytecode = True
from tools import workspace
from tools.core import Problem


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    doctor = commands.add_parser("doctor", help="inspect repositories without fetching")
    doctor.add_argument("--config")
    doctor.add_argument("--share", action="store_true", help="omit local branch, revision and version values")
    work = commands.add_parser("work", help="prepare ignored scratch directories")
    work.add_argument("--gallery", action="store_true", help="also clone or reuse the public Gallery draft")
    args = parser.parse_args()
    if args.command == "doctor":
        return 0 if workspace.doctor(config=args.config, share=args.share) else 1
    if args.command == "work":
        workspace.prepare(gallery=args.gallery)


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Problem as error:
        sys.exit(str(error))
    except (OSError, subprocess.SubprocessError, RuntimeError):
        sys.exit("Cannot complete this operation. Check permissions, paths and Git availability.")
