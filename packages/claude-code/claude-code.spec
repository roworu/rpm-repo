%global debug_package %{nil}
%global _build_id_links none
# the binary embeds its runtime, stripping corrupts it
%global __strip /bin/true

Name:           claude-code
Version:        2.1.340
Release:        1%{?dist}
Summary:        Agentic coding tool for the terminal
License:        LicenseRef-Proprietary
URL:            https://github.com/anthropics/claude-code
Source0:        https://github.com/anthropics/claude-code/releases/download/v%{version}/claude-linux-x64.tar.gz
ExclusiveArch:  x86_64

%description
Claude Code is an agentic coding tool that lives in the terminal. This package
repackages the upstream release binary.

%prep
%setup -q -c

%build

%install
install -Dpm 0755 claude %{buildroot}%{_bindir}/claude

%files
%{_bindir}/claude

%changelog
* Tue Dec 08 2026 github-actions - 2.1.340-1
- update to 2.1.340

* Tue Dec 08 2026 github-actions - 2.1.339-1
- update to 2.1.339

* Sat Dec 05 2026 roworu - 2.1.337-1
- initial package from upstream release binary
