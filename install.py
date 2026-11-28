#!/usr/bin/env python3
"""Install this pack without overwriting skills or changing OpenCode configuration."""
import argparse
import shutil
import tempfile
from pathlib import Path

NAMES = ('abi-n8n-native', 'abi-backend-engineering', 'abi-debugging', 'abi-code-review')

def install(source, target, dry_run=False):
    source, target = Path(source), Path(target).expanduser().resolve()
    for name in NAMES:
        if not (source / name / 'SKILL.md').is_file():
            raise ValueError(f'Missing skill: {name}')
        dst = target / name
        if dst.exists() or dst.is_symlink():
            raise FileExistsError(f'Refusing to overwrite {dst}. Back up and remove that skill explicitly before updating.')
    if dry_run:
        print(f'Would install {len(NAMES)} skills into {target}')
        return
    target.mkdir(parents=True, exist_ok=True)
    installed = []
    with tempfile.TemporaryDirectory(prefix='.abi-install-', dir=target) as stage:
        for name in NAMES:
            shutil.copytree(source / name, Path(stage) / name)
        try:
            for name in NAMES:
                dst = target / name
                # Exclusive creation avoids replacing an existing directory.
                dst.mkdir()
                installed.append(dst)
                shutil.copytree(Path(stage) / name, dst, dirs_exist_ok=True)
        except Exception:
            for dst in reversed(installed):
                shutil.rmtree(dst)
            raise
    print(f'Installed {len(NAMES)} skills into {target}')
    print('Open a fresh OpenCode session. Provider, MCP, plugins and AGENTS.md were not changed.')

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    scope = parser.add_mutually_exclusive_group(required=True)
    scope.add_argument('--global', dest='global_scope', action='store_true')
    scope.add_argument('--project', type=Path, help='Project root; installs into .opencode/skills')
    scope.add_argument('--dest', type=Path, help='Explicit skills directory')
    parser.add_argument('--dry-run', action='store_true')
    args = parser.parse_args()
    target = Path.home()/'.config/opencode/skills' if args.global_scope else (args.project/'.opencode/skills' if args.project else args.dest)
    try:
        install(Path(__file__).resolve().parent/'skills', target, args.dry_run)
    except (OSError, ValueError) as exc:
        parser.exit(1, f'Installation stopped: {exc}\n')

if __name__ == '__main__':
    main()
