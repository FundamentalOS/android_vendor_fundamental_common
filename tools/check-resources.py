#!/usr/bin/env python3
#
# Copyright (C) 2026 FundamentalOS
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#      http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.
"""Finds resources that we added to files of AOSP or LineageOS. They belong into fundamental_*.xml.

    check-resources.py [REPOSITORY...]

Run it at the top of the source tree. Without arguments it checks the repositories below. A value of
an existing resource may be changed where it is, and an overlay may give a value to a resource of
AOSP in any file.
"""
import re
import subprocess
import sys

REPOSITORIES = """
    device/google/caimito device/google/zumapro frameworks/base frameworks/opt/telephony
    packages/apps/Dialer packages/apps/Etar packages/apps/ExactCalculator packages/apps/Launcher3
    packages/apps/Recorder packages/apps/Settings packages/apps/SimpleDeviceConfig
    packages/apps/ThemePicker packages/apps/Updater vendor/fundamental/common
""".split()

AUTHOR = "FundaAgent"
SINCE = "2026-01-01"  # before our first commit; keeps git from walking all of AOSP
OURS = re.compile(r"(^|/)fundamental_[^/]*\.xml$")
ELEMENT = re.compile(
    r"<(string|bool|dimen|integer|color|style|string-array|integer-array|array|plurals|item|attr"
    r'|declare-styleable|java-symbol|fraction|drawable|id)(?=\s)([^>]*?\bname="([^":]+)"[^>]*)>'
)


def git(repository, *arguments):
    return subprocess.run(
        ["git", "-C", repository, *arguments], capture_output=True, text=True, errors="replace"
    ).stdout


def names(text):
    """The resources that a file declares, without what is inside of styles and styleables."""
    text = re.sub(r"<!--.*?-->", "", text, flags=re.S)
    text = re.sub(r"(<(declare-styleable|style)\b[^>]*[^/]>).*?</\2>", r"\1", text, flags=re.S)
    return {
        (kind, name)
        for kind, attributes, name in ELEMENT.findall(text)
        if kind != "item" or "type=" in attributes
    }


def main():
    repositories = sys.argv[1:] or REPOSITORIES
    defined = set()
    for r in repositories:
        for f in git(r, "ls-files", "*fundamental_*.xml").split():
            defined |= {name for _, name in names(git(r, "show", f"HEAD:{f}"))}
    found = 0
    for r in repositories:
        log = git(
            r, "log", "--no-merges", f"--since={SINCE}", f"--author={AUTHOR}", "--name-only",
            "--format=@%h %s", "--", "*/values*/*.xml",
        )
        commit = None
        for line in log.splitlines():
            if line.startswith("@"):
                commit = line[1:]
            elif line and not OURS.search(line):
                h = commit.split()[0]
                new = names(git(r, "show", f"{h}:{line}")) - names(git(r, "show", f"{h}^:{line}"))
                new &= names(git(r, "show", f"HEAD:{line}"))
                if "overlay" in line:
                    new = {n for n in new if n[1] in defined}
                if new:
                    found += 1
                    print(f"{r}: {commit}\n    {line}: " + ", ".join(sorted(n for _, n in new)))
    print(f"{found} to move" if found else "resources: OK")
    return found > 0


if __name__ == "__main__":
    sys.exit(main())
