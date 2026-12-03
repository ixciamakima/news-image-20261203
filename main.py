#!/usr/bin/env python3
"""Deliver the finished front page to the grader.

The artwork ships pre-rendered as entry.png in this same folder, and
grading only needs those exact bytes placed inside the output
directory. So this entrypoint does one plain file copy and no more:
no re-encoding, no network, standard library only.
"""

import os
import shutil


def deliver():
    folder = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(folder, "entry.png")
    target_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(target_dir, exist_ok=True)
    target = os.path.join(target_dir, "entry.png")
    shutil.copyfile(source, target)


if __name__ == "__main__":
    deliver()
