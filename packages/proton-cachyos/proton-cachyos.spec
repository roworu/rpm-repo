%global debug_package %{nil}
%global _build_id_links none
%global _missing_build_ids_terminate_build 0
%global __os_install_post %{nil}
%global _binary_payload w9T0.xzdio
# upstream tag is cachyos-11.0-20261015-slr, rpm versions cannot contain dashes
%define upver %(echo %{version} | sed -E 's/[.]([0-9][0-9][0-9][0-9][0-9][0-9][0-9][0-9])$/-\\1/')

Name:           proton-cachyos
Version:        11.0.20261015
Release:        1%{?dist}
Summary:        CachyOS build of Proton for Steam
License:        BSD-3-Clause AND LGPL-2.1-or-later AND Zlib AND MIT
URL:            https://github.com/CachyOS/proton-cachyos
Source0:        https://github.com/CachyOS/proton-cachyos/releases/download/cachyos-%{upver}-slr/proton-cachyos-%{upver}-slr-x86_64.tar.xz
# bundles wine and its libraries, steam provides the runtime
AutoReqProv:    no
ExclusiveArch:  x86_64

%description
Proton build from CachyOS with extra patches. Installed as a Steam
compatibility tool under /usr/share/steam/compatibilitytools.d.

%prep
%setup -q -n proton-cachyos-%{upver}-slr-x86_64

%build

%install
# bundled wine libraries carry their own runpaths
export QA_RPATHS=$(( 0x0001|0x0002|0x0010|0x0020 ))
tool=%{buildroot}%{_datadir}/steam/compatibilitytools.d/proton-cachyos
install -d "$tool"
cp -a . "$tool/"
# stable tool name so game selections survive updates
sed -i -e 's/^\(\s*\)"proton-cachyos-[^"]*"/\1"proton-cachyos"/' \
    -e 's/"display_name"\s*".*"/"display_name" "Proton CachyOS %{version}"/' \
    "$tool/compatibilitytool.vdf"

%post
if [ "$1" -eq 1 ]; then
cat <<'MSG'
for flatpak steam, run once as your user:
flatpak override --user --filesystem=host-os:ro --env=STEAM_EXTRA_COMPAT_TOOLS_PATHS=/run/host/usr/share/steam/compatibilitytools.d com.valvesoftware.Steam
MSG
fi

%files
%license LICENSE
%{_datadir}/steam/compatibilitytools.d/proton-cachyos

%changelog
* Sat Dec 05 2026 roworu - 11.0.20261015-1
- initial package from upstream release tarball
