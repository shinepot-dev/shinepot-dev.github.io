#!/bin/zsh
# Builds, checks that every app page answers, then publishes www.shinepot.com.
# Usage: ./publish.sh "Add <app>"
set -euo pipefail
cd "${0:A:h}"
git pull -q --ff-only
python3 build.py
bad=$(grep -hv 'rel="canonical"' games/index.html tools/index.html | grep -oE 'href="(/[a-z0-9-]+-site/[^"]*|https://[^"]+)"' | sed 's/^href="//;s/"$//' | sort -u | sed 's|^/|https://www.shinepot.com/|' |
  xargs -P 8 -I{} curl -sL --retry 2 -m 20 -o /dev/null -w '%{http_code} {}\n' {} | grep -v '^200 ' || true)
[[ -z $bad ]] || { echo "Not published, these pages do not open:\n$bad"; exit 1; }
git add -A
git diff --cached --quiet && { echo "Nothing changed."; exit 0; }
git commit -q -m "${1:-Update site}"
git push -q origin HEAD:main
echo "Published: https://www.shinepot.com/ (live in about a minute)"
