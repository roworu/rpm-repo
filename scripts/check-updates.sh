#!/usr/bin/env bash
# bumps spec and sha256sums of packages whose upstream release is newer
set -euo pipefail

root=$(cd "$(dirname "$0")/.." && pwd)
cd "$root"

for conf in packages/*/upstream; do
    dir=$(dirname "$conf")
    pkg=$(basename "$dir")
    spec=$dir/$pkg.spec
    unset repo checksums
    . "$conf"

    tag=$(curl -fsSL ${GH_TOKEN:+-H "Authorization: Bearer $GH_TOKEN"} \
        "https://api.github.com/repos/$repo/releases/latest" | jq -r .tag_name)
    latest=${tag#v}
    current=$(awk '/^Version:/ {print $2; exit}' "$spec")
    [ "$latest" != "$current" ] || continue
    [ "$(printf '%s\n%s\n' "$current" "$latest" | sort -V | tail -1)" = "$latest" ] || continue

    sums=$(curl -fsSL "https://github.com/$repo/releases/download/$tag/${checksums//\{version\}/$latest}")
    : > "$dir/sha256sums.new"
    while read -r _ name; do
        grep -F "  ${name//$current/$latest}" <<<"$sums" >> "$dir/sha256sums.new" \
            || { echo "$pkg: no checksum for ${name//$current/$latest}" >&2; exit 1; }
    done < "$dir/sha256sums"
    mv "$dir/sha256sums.new" "$dir/sha256sums"

    sed -i -e "s/^\(Version:\s*\).*/\1$latest/" -e 's/^\(Release:\s*\)[0-9]*/\11/' \
        -e "/^%changelog/a * $(date '+%a %b %d %Y') github-actions - $latest-1\n- update to $latest\n" "$spec"
    echo "$pkg: $current -> $latest"
done
