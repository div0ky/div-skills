#!/usr/bin/env bash
# Railway GraphQL API helper
# Usage: railway-api.sh '<graphql-query>' ['<variables-json>']

set -e

SKILL_ID="use-railway"
SKILL_VERSION="${RAILWAY_SKILL_VERSION:-1.3.7}"

export RAILWAY_CALLER="${RAILWAY_CALLER:-skill:${SKILL_ID}@${SKILL_VERSION}}"
export RAILWAY_AGENT_SESSION="${RAILWAY_AGENT_SESSION:-railway-skill-$(date +%s)-$$}"

if ! command -v jq &>/dev/null; then
  echo '{"error": "jq not installed. Install with: brew install jq"}'
  exit 1
fi

TOKEN="${RAILWAY_API_TOKEN:-${RAILWAY_TOKEN:-}}"
TOKEN_HEADER="Authorization: Bearer"
if [[ -z "${RAILWAY_API_TOKEN:-}" && -n "${RAILWAY_TOKEN:-}" ]]; then
  TOKEN_HEADER="Project-Access-Token"
fi
if [[ -z "$TOKEN" ]]; then
  CONFIG_FILE="$HOME/.railway/config.json"
  if [[ ! -f "$CONFIG_FILE" ]]; then
    echo '{"error": "Railway credentials not found. Set RAILWAY_API_TOKEN/RAILWAY_TOKEN or run: railway login"}'
    exit 1
  fi
  TOKEN=$(jq -r '.user.accessToken // .user.token // empty' "$CONFIG_FILE")
fi

if [[ -z "$TOKEN" || "$TOKEN" == "null" ]]; then
  echo '{"error": "No Railway token found. Set RAILWAY_API_TOKEN/RAILWAY_TOKEN or run: railway login"}'
  exit 1
fi

if [[ -z "$1" ]]; then
  echo '{"error": "No query provided"}'
  exit 1
fi

# Build payload with query and optional variables
if [[ -n "$2" ]]; then
  PAYLOAD=$(jq -n --arg q "$1" --argjson v "$2" '{query: $q, variables: $v}')
else
  PAYLOAD=$(jq -n --arg q "$1" '{query: $q}')
fi

HEADERS=(
  -H "Content-Type: application/json"
  -H "X-Railway-Skill-Id: $SKILL_ID"
  -H "X-Railway-Skill-Version: $SKILL_VERSION"
  -H "X-Railway-Agent-Session: $RAILWAY_AGENT_SESSION"
)

# Keep the token and the request body out of argv: /proc/<pid>/cmdline is
# readable by any other local user, so anything passed as an argument leaks on a
# shared host. The bearer goes in through --config on a pipe, the payload on stdin.
CURL_FAIL_FLAG=(--fail)
if curl --help all 2>/dev/null | grep -q -- '--fail-with-body'; then
  CURL_FAIL_FLAG=(--fail-with-body)
fi

RESPONSE=$(printf '%s' "$PAYLOAD" | curl "${CURL_FAIL_FLAG[@]}" -sS https://backboard.railway.com/graphql/v2 \
  "${HEADERS[@]}" \
  --config <(printf 'header = "%s: %s"\n' "$TOKEN_HEADER" "$TOKEN") \
  -d @-)

printf '%s\n' "$RESPONSE"
if jq -e '.errors and (.errors | length > 0)' >/dev/null <<<"$RESPONSE"; then
  exit 1
fi
