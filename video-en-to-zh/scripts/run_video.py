#!/usr/bin/env python3
"""Start/resume this user's local video workflow without a Codex processing loop."""
import os
import sys
from pathlib import Path

project = Path('/home/wangpu/projects/VideoEng2Ch')
python = project / '.tools-venv/bin/python'
if not python.is_file():
    raise SystemExit('VideoEng2Ch runtime missing: /home/wangpu/projects/VideoEng2Ch/.tools-venv/bin/python')
if sys.argv[1:] == ['--models']:
    argv = [str(python), str(project / 'scripts/inventory_a800_models.py')]
else:
    args = sys.argv[1:]
    if not args: raise SystemExit('Usage: run_video.py VIDEO_URL [--status|--verify|--plan|--no-publish]')
    if not any(x in args for x in ('--start', '--run', '--status', '--verify', '--plan')): args.append('--start')
    argv = [str(python), str(project / 'scripts/video_workflow.py'), *args]
os.execv(str(python), argv)
