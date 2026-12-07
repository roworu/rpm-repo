%global debug_package %{nil}

Name:           wl-clipboard
Version:        2.3.0
Release:        1%{?dist}
Summary:        Command-line copy/paste utilities for Wayland
License:        GPL-3.0-or-later
URL:            https://github.com/bugaevc/wl-clipboard
Source0:        %{url}/archive/refs/tags/v%{version}.tar.gz#/%{name}-%{version}.tar.gz
# no upstream binaries, built from source (meson is in crb)
BuildRequires:  gcc meson wayland-devel wayland-protocols-devel
ExclusiveArch:  x86_64

%description
wl-copy and wl-paste, command-line copy and paste utilities for Wayland.
Built from the upstream release so users do not need EPEL.

%prep
%autosetup

%build
%meson
%meson_build

%install
%meson_install

%files
%license COPYING
%doc README.md
%{_bindir}/wl-copy
%{_bindir}/wl-paste
%{_mandir}/man1/wl-*.1*
%{_datadir}/bash-completion/completions/wl-*
%{_datadir}/zsh/site-functions/_wl-*
%{_datadir}/fish/vendor_completions.d/wl-*.fish

%changelog
* Mon Dec 07 2026 roworu - 2.3.0-1
- initial package from upstream release tag
