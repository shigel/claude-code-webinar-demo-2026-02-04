#!/usr/bin/env bash
set -euo pipefail

cd "$(git rev-parse --show-toplevel)"

echo "== init: sanity checks =="
git status --porcelain || true

# Install deps (projectに合わせてどれか1つに寄せてOK)
if [ -f package-lock.json ]; then
  npm ci
fi

# Run tests (同様にプロジェクトに合わせて一本化推奨)
if [ -f package.json ]; then
  npm test
fi

# Stamp (Stop hookが参照)
mkdir -p .claude
date -Iseconds > .claude/last_test_passed

echo "== init: OK =="
