#!/usr/bin/env bash
# Common utilities used by the launcher and supporting scripts.

# shellcheck shell=bash

if [[ -n "${BOOTSTRAP_LIB_UTIL_LOADED:-}" ]]; then
  return 0
fi
BOOTSTRAP_LIB_UTIL_LOADED=1

bs_iso_timestamp() {
  date -u +"%Y-%m-%dT%H:%M:%SZ"
}

bs_sha256_file() {
  local path="$1"
  if command -v shasum >/dev/null 2>&1; then
    shasum -a 256 "$path" | awk '{print $1}'
  else
    sha256sum "$path" | awk '{print $1}'
  fi
}

# Validate that a project_id matches schemas/project.schema.json pattern.
bs_validate_project_id() {
  local id="$1"
  if [[ ! "$id" =~ ^[a-z0-9][a-z0-9-]{1,62}[a-z0-9]$ ]]; then
    return 1
  fi
  return 0
}

# Validate semver "X.Y.Z".
bs_validate_semver() {
  local v="$1"
  if [[ ! "$v" =~ ^[0-9]+\.[0-9]+\.[0-9]+$ ]]; then
    return 1
  fi
  return 0
}

bs_require_command() {
  local cmd="$1"
  if ! command -v "$cmd" >/dev/null 2>&1; then
    return 1
  fi
}

# Homebrew python3 is often missing PyYAML. Prefer a python that can load OKF YAML.
bs_prefer_python_with_yaml() {
  if python3 -c 'import yaml' >/dev/null 2>&1; then
    return 0
  fi
  local candidate
  for candidate in /usr/bin/python3 /usr/local/bin/python3; do
    if [[ -x "$candidate" ]] && "$candidate" -c 'import yaml' >/dev/null 2>&1; then
      export PATH="$(dirname "$candidate"):${PATH}"
      return 0
    fi
  done
  return 1
}

# Homebrew python3 is often missing PyYAML. Prefer a python that can load OKF YAML.
bs_prefer_python_with_yaml() {
  if python3 -c 'import yaml' >/dev/null 2>&1; then
    return 0
  fi
  local candidate
  for candidate in /usr/bin/python3 /usr/local/bin/python3; do
    if [[ -x "$candidate" ]] && "$candidate" -c 'import yaml' >/dev/null 2>&1; then
      export PATH="$(dirname "$candidate"):${PATH}"
      return 0
    fi
  done
  return 1
}

# Stable PATH sanitiser: rejects path traversal and absolute paths.
bs_safe_relpath() {
  local p="$1"
  if [[ "$p" == /* ]]; then
    return 1
  fi
  if [[ "$p" == *".."* ]]; then
    return 1
  fi
  printf '%s' "$p"
}
