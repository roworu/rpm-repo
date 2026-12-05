%global debug_package %{nil}
%global _build_id_links none
# the binary embeds its runtime, stripping corrupts it
%global __strip /bin/true

Name:           dotmod
Version:        0.1.3
Release:        1%{?dist}
Summary:        Dotfiles manager with modules, profiles and age secrets
License:        Unspecified
URL:            https://github.com/roworu/dotmod
Source0:        https://github.com/roworu/dotmod/releases/download/v%{version}/dotmod-linux-x86_64
# hooks run inside bwrap
Recommends:     bubblewrap
ExclusiveArch:  x86_64

%description
dotmod manages dotfiles as modules with per-host profiles, reversible hooks
and age-encrypted secrets. This package repackages the upstream release binary.

%prep

%build

%install
install -Dpm 0755 %{SOURCE0} %{buildroot}%{_bindir}/dotmod

%files
%{_bindir}/dotmod

%changelog
* Sat Dec 05 2026 roworu - 0.1.3-1
- initial package from upstream release binary
