#!/usr/bin/env python3

import shutil
import sys
from pathlib import Path

# The client's own OpenCode skills directory on their host.
source_dir = Path.home() / ".config" / "opencode" / "skills"

# Generated directory inside the cloned job_search repository.
script_dir = Path(__file__).resolve().parent
destination_dir = script_dir / "host-skills"
staging_dir = script_dir / "host-skills.tmp"

if not source_dir.is_dir():
    print(f"OpenCode skills directory not found: {source_dir}")
    print("Creating an empty skills directory.")
    source_dir.mkdir(parents=True, exist_ok=True)

shutil.rmtree(staging_dir, ignore_errors=True)
staging_dir.mkdir(parents=True, exist_ok=True)

copied = 0

for skill in sorted(source_dir.iterdir()):
    try:
        # Resolve symlinks to their actual target folders.
        actual_path = skill.resolve(strict=True)
    except (OSError, RuntimeError) as error:
        print(f"Skipping broken skill link: {skill.name} ({error})")
        continue

    target = staging_dir / skill.name

    try:
        if actual_path.is_dir():
            shutil.copytree(actual_path, target, symlinks=False)
        elif actual_path.is_file():
            shutil.copy2(actual_path, target)
        else:
            continue

        copied += 1

    except (OSError, shutil.Error) as error:
        print(f"Failed to copy skill {skill.name}: {error}", file=sys.stderr)
        shutil.rmtree(staging_dir, ignore_errors=True)
        sys.exit(1)

# Replace the previous generated skills with the current host skills.
shutil.rmtree(destination_dir, ignore_errors=True)
staging_dir.rename(destination_dir)

print(f"Prepared {copied} skill(s) from {source_dir}")
