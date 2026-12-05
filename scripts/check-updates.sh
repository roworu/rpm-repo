#!/usr/bin/env bash
# bumps spec and sha256sums of packages whose upstream release is newer
set -euo pipefail

root=$(cd "$(dirname "$0")/.." && pwd)
cd "$root"

api() { curl -fsSL ${GH_TOKEN:+-H "Authorization: Bearer $GH_TOKEN"} "https://api.github.com/repos/$repo/$1"; }

for conf in packages/*/upstream; do
    dir=$(dirname "$conf")
    pkg=$(basename "$dir")
    spec=$dir/$pkg.spec
    unset repo tags
    . "$conf"

    if [ -n "${tags:-}" ]; then
        latest=$(api "tags?per_page=100" | jq -r '.[].name' | grep -E "$tags" | sed 's/^v//' | sort -V | tail -1)
    else
        latest=$(api releases/latest | jq -r .tag_name | sed 's/^v//')
    fi
    current=$(awk '/^Version:/ {print $2; exit}' "$spec")
    [ "$latest" != "$current" ] || continue
    [ "$(printf '%s\n%s\n' "$current" "$latest" | sort -V | tail -1)" = "$latest" ] || continue

    sed -i -e "s/^\(Version:\s*\).*/\1$latest/" -e 's/^\(Release:\s*\)[0-9]*/\11/' \
        -e "/^%changelog/a * $(date '+%a %b %d %Y') github-actions - $latest-1\n- update to $latest\n" "$spec"

    # pin checksums of the new sources
    tmp=$(mktemp -d)
    awk '/^Source[0-9]*:/ && $2 ~ /^https?:/ {print $2}' "$spec" \
        | sed -e "s/%{version}/$latest/g" -e "s/%{name}/$pkg/g" | while read -r url; do
        curl -fsSL -o "$tmp/$(basename "$url")" "$url"
    done
    (cd "$tmp" && sha256sum *) > "$dir/sha256sums"
    rm -rf "$tmp"
    echo "$pkg: $current -> $latest"
done
