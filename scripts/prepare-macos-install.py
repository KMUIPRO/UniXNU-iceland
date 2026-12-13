#!/usr/bin/env python3
"""Prepare a fresh macOS Data seed for iceland packaging.

Runs on a macOS host (or a GitHub Actions macOS runner - no physical Mac needed):
  sudo python3 scripts/make-macos-data-seed.py (UniXNU) builds the first-install APFS Data
  seed from the OS disk image of the pinned IPSW, with --skip-setup and the 'unixnu'
  administrator account (UNIXNU_LAB_PASSWORD). The kernel binds the seed's Data volume
  UUID at build time (CONFIG_XNU_OWNER_DATA_VOLUME_UUID is rewritten automatically).

iceland uses the owner-root flow (VerifiedRoot via compile-time ICELAND_*_IMAGE_SHA256 pins
in package/IcelandSourceStorage.cpp), so no make-root-policies step is needed here.
"""
import argparse
import json
import os
import subprocess
import sys
import tomllib
from pathlib import Path

DEVICE = Path(__file__).resolve().parents[1]
ROOT = (DEVICE / tomllib.loads((DEVICE / 'board.toml').read_text())['package']['unixnu']).resolve()
sys.path.insert(0, str(ROOT / 'scripts'))
from unixnu.cli import parser as cli_parser, prepare
from unixnu.config import Context
from unixnu.ipsw import Ipsw


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    args = parser.parse_args()
    ctx = Context(cli_parser().parse_args(['build', 'kernel', '-D', str(DEVICE),
                                           '--os', 'macos-27']))
    prepare(ctx, ['kernel'])
    runtime = ctx.work / 'runtime'
    runtime.mkdir(parents=True, exist_ok=True)
    seed = runtime / 'data.dbr'
    if seed.exists():
        print(f'Data seed already present: {seed}')
        return
    password = os.environ.get('UNIXNU_LAB_PASSWORD', '')
    if not password or chr(0) in password:
        raise SystemExit('Set UNIXNU_LAB_PASSWORD to create the macOS administrator account')
    source = Ipsw(ctx)
    subprocess.run(['sudo', sys.executable, str(ROOT / 'scripts/make-macos-data-seed.py'),
                    str(source.disk_image('OS')), str(seed), '--gib',
                    str(ctx.board['payload']['runtime']['data_gib']), '--skip-setup',
                    '--user-stdin', '--auto-login'],
                   input=json.dumps({'name': 'unixnu', 'password': password}).encode(),
                   check=True)
    subprocess.run(['sudo', 'chown', str(os.getuid()), str(seed)], check=True)
    print(f'Data seed ready: {seed}')


if __name__ == '__main__':
    main()
