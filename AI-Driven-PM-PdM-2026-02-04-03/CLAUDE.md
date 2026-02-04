# Working Agreement (Harness)

## Session start ritual
1. Read `harness/claude-progress.txt`
2. Read `harness/feature_list.json`
3. Run `./scripts/init.sh` (must pass)

## How to work
- Work on exactly ONE feature (the highest-priority `passes=false` item).
- Do not edit/remove tests to "make it pass".
- After implementing: run `./scripts/init.sh` again.
- Only then set that feature's `passes` to `true`.

## Session end
- Append a short note to `harness/claude-progress.txt`
- Make a git commit with a descriptive message.
- Keep the repo in a merge-ready state (no broken tests).
