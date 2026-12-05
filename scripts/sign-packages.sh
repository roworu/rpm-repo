#!/usr/bin/env bash
# usage: GPG_PRIVATE_KEY=<armored key> sign-packages.sh <rpm>...
# the key must have no passphrase (dedicated rpm signing key)
set -euo pipefail

: "${GPG_PRIVATE_KEY:?}"

export GNUPGHOME=$(mktemp -d)
trap 'rm -rf "$GNUPGHOME"' EXIT

gpg --batch --quiet --import <<<"$GPG_PRIVATE_KEY"
keyid=$(gpg --batch --list-secret-keys --with-colons | awk -F: '/^fpr/ {print $10; exit}')

rpmsign --define "_gpg_name $keyid" --addsign "$@"
