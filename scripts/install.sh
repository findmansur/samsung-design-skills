#!/usr/bin/env bash
set -euo pipefail

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
PLUGIN_NAME="samsung-one-ui"
GLOBAL_PLUGINS_DIR="${HOME}/.gemini/config/plugins"

usage() {
  cat <<EOF
Usage:
  ./scripts/install.sh --global
      Links this repository as a global Antigravity plugin at:
      ${GLOBAL_PLUGINS_DIR}/${PLUGIN_NAME}
      Every workspace on this machine will automatically follow Samsung One UI rules & skills.

  ./scripts/install.sh --project <path> [--copy]
      Registers this plugin inside <path>/.agents/plugins.json (default, stays synced with this repo),
      or with --copy, copies standalone rules + skills into <path>/.agents/ and <path>/skills/.
EOF
}

if [[ $# -lt 1 ]]; then
  usage
  exit 1
fi

case "$1" in
  --global)
    mkdir -p "${GLOBAL_PLUGINS_DIR}"
    TARGET="${GLOBAL_PLUGINS_DIR}/${PLUGIN_NAME}"
    if [[ -L "${TARGET}" || -e "${TARGET}" ]]; then
      rm -rf "${TARGET}"
    fi
    ln -s "${REPO_ROOT}" "${TARGET}"
    echo "Installed global Antigravity plugin: ${TARGET} -> ${REPO_ROOT}"
    ;;

  --project)
    if [[ $# -lt 2 ]]; then
      echo "Error: --project requires a target directory path." >&2
      exit 1
    fi
    TARGET_PROJECT="$(cd "$2" && pwd)"
    MODE="${3:-inherit}"

    if [[ "${MODE}" == "--copy" ]]; then
      mkdir -p "${TARGET_PROJECT}/.agents/rules" "${TARGET_PROJECT}/skills"
      cp "${REPO_ROOT}/.agents/rules/samsung-one-ui-core.md" "${TARGET_PROJECT}/.agents/rules/"
      cp "${REPO_ROOT}/.agents/rules/samsung-one-ui-frontend.md" "${TARGET_PROJECT}/.agents/rules/"
      python3 - "${TARGET_PROJECT}/.agents/skills.json" <<'PYEOF'
import json, os, sys
skills_json = sys.argv[1]
data = {"entries": []}
if os.path.exists(skills_json):
    with open(skills_json, "r", encoding="utf-8") as f:
        data = json.load(f)
entries = data.setdefault("entries", [])
entry = {"path": "skills"}
if entry not in entries:
    entries.append(entry)
with open(skills_json, "w", encoding="utf-8") as f:
    json.dump(data, f, indent=2)
    f.write("\n")
PYEOF
      cp -R "${REPO_ROOT}/skills/"* "${TARGET_PROJECT}/skills/"
      echo "Copied standalone Samsung One UI rules & skills into ${TARGET_PROJECT}"
    else
      mkdir -p "${TARGET_PROJECT}/.agents"
      PLUGINS_JSON="${TARGET_PROJECT}/.agents/plugins.json"
      python3 - "${PLUGINS_JSON}" "${REPO_ROOT}" <<'PYEOF'
import json, os, sys
plugins_json, repo_root = sys.argv[1], sys.argv[2]
parent_dir = os.path.dirname(repo_root)
data = {"entries": []}
if os.path.exists(plugins_json):
    with open(plugins_json, "r", encoding="utf-8") as f:
        data = json.load(f)
entries = data.setdefault("entries", [])
entry = {"path": parent_dir, "include_only": [os.path.basename(repo_root)]}
if entry not in entries:
    entries.append(entry)
with open(plugins_json, "w", encoding="utf-8") as f:
    json.dump(data, f, indent=2)
    f.write("\n")
PYEOF
      echo "Registered Samsung One UI plugin in ${PLUGINS_JSON}"
    fi
    ;;

  -h|--help)
    usage
    ;;

  *)
    echo "Unknown option: $1" >&2
    usage
    exit 1
    ;;
esac
