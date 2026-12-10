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
if [ -f "$dir/sha256sums" ]; then
    (cd "$top/SOURCES" && sha256sum -c "$dir/sha256sums")
fi
# local sources (e.g. lockfiles) live next to the spec
find "$dir" -maxdepth 1 -type f ! -name "$pkg.spec" ! -name sha256sums ! -name upstream ! -name test ! -name no-fedora ! -name no-el10 \
    -exec cp -n {} "$top/SOURCES/" \;

rpmbuild --define "_topdir $top" --define "_binary_payload w9T0.xzdio" -bb "$dir/$pkg.spec"
cp "$top"/RPMS/*/*.rpm "$root/out/rpms/"
