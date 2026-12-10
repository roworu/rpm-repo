#!/usr/bin/env bash
# usage: GPG_PRIVATE_KEY=<armored key> publish-repo.sh
# signs out/rpms, builds a verified repo snapshot in site/
set -euo pipefail

root=$(cd "$(dirname "$0")/.." && pwd)
cd "$root"
: "${GPG_PRIVATE_KEY:?}"

repo=site/el10/x86_64
fedora=site/fedora/x86_64
rm -rf site
mkdir -p "$repo" "$fedora"
cp out/rpms/*.rpm "$repo/"
cp keys/RPM-GPG-KEY personal.repo personal-fedora.repo site/

scripts/sign-packages.sh "$repo"/*.rpm

# all rpms live in el10/x86_64, each distro's repodata lists only its packages
lists=$(mktemp -d)
pkglist() { # <marker file that leaves a package out>
    for f in "$repo"/*.rpm; do
        [ -f "packages/$(rpm -qp --qf '%{name}' "$f")/$1" ] || basename "$f"
    done
}
(cd "$repo" && ls -- *.rpm) > "$lists/all"
pkglist no-el10 > "$lists/el10"
pkglist no-fedora > "$lists/fedora"
createrepo_c --pkglist "$lists/el10" "$repo"
createrepo_c --pkglist "$lists/fedora" --location-prefix ../../el10/x86_64/ -o "$fedora" "$repo"

# pages has no directory listing, so generate index pages
index() { # <output> <path to site root> <path to rpms> <rpm list>
    {
        cat <<HTML
<!doctype html>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>rpm-repo</title>
<style>
:root { color-scheme: light dark; }
body { font: 16px/1.5 system-ui, sans-serif; max-width: 56rem; margin: 2rem auto; padding: 0 1rem; }
pre { padding: .75rem 1rem; border-radius: .5rem; background: rgba(127,127,127,.15); overflow-x: auto; }
table { width: 100%; border-collapse: collapse; }
th, td { padding: .5rem .75rem; text-align: left; border-bottom: 1px solid rgba(127,127,127,.3); }
th { font-size: .85rem; text-transform: uppercase; opacity: .7; }
a { color: #2f81f7; text-decoration: none; }
a:hover { text-decoration: underline; }
</style>
<h1>rpm-repo</h1>
<p>personal rpm repository for EL10 (RHEL, AlmaLinux, Rocky) and Fedora, x86_64.</p>
<pre>sudo curl -fsSLo /etc/yum.repos.d/personal.repo https://roworu.github.io/rpm-repo/personal.repo
sudo dnf install &lt;package&gt;</pre>
<p>on Fedora use personal-fedora.repo instead.</p>
<p><a href="${2}personal.repo">personal.repo</a> · <a href="${2}personal-fedora.repo">personal-fedora.repo</a> · <a href="${2}RPM-GPG-KEY">RPM-GPG-KEY</a></p>
<table>
<tr><th>package<th>version<th>for<th>summary<th>
HTML
        while read -r f; do
            n=$(rpm -qp --qf '%{name}' "$repo/$f")
            d=""
            [ -f "packages/$n/no-el10" ] || d=el10
            [ -f "packages/$n/no-fedora" ] || d="${d:+$d, }fedora"
            rpm -qp --qf "<tr><td><a href=\"%{url}\">%{name}</a><td>%{version}-%{release}<td>$d<td>%{summary}<td><a href=\"$3$f\">rpm</a>\n" "$repo/$f"
        done < "$4"
        echo '</table>'
    } > "$1"
}
index site/index.html "" el10/x86_64/ "$lists/all"
index "$repo/index.html" ../../ "" "$lists/el10"
index "$fedora/index.html" ../../ ../../el10/x86_64/ "$lists/fedora"
rm -rf "$lists"

export GNUPGHOME=$(mktemp -d)
trap 'rm -rf "$GNUPGHOME"' EXIT
gpg --batch --quiet --import <<<"$GPG_PRIVATE_KEY"
for r in "$repo" "$fedora"; do
    gpg --batch --armor --detach-sign "$r/repodata/repomd.xml"
done

# verify with only the published public key
rpmdb=$(mktemp -d)
rpm --dbpath "$rpmdb" --import keys/RPM-GPG-KEY
for f in "$repo"/*.rpm; do
    rpm --dbpath "$rpmdb" -K "$f" | tee /dev/stderr | grep -q 'signatures OK'
done
export GNUPGHOME=$(mktemp -d)
gpg --batch --quiet --import keys/RPM-GPG-KEY
for r in "$repo" "$fedora"; do
    gpg --batch --verify "$r/repodata/repomd.xml.asc" "$r/repodata/repomd.xml"
done

# pages rejects sites over 1 GB: warn at 80%, fail at 95% so the deploy never gets that far
used=$(du -sb site | cut -f1)
pct=$((used * 100 / 1073741824))
msg="pages size: $((used / 1048576)) MB of 1024 MB ($pct%)"
echo "$msg" | tee -a "${GITHUB_STEP_SUMMARY:-/dev/null}"
if [ "$pct" -ge 95 ]; then echo "::error::$msg"; exit 1; fi
if [ "$pct" -ge 80 ]; then echo "::warning::$msg"; fi
