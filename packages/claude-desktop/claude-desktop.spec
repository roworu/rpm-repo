%global debug_package %{nil}
%global _build_id_links none
%global __strip /bin/true

Name:           claude-desktop
Version:        20.12914.0
Release:        1%{?dist}
Summary:        Desktop application for Claude.ai
License:        LicenseRef-Proprietary AND MIT
URL:            https://claude.ai/download
Source0:        https://downloads.claude.ai/claude-desktop/apt/stable/pool/main/c/claude-desktop/claude-desktop_%{version}_amd64.deb
ExclusiveArch:  x86_64
# bundled electron app, deps are listed by hand below
AutoReqProv:    no
BuildRequires:  binutils
Requires:       gtk3
Requires:       libnotify
Requires:       nss
Requires:       xdg-utils
Requires:       at-spi2-core
Requires:       libdrm
Requires:       mesa-libgbm
Requires:       libxcb
Requires:       libsecret
Requires:       libXtst
Requires:       libuuid
Requires:       pipewire-libs
Requires:       xdg-desktop-portal
Requires:       alsa-lib
Recommends:     libappindicator-gtk3
Recommends:     bubblewrap
Recommends:     socat
Recommends:     openssh-clients
# cowork runs tasks in a qemu vm
Recommends:     qemu-system-x86-core
Recommends:     edk2-ovmf
Recommends:     virtiofsd

%description
Claude desktop app with Chat, Cowork and Claude Code. This package repackages
the upstream Debian package.

%prep
%setup -q -c -T
ar p %{SOURCE0} data.tar.xz | tar -xJ

%build

%install
cp -a usr %{buildroot}/
rm -rf %{buildroot}%{_datadir}/lintian %{buildroot}%{_datadir}/doc
# upstream postinst copies these in place, ship them as files instead
res=%{buildroot}/usr/lib/claude-desktop/resources
install -Dpm 0644 $res/gnome-search-provider/com.anthropic.Claude.search-provider.ini \
    %{buildroot}%{_datadir}/gnome-shell/search-providers/com.anthropic.Claude.search-provider.ini
install -Dpm 0644 $res/gnome-search-provider/com.anthropic.Claude.SearchProvider.service \
    %{buildroot}%{_datadir}/dbus-1/services/com.anthropic.Claude.SearchProvider.service
install -Dpm 0644 $res/linux-mime/com.anthropic.Claude.xml \
    %{buildroot}%{_datadir}/mime/packages/com.anthropic.Claude.xml

%files
%license usr/share/doc/claude-desktop/copyright
%{_bindir}/claude-desktop
/usr/lib/claude-desktop
%attr(4755, root, root) /usr/lib/claude-desktop/chrome-sandbox
%{_datadir}/applications/com.anthropic.Claude.desktop
%{_datadir}/icons/hicolor/*/apps/claude-desktop.png
%{_datadir}/pixmaps/claude-desktop.png
%{_datadir}/gnome-shell/search-providers/com.anthropic.Claude.search-provider.ini
%{_datadir}/dbus-1/services/com.anthropic.Claude.SearchProvider.service
%{_datadir}/mime/packages/com.anthropic.Claude.xml

%changelog
* Sat Jan 02 2027 github-actions - 20.12914.0-1
- update to 20.12914.0
* Sun Dec 27 2026 github-actions - 20.3155.1-1
- update to 20.3155.1
* Wed Dec 23 2026 roworu - 19.56994.1-1
- initial package
