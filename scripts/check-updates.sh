#!/usr/bin/env bash
# bumps spec and sha256sums of packages whose upstream release is newer
set -euo pipefail

root=$(cd "$(dirname "$0")/.." && pwd)
cd "$root"

# markdown summary of this run, used as the update PR body
summary=$root/out/updates.md
# upstream changelogs, appended below the table at the end
changelogs=$root/out/changelogs.md
mkdir -p "$root/out"
: > "$changelogs"
{
    echo "| package | from | to |"
    echo "| --- | --- | --- |"
} > "$summary"

# shellcheck disable=SC2154 # repo comes from the sourced upstream file
api() { curl -fsSL ${GH_TOKEN:+-H "Authorization: Bearer $GH_TOKEN"} "https://api.github.com/repos/$repo/$1"; }

fetch_sources() { # <spec> <dir>, downloads missing sources, prints their sha256sums
    local url names=()
    for url in $(rpmspec -P "$1" | awk '/^Source[0-9]*:/ && $2 ~ /^https?:/ {print $2}'); do
        names+=("$(basename "$url")")
        [ -f "$2/${names[-1]}" ] || curl -fsSL -o "$2/${names[-1]}" "$url"
    done
    [ ${#names[@]} -eq 0 ] || (cd "$2" && sha256sum -- "${names[@]}")
}

append_fenced_notes() {
    local text=$1 fence
    fence=$(printf '%s\n' "$text" | awk '
        {
            run = 0
            for (i = 1; i <= length($0); i++) {
                if (substr($0, i, 1) == "`") run++
                else {
                    if (run > max) max = run
                    run = 0
                }
            }
            if (run > max) max = run
        }
        END {
            count = max > 2 ? max + 1 : 3
            for (i = 0; i < count; i++) printf "`"
        }')
    printf '%s\n%s\n%s\n' "$fence" "$text" "$fence" >> "$changelogs"
}

update() { # <packages/name/upstream>
    local conf=$1 dir pkg spec latest current tmp notes entry rel t sha old zig
    dir=$(dirname "$conf")
    pkg=$(basename "$dir")
    spec=$dir/$pkg.spec
    unset repo tags version_sed pypi branch version_url version_jq apt
    # shellcheck disable=SC1090
    . "$conf"

    notes=""
    if [ -n "${branch:-}" ]; then
        # snapshot of the latest commit, version <next release>~dev^<date>git<commit>
        rel=$(api "commits/$branch")
        sha=$(echo "$rel" | jq -r .sha)
        old=$(awk '/^%global commit / {print $3; exit}' "$spec")
        [ "$sha" != "$old" ] || return 0
        current=$(rpmspec -q --srpm --qf '%{version}' "$spec")
        sed -i -e "s/^\(%global commit \).*/\1$sha/" \
            -e "s/^\(%global commit_date \).*/\1$(echo "$rel" | jq -r .commit.committer.date | cut -c1-10 | tr -d -)/" \
            -e "s/^\(%global base_version \).*/\1$(api "contents/build.zig.zon?ref=$sha" | jq -r .content | base64 -d |
                sed -n 's/^ *\.version = "\([0-9.]*\).*/\1/p')/" "$spec"
        latest=$(rpmspec -q --srpm --qf '%{version}' "$spec")
        notes=$(api "compare/$old...$sha" | jq -r '.commits[].commit.message | split("\n")[0]' | tail -30 | sed 's/^/- /')
    elif [ -n "${apt:-}" ]; then
        # apt index of a deb repo, newest Version of all listed
        latest=$(curl -fsSL "$apt" | awk '/^Version:/ {print $2}' | sort -V | tail -1)
    elif [ -n "${pypi:-}" ]; then
        latest=$(curl -fsSL "https://pypi.org/pypi/$pypi/json" | jq -r .info.version)
    elif [ -n "${version_url:-}" ]; then
        latest=$(curl -fsSL "$version_url" | jq -r "$version_jq")
        notes=$(api "releases/tags/v$latest" | jq -r '.body // ""' || true)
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
    if [ -z "${branch:-}" ]; then
        current=$(awk '/^Version:/ {print $2; exit}' "$spec")
        [ "$latest" != "$current" ] || return 0
        [ "$(printf '%s\n%s\n' "$current" "$latest" | sort -V | tail -1)" = "$latest" ] || return 0
        sed -i "s/^\(Version:\s*\).*/\1$latest/" "$spec"
    fi

    entry=$(mktemp)
    {
        echo "* $(date '+%a %b %d %Y') github-actions - $latest-1"
        echo "- update to $latest"
        # upstream release notes, indented into the entry
        if [ -n "$notes" ]; then printf '%s\n' "$notes" | sed '/^$/! s/^/  /'; fi
    } > "$entry"
    sed -i -e 's/^\(Release:\s*\)[0-9]*/\11/' -e "/^%changelog/r $entry" "$spec"
    rm -f "$entry"

    # python apps pin their whole dependency tree with hashes, for python 3.12
    if [ -n "${pypi:-}" ]; then
        echo "$pypi==$latest" | uv pip compile - --quiet --generate-hashes \
            --python-version 3.12 --python-platform x86_64-manylinux_2_39 -o "$dir/requirements.txt"
    fi

    # pin checksums of the new sources
    tmp=$(mktemp -d)
    fetch_sources "$spec" "$tmp" > "$dir/sha256sums"
    # zig builds need the zig release that build.zig.zon in Source0 asks for
    if grep -q '^%global zig_version ' "$spec"; then
        zig=$(tar -xzOf "$tmp/$(head -1 "$dir/sha256sums" | awk '{print $2}')" --wildcards --no-wildcards-match-slash '*/build.zig.zon' |
            sed -n 's/.*minimum_zig_version = "\([^"]*\)".*/\1/p')
        sed -i "s/^\(%global zig_version \).*/\1$zig/" "$spec"
        fetch_sources "$spec" "$tmp" > "$dir/sha256sums"
    fi
    rm -rf "$tmp"
    # no remote sources (e.g. hf): an empty sha256sums fails sha256sum -c
    [ -s "$dir/sha256sums" ] || rm -f "$dir/sha256sums"
    if [ -n "${branch:-}" ]; then
        link="https://github.com/$repo/compare/$old...$sha"
    elif [ -n "${apt:-}" ]; then
        link=$(rpmspec -q --srpm --qf '%{url}' "$spec")
    elif [ -n "${pypi:-}" ]; then
        link="https://pypi.org/project/$pypi/"
    else
        link="https://github.com/$repo/releases"
    fi
    echo "| [$pkg]($link) | $current | $latest |" >> "$summary"
    printf '\n<details><summary>%s %s -> %s</summary>\n\n' "$pkg" "$current" "$latest" >> "$changelogs"
    if [ -n "$notes" ]; then
        append_fenced_notes "$notes"
    else
        printf 'no release notes\n' >> "$changelogs"
    fi
    printf '\n</details>\n' >> "$changelogs"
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
if [ -s "$changelogs" ]; then printf '\n## Changelogs\n' >> "$summary" && cat "$changelogs" >> "$summary"; fi
exit "$failed"
