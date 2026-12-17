#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-or-later
"""Read-only, local diagnostics for DS OS and the upstream Android runtime."""
import argparse
from pathlib import Path
import subprocess
from datetime import datetime

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--adb", default="adb")
    parser.add_argument("--serial", help="ADB device serial if several devices are connected")
    parser.add_argument("--upstream", action="store_true", help="Read the original iDroid app instead of DS OS")
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    output = args.output or Path("ds-diagnostics-" + datetime.now().strftime("%Y%m%d-%H%M%S"))
    output.mkdir(parents=True, exist_ok=False)
    package = "dev.idroid.panel" if args.upstream else "com.ds.os"
    adb = [args.adb] + (["-s", args.serial] if args.serial else [])
    def capture(filename, *cmd):
        try:
            done = subprocess.run(adb + list(cmd), capture_output=True, timeout=30)
            if done.returncode == 0:
                (output / filename).write_bytes(done.stdout)
                return True
            (output / (filename + ".error.txt")).write_bytes(done.stderr + done.stdout)
        except (OSError, subprocess.TimeoutExpired) as e:
            (output / (filename + ".error.txt")).write_text(str(e), encoding="utf-8")
        return False
    for prop in ("ro.product.manufacturer", "ro.product.model", "ro.soc.model", "ro.build.version.release", "ro.build.version.sdk", "ro.build.version.security_patch"):
        capture(prop + ".txt", "shell", "getprop", prop)
    capture("kernel.txt", "shell", "uname", "-r")
    capture("memory.txt", "shell", "cat", "/proc/meminfo")
    capture("app-memory.txt", "shell", "dumpsys", "meminfo", package)
    capture("display.txt", "shell", "dumpsys", "display")
    capture("thermal.txt", "shell", "dumpsys", "thermalservice")
    for name in ("gpu-host.log", "gpu-probe.log", "ikernel.log", "fwprep.log"):
        capture(name, "exec-out", "run-as", package, "cat", "files/" + name)
    (output / "README.txt").write_text("Local diagnostics only. Review all files for personal details before sharing. "
        "If run-as is denied, export diagnostics from the runtime's in-app feedback/settings instead. "
        "No system settings were changed.\n", encoding="utf-8")
    print("Diagnostics written to", output)

if __name__ == "__main__":
    main()
