#!/usr/bin/env bash
#
# Build the formatted Word edition from the canonical Markdown source.
# Requires: pandoc (https://pandoc.org). Optional: a reference.docx in this
# directory for house styling.
#
set -euo pipefail
cd "$(dirname "$0")"
ROOT="../.."
OUT="${1:-Lodestar-Standards.docx}"
VERSION="$(cat "$ROOT/VERSION")"

command -v pandoc >/dev/null 2>&1 || {
  echo "pandoc is not installed. See https://pandoc.org/installing.html" >&2
  exit 1
}

TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT
COMBINED="$TMP/combined.md"
: > "$COMBINED"

PAGEBREAK='```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```'

first=1
while IFS= read -r rel; do
  case "$rel" in ''|\#*) continue;; esac
  f="$ROOT/$rel"
  [ -f "$f" ] || { echo "missing file listed in manifest: $rel" >&2; exit 1; }
  if [ "$first" -eq 0 ]; then printf '\n%s\n\n' "$PAGEBREAK" >> "$COMBINED"; fi
  # strip the leading YAML frontmatter block, then append the body
  awk '
    NR==1 && $0=="---" { fs=1; next }
    fs==1 && $0=="---" { fs=2; next }
    fs==1 { next }
    { print }
  ' "$f" >> "$COMBINED"
  printf '\n\n' >> "$COMBINED"
  first=0
done < manifest.txt

REF_ARG=()
[ -f reference.docx ] && REF_ARG=(--reference-doc=reference.docx)

pandoc "$COMBINED" \
  --metadata-file=metadata.yaml \
  --metadata=date:"Founding Edition, v${VERSION}, 2026" \
  --from=markdown+yaml_metadata_block \
  --toc --toc-depth=1 \
  "${REF_ARG[@]}" \
  -o "$OUT"

echo "Built $OUT (version $VERSION)"
