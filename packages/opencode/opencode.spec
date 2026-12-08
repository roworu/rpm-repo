%global debug_package %{nil}
%global _build_id_links none
# the binary embeds its runtime, stripping corrupts it
%global __strip /bin/true

Name:           opencode
Version:        2.4.6
Release:        1%{?dist}
Summary:        Open source AI coding agent for the terminal
License:        MIT
URL:            https://opencode.ai
Source0:        https://github.com/anomalyco/opencode/releases/download/v%{version}/opencode-linux-x64.tar.gz
ExclusiveArch:  x86_64

%description
opencode is an open source coding agent. This package repackages the upstream
release binary.

%prep
%setup -q -c

%build

%install
install -Dpm 0755 opencode %{buildroot}%{_bindir}/opencode

%files
%{_bindir}/opencode

%changelog
* Tue Dec 08 2026 github-actions - 2.4.6-1
- update to 2.4.6

* Sat Dec 05 2026 roworu - 2.4.5-1
- initial package from upstream release binary
