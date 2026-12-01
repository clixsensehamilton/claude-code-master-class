#!/usr/bin/env bash
# Check every module, then render each module's slides.md to dist/ as HTML.
# Usage: ./build.sh            check + build (HTML only)
#        ./build.sh --check    check only
#        FORMATS="html pdf pptx" ./build.sh   also render PDF and PPTX
set -euo pipefail
cd "$(dirname "$0")"
case "${1:-}" in
  ""|--check) ;;
  *) echo "usage: $0 [--check]" >&2; exit 2 ;;
esac
python3 tools/check_modules.py .
[[ "${1:-}" == "--check" ]] && exit 0

# PDF/PPTX need Chromium. Use CHROME_PATH if set, else a system browser, else the
# shared Playwright browser cache (newest). Never downloads a browser.
have_browser() {
  local b
  for b in google-chrome chromium chromium-browser microsoft-edge; do
    command -v "$b" >/dev/null 2>&1 && return 0
  done
  return 1
}
if [[ -z "${CHROME_PATH:-}" ]] && ! have_browser; then
  pw=$(ls -d "$HOME"/.cache/ms-playwright/chromium-*/chrome-linux*/chrome 2>/dev/null | sort -V | tail -n 1 || true)
  if [[ -n "$pw" ]]; then export CHROME_PATH="$pw"; fi
fi
if [[ -z "${CHROME_PATH:-}" ]] && ! have_browser; then
  echo "no Chromium found; set CHROME_PATH or install via the playwright skill" >&2
  exit 1
fi

shopt -s nullglob
mkdir -p dist
built=0
for m in modules/*/; do
  [[ -f "$m/slides.md" ]] || continue
  n=$(basename "$m")
  for fmt in ${FORMATS:-html}; do
    flag=()
    [[ "$fmt" != html ]] && flag=(--"$fmt")
    npx --yes @marp-team/marp-cli@4 --theme-set theme/masterclass.css \
      --no-stdin --html --allow-local-files ${flag[@]+"${flag[@]}"} "$m/slides.md" -o "dist/$n.$fmt"
    built=$((built + 1))
  done
done
echo "Built $built files in dist/"
