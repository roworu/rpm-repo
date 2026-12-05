#!/usr/bin/env bash
# usage: GPG_PRIVATE_KEY=<armored key> publish-repo.sh
# signs out/rpms, builds a verified repo snapshot in site/
set -euo pipefail

root=$(cd "$(dirname "$0")/.." && pwd)
cd "$root"
: "${GPG_PRIVATE_KEY:?}"

repo=site/el10/x86_64
rm -rf site
mkdir -p "$repo"
cp out/rpms/*.rpm "$repo/"
cp keys/RPM-GPG-KEY personal.repo site/

scripts/sign-packages.sh "$repo"/*.rpm
createrepo_c "$repo"

# pages has no directory listing, so generate index pages
index() { # <output> <path to site root> <path to rpms>
    {
        echo '<!doctype html><meta charset="utf-8"><title>rpm-repo</title><h1>rpm-repo</h1>'
        echo "<p><a href=\"${2}personal.repo\">personal.repo</a> · <a href=\"${2}RPM-GPG-KEY\">RPM-GPG-KEY</a></p>"
        echo '<table><tr><th>package<th>version<th>summary'
        for f in "$repo"/*.rpm; do
            rpm -qp --qf "<tr><td><a href=\"$3%{name}-%{version}-%{release}.%{arch}.rpm\">%{name}</a><td>%{version}-%{release}<td>%{summary}\n" "$f"
        done
        echo '</table>'
    } > "$1"
}
index site/index.html "" el10/x86_64/
index "$repo/index.html" ../../ ""

export GNUPGHOME=$(mktemp -d)
trap 'rm -rf "$GNUPGHOME"' EXIT
gpg --batch --quiet --import <<<"$GPG_PRIVATE_KEY"
gpg --batch --armor --detach-sign "$repo/repodata/repomd.xml"

# verify with only the published public key
rpmdb=$(mktemp -d)
rpm --dbpath "$rpmdb" --import keys/RPM-GPG-KEY
for f in "$repo"/*.rpm; do
    rpm --dbpath "$rpmdb" -K "$f" | tee /dev/stderr | grep -q 'signatures OK'
done
export GNUPGHOME=$(mktemp -d)
gpg --batch --quiet --import keys/RPM-GPG-KEY
gpg --batch --verify "$repo/repodata/repomd.xml.asc" "$repo/repodata/repomd.xml"
