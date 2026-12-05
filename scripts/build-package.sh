#!/usr/bin/env bash
# usage: build-package.sh <name>  (builds packages/<name> into out/rpms)
set -euo pipefail

root=$(cd "$(dirname "$0")/.." && pwd)
pkg=${1:?package name required}
dir=$root/packages/$pkg
top=$root/build/rpmbuild

rm -rf "$top"
mkdir -p "$top/SOURCES" "$root/out/rpms"

spectool -g -C "$top/SOURCES" "$dir/$pkg.spec"
(cd "$top/SOURCES" && sha256sum -c "$dir/sha256sums")

rpmbuild --define "_topdir $top" -bb "$dir/$pkg.spec"
cp "$top"/RPMS/*/*.rpm "$root/out/rpms/"
