%global debug_package %{nil}
%global _build_id_links none
# the binary embeds its runtime, stripping corrupts it
%global __strip /bin/true
%global __provides_exclude_from ^/opt/pi/
%global __requires_exclude_from ^/opt/pi/

Name:           pi
Version:        1.9.0
Release:        1%{?dist}
Summary:        Terminal coding agent with read, bash, edit and write tools
License:        MIT
URL:            https://github.com/earendil-works/pi
Source0:        https://github.com/earendil-works/pi/releases/download/v%{version}/pi-linux-x64.tar.gz
ExclusiveArch:  x86_64
# both ship /usr/bin/pi
Conflicts:      pi-coding-agent

%description
pi is a coding agent for the terminal. This package repackages the upstream
release binary with the files it loads at runtime. Fedora ships an older
version as pi-coding-agent.

%prep
%setup -q -n pi

%build

%install
install -d %{buildroot}/opt/pi
cp -a . %{buildroot}/opt/pi/
install -d %{buildroot}%{_bindir}
ln -s /opt/pi/pi %{buildroot}%{_bindir}/pi

%files
/opt/pi
%{_bindir}/pi

%changelog
* Thu Dec 10 2026 roworu - 1.9.0-1
- initial package from upstream release binary
