#!/usr/bin/env bash
# bumps spec and sha256sums of packages whose upstream release is newer
set -euo pipefail

root=$(cd "$(dirname "$0")/.." && pwd)
cd "$root"

# markdown summary of this run, used as the update PR body
summary=$root/out/updates.md
mkdir -p "$root/out"
{
    echo "| package | from | to |"
    echo "| --- | --- | --- |"
} > "$summary"

# shellcheck disable=SC2154 # repo comes from the sourced upstream file
api() { curl -fsSL ${GH_TOKEN:+-H "Authorization: Bearer $GH_TOKEN"} "https://api.github.com/repos/$repo/$1"; }

update() { # <packages/name/upstream>
    local conf=$1 dir pkg spec latest current urls url tmp notes entry rel t
    dir=$(dirname "$conf")
    pkg=$(basename "$dir")
    spec=$dir/$pkg.spec
    unset repo tags version_sed pypi
    # shellcheck disable=SC1090
    . "$conf"

    notes=""
    if [ -n "${pypi:-}" ]; then
        latest=$(curl -fsSL "https://pypi.org/pypi/$pypi/json" | jq -r .info.version)
    elif [ -n "${tags:-}" ]; then
        latest=$(api "tags?per_page=100" | jq -r '.[].name' | grep -E "$tags" | sed "${version_sed:-s/^v//}" | sort -V | tail -1)
        # release notes of the release whose tag maps to the new version, if any
        for t in $(api "releases?per_page=100" | jq -r '.[].tag_name'); do
            [ "$(echo "$t" | sed "${version_sed:-s/^v//}")" = "$latest" ] || continue
            notes=$(api "releases/tags/$t" | jq -r '.body // ""' || true)
            break
        done
    else
        rel=$(api releases/latest)
        latest=$(echo "$rel" | jq -r .tag_name | sed "${version_sed:-s/^v//}")
        notes=$(echo "$rel" | jq -r '.body // ""')
    fi
    # "null" or "" would sort as newer than any real version
    [[ $latest =~ ^[0-9] ]] || { echo "$pkg: bad upstream version '$latest'" >&2; return 1; }
    current=$(awk '/^Version:/ {print $2; exit}' "$spec")
    [ "$latest" != "$current" ] || return 0
    [ "$(printf '%s\n%s\n' "$current" "$latest" | sort -V | tail -1)" = "$latest" ] || return 0

    entry=$(mktemp)
    {
        echo "* $(date '+%a %b %d %Y') github-actions - $latest-1"
        echo "- update to $latest"
        # upstream release notes, indented into the entry
        if [ -n "$notes" ]; then printf '%s\n' "$notes" | sed '/^$/! s/^/  /'; fi
    } > "$entry"
    sed -i -e "s/^\(Version:\s*\).*/\1$latest/" -e 's/^\(Release:\s*\)[0-9]*/\11/' \
        -e "/^%changelog/r $entry" "$spec"
    rm -f "$entry"

    # python apps pin their whole dependency tree with hashes, for python 3.12 (el10 python3, fedora python3.12)
    if [ -n "${pypi:-}" ]; then
        echo "$pypi==$latest" | uv pip compile - --quiet --generate-hashes \
            --python-version 3.12 --python-platform x86_64-manylinux_2_39 -o "$dir/requirements.txt"
    fi

    # pin checksums of the new sources
    urls=$(rpmspec -P "$spec" | awk '/^Source[0-9]*:/ && $2 ~ /^https?:/ {print $2}')
    if [ -n "$urls" ]; then
        tmp=$(mktemp -d)
        for url in $urls; do
            curl -fsSL -o "$tmp/$(basename "$url")" "$url"
        done
        (cd "$tmp" && sha256sum -- *) > "$dir/sha256sums"
        rm -rf "$tmp"
    fi
    if [ -n "${pypi:-}" ]; then
        link="https://pypi.org/project/$pypi/"
    else
        link="https://github.com/$repo/releases"
    fi
    echo "| [$pkg]($link) | $current | $latest |" >> "$summary"
    echo "$pkg: $current -> $latest"
}

# one failing package must not block the others, so each runs in its own subshell
failed=0
failed_pkgs=()
for conf in packages/*/upstream; do
    set +e
    (update "$conf")
    rc=$?
    set -e
    if [ "$rc" -ne 0 ]; then
        echo "$(basename "$(dirname "$conf")"): update failed, skipped" >&2
        git checkout -- "$(dirname "$conf")"
        failed_pkgs+=("$(basename "$(dirname "$conf")")")
        failed=1
    fi
done
if [ ${#failed_pkgs[@]} -gt 0 ]; then
    printf '\nCould not update:\n\n' >> "$summary"
    for p in "${failed_pkgs[@]}"; do
        echo "- $p" >> "$summary"
    done
fi
exit "$failed"
