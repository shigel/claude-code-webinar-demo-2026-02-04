#!/usr/bin/env bash
set -euo pipefail

cd "${CLAUDE_PROJECT_DIR:-.}"

# 直近でテスト通した印がないなら止めない
if [ ! -f .claude/last_test_passed ]; then
  echo "Harness gate: tests not verified. Run ./scripts/init.sh before stopping." >&2
  exit 2
fi

# 変更が大きいのにコミットしてなければ止めない（閾値は好みで）
changed_files="$(git diff --name-only | wc -l | tr -d ' ')"
if [ "${changed_files}" -ge 5 ]; then
  echo "Harness gate: ${changed_files} files changed without commit. Commit your progress before stopping." >&2
  exit 2
fi

# OK
exit 0
