#!/usr/bin/env bash
set -u

check_command() {
  local label="$1" command_name="$2"
  if command -v "$command_name" >/dev/null 2>&1; then
    printf 'OK       %-10s %s\n' "$label" "$(command -v "$command_name")"
  else
    printf 'MISSING  %-10s %s\n' "$label" 'not found on PATH'
  fi
}

case "$#:${1-}" in
  0:|1:--hypit) ;;
  *) printf 'Usage: %s [--hypit]\n' "$0" >&2; exit 2 ;;
esac

check_command FFmpeg ffmpeg
check_command FFprobe ffprobe
check_command Python3 python3
if [[ $# -eq 0 ]]; then
  check_command Node node
  if command -v hyperframes >/dev/null 2>&1 && hyperframes --version; then
    printf '%s\n' 'OK       HyperFrames CLI on PATH'
  elif command -v npx >/dev/null 2>&1 && npx --offline --yes hyperframes --version 2>/dev/null; then
    printf '%s\n' 'OK       HyperFrames CLI available via npx'
  else
    printf '%s\n' 'MISSING  HyperFrames: run npx hyperframes --version in the project; see references/setup.md.'
  fi
  printf '%s\n' 'YouMind: check the image, video or audio tools needed for this edit in the active workspace.'
  exit 0
fi

check_command Node node
check_command npm npm
check_command Hypit hypit
check_command uv uv

if command -v node >/dev/null 2>&1; then node --version; fi
if command -v npm >/dev/null 2>&1; then npm --version; fi
if command -v hypit >/dev/null 2>&1; then
  hypit version || printf '%s\n' 'WARNING  Hypit exists but version check failed.'
else
  printf '%s\n' 'NOTE     Check for a project-local Hypit via npm exec --no -- hypit version.'
fi
printf '%s\n' 'NOTE     Check the Hypit skill, selected Profile, renderer and model services separately; see references/setup.md.'
