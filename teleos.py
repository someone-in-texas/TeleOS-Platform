#!/usr/bin/env python3
"""TeleOS Platform command-line entry point."""
import argparse
import subprocess
import sys

sys.dont_write_bytecode = True
from contract import bundle
from tools import baseline, boot_review, bundles, compat, parity, release, workspace
from tools.core import Problem


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    checks = commands.add_parser("verify", help="run offline Platform checks and scoped tests")
    checks.add_argument("--integration", action="store_true", help="also verify Mac, Gallery and Universal commits")
    doctor = commands.add_parser("doctor", help="inspect repositories without fetching")
    doctor.add_argument("--config")
    doctor.add_argument("--share", action="store_true", help="omit local branch, revision and version values")
    work = commands.add_parser("work", help="prepare ignored scratch directories")
    work.add_argument("--gallery", action="store_true", help="also clone or reuse the public Gallery draft")
    inventory = commands.add_parser("parity", help="show target gaps and check the generated dashboard")
    inventory.add_argument("--write", action="store_true", help="regenerate the dashboard")
    inventory.add_argument("--id", help="show the acceptance test and evidence for one requirement")
    audit = commands.add_parser("reference", help="verify committed public source bytes")
    audit.add_argument("--gallery", action="store_true", help="also verify the independent Gallery seed")
    audit.add_argument("--against", metavar="SHA", help="show affected tests at a public Mac revision")
    results = commands.add_parser("results", help="validate an evidence report")
    results.add_argument("file")
    results.add_argument("--revision", help="require this exact tested product commit")
    results.add_argument("--target", choices=parity.TARGETS)
    coordination = commands.add_parser("release", help="report recorded releases and compatibility gaps")
    coordination.add_argument("--file", default=release.DEFAULT, help="alternate coordination record")
    coordination.add_argument("--review", help="separate reviewed evidence index")
    modes = coordination.add_mutually_exclusive_group()
    modes.add_argument("--coordinated", action="store_true", help="require approved native parity evidence")
    modes.add_argument("--preview", action="store_true", help="assess a labeled source preview")
    modes.add_argument("--stable", action="store_true", help="assess the stable product candidates")
    boot_review.options(commands.add_parser("boot-review", help="compare committed Boot and Universal inputs offline"))
    site = commands.add_parser("site", help="advisory comparison with published releases")
    site.add_argument("--live", action="store_true", help="also read public teleos.games Markdown over HTTPS")
    site.add_argument("--config", help="optional workspace file for the local comparison")
    site.add_argument("--public-source", action="append", choices=("mac", "universal", "platform"), default=[],
                      help="include a public repository without assuming a release (repeat per project)")
    site.add_argument("--follow-up", metavar="UTC", help="planned reconciliation in YYYY-MM-DDThh:mm:ssZ")
    staging = commands.add_parser("bundle", help="validate, inspect or stage reviewed resources")
    bundle.options(staging, "official")
    probe = commands.add_parser("compat", help="run the diagnostic in a synthetic Node environment")
    probe.add_argument("--reference", action="store_true", help="exercise the pinned public bridge too")
    args = parser.parse_args()
    if args.command == "verify":
        from tools import verify
        verify.run(args.integration)
    if args.command == "site":
        try:
            from tools import advisory
            advisory.report(args.live, args.follow_up, args.config, args.public_source)
        except Exception:
            print("Site advice unavailable. Check separately.")
        return 0
    if args.command == "boot-review":
        boot_review.report(args)
    if args.command == "release":
        mode = "preview" if args.preview else "stable" if args.stable else None
        release.report(args.file, args.coordinated, mode=mode, review=args.review)
    if args.command == "compat":
        compat.check(args.reference)
    if args.command == "bundle":
        bundles.run(args)
    if args.command == "parity":
        parity.report(args)
    if args.command == "reference":
        baseline.audit(args)
    if args.command == "results":
        from tools import readiness
        readiness.results(args.file, args.revision, args.target)
    if args.command == "doctor":
        return 0 if workspace.doctor(config=args.config, share=args.share) else 1
    if args.command == "work":
        workspace.prepare(gallery=args.gallery)


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (Problem, bundle.Invalid) as error:
        sys.exit(str(error))
    except (OSError, subprocess.SubprocessError, RuntimeError):
        sys.exit("Cannot complete this operation. Check permissions, paths and Git availability.")
