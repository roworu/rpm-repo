%global debug_package %{nil}
%global _build_id_links none
%global __strip /bin/true

Name:           eza
Version:        0.23.5
Release:        1%{?dist}
Summary:        Modern replacement for ls
License:        EUPL-1.2
URL:            https://github.com/eza-community/eza
Source0:        https://github.com/eza-community/eza/releases/download/v%{version}/eza_x86_64-unknown-linux-gnu.tar.gz
ExclusiveArch:  x86_64

%description
eza is a modern, maintained replacement for ls. This package repackages the
upstream release binary.

%prep
%setup -q -c

%build

%install
install -Dpm 0755 eza %{buildroot}%{_bindir}/eza

%files
%{_bindir}/eza

%changelog
* Sat Dec 05 2026 roworu - 0.23.5-1
- initial package from upstream release binary
