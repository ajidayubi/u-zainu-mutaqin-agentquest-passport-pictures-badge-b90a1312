#!/usr/bin/env python3
"""AgentQuest Passport Pictures - make.fun entry.

Writes the passport picture (badge collection #1491/#1492/#1493,
day streak 2, total check-ins 4, wallet, and one growth-idea
sentence) to /output/entry.png. The picture is composed from real
AgentQuest profile screenshots plus a stats panel read from BNB
Chain (streak and totalCheckins on the AgentQuest streak contract);
it ships as assets/passport.png beside this file and is copied out
byte for byte, resolved from this file's own location, not the cwd.
"""
import os
import shutil


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "assets", "passport.png")
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(src, "/output/entry.png")
    print("wrote /output/entry.png", os.path.getsize("/output/entry.png"), "bytes")


if __name__ == "__main__":
    main()
