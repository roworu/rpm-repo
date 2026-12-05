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
