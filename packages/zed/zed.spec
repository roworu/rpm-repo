%global debug_package %{nil}
%global _build_id_links none
%global __strip /bin/true
%global __provides_exclude_from ^/opt/zed/
%global __requires_exclude_from ^/opt/zed/lib/

Name:           zed
Version:        1.31.0
Release:        1%{?dist}
Summary:        High-performance, multiplayer code editor
License:        GPL-3.0-or-later AND AGPL-3.0-or-later AND Apache-2.0
URL:            https://zed.dev
Source0:        https://github.com/zed-industries/zed/releases/download/v%{version}/zed-linux-x86_64.tar.gz
ExclusiveArch:  x86_64

%description
Zed is a high-performance, multiplayer code editor. This package repackages the
upstream release tarball, including its bundled libraries.

%prep
%setup -q -n zed.app

%build

%install
install -d %{buildroot}/opt/zed
cp -a bin lib libexec licenses.md %{buildroot}/opt/zed/
install -d %{buildroot}%{_bindir}
ln -s /opt/zed/bin/zed %{buildroot}%{_bindir}/zed
install -Dpm 0644 share/applications/dev.zed.Zed.desktop \
    %{buildroot}%{_datadir}/applications/dev.zed.Zed.desktop
cp -a share/icons %{buildroot}%{_datadir}/

%files
/opt/zed
%{_bindir}/zed
%{_datadir}/applications/dev.zed.Zed.desktop
%{_datadir}/icons/hicolor/*/apps/zed.png

%changelog
* Sat Dec 05 2026 roworu - 1.31.0-1
- initial package from upstream release tarball
