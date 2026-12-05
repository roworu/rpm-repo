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
<p>personal rpm repository for EL10 (RHEL, AlmaLinux, Rocky), x86_64.</p>
<pre>sudo curl -fsSLo /etc/yum.repos.d/personal.repo https://roworu.github.io/rpm-repo/personal.repo
sudo dnf install &lt;package&gt;</pre>
<p><a href="${2}personal.repo">personal.repo</a> · <a href="${2}RPM-GPG-KEY">RPM-GPG-KEY</a></p>
<table>
<tr><th>package<th>version<th>summary<th>
HTML
        for f in "$repo"/*.rpm; do
            rpm -qp --qf "<tr><td><a href=\"%{url}\">%{name}</a><td>%{version}-%{release}<td>%{summary}<td><a href=\"$3%{name}-%{version}-%{release}.%{arch}.rpm\">rpm</a>\n" "$f"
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

# pages rejects sites over 1 GB: warn at 80%, fail at 95% so the deploy never gets that far
used=$(du -sb site | cut -f1)
pct=$((used * 100 / 1073741824))
msg="pages size: $((used / 1048576)) MB of 1024 MB ($pct%)"
echo "$msg" | tee -a "${GITHUB_STEP_SUMMARY:-/dev/null}"
if [ "$pct" -ge 95 ]; then echo "::error::$msg"; exit 1; fi
if [ "$pct" -ge 80 ]; then echo "::warning::$msg"; fi
