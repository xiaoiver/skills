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

printf '%s\n' 'Host checks (a missing tool matters only when the selected workflow needs it):'
check_command Node node
check_command npm npm
check_command FFmpeg ffmpeg
check_command FFprobe ffprobe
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
