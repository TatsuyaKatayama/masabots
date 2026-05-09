#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
WORKSPACE_DIR="$(cd "${ROOT_DIR}/.." && pwd)"

if [[ ! -d "${WORKSPACE_DIR}/masatools" ]]; then
  echo "masatools checkout not found at ${WORKSPACE_DIR}/masatools" >&2
  echo "Run this test from a workspace that contains sibling masabots and masatools directories." >&2
  exit 1
fi

cd "${ROOT_DIR}"

echo "Building masabots-base:latest"
docker build -t masabots-base:latest base-image/

echo "Building Gemini CLI example bot"
docker compose -f agents/gemini_cli-example-bot/docker-compose.yml build

echo "Building Codex CLI example bot"
docker compose -f agents/codex-example-bot/docker-compose.yml build

check_image() {
  local image="$1"
  local agent_id="$2"
  local cli="$3"

  echo "Checking ${image}"
  docker run --rm "${image}" sh -lc "
    set -e
    test \"\$AGENT_ID\" = \"${agent_id}\"
    command -v ${cli}
    ${cli} --help >/tmp/${cli}-help.txt
    test -s /tmp/${cli}-help.txt
    /opt/venv/bin/python -c 'import ulid, nats, boto3'
    test -d /app/masatools/masatools
  "
}

check_image "masabots/gemini_cli-example-bot:latest" "gemini_cli-example-bot" "gemini"
check_image "masabots/codex-example-bot:latest" "codex-example-bot" "codex"

echo "Example bot startup checks passed"
