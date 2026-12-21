%global debug_package %{nil}
%global _build_id_links none
%global __brp_python_bytecompile %{nil}
# from minimum_zig_version in build.zig.zon, kept current by scripts/check-updates.sh
%global zig_version 0.17.0

Name:           ghostty
Version:        1.4.0
Release:        5%{?dist}
Summary:        Fast, feature-rich, GPU-accelerated terminal emulator
License:        MIT
URL:            https://ghostty.org
Source0:        https://release.files.ghostty.org/%{version}/ghostty-%{version}.tar.gz
# fedora's zig is older than ghostty needs
Source1:        https://ziglang.org/download/%{zig_version}/zig-x86_64-linux-%{zig_version}.tar.xz
BuildRequires:  gtk4-devel libadwaita-devel gtk4-layer-shell-devel libglvnd-devel libX11-devel
BuildRequires:  gettext ncurses
Conflicts:      ghostty-master
# we ship the kio servicemenu ourselves, replace terra's split package
Obsoletes:      ghostty-kio
ExclusiveArch:  x86_64

%description
Ghostty terminal emulator, built from the upstream release source.

%prep
%setup -q -a 1

%build

%install
# zig fetches the dependencies pinned by hash in build.zig.zon
DESTDIR=%{buildroot} ZIG_GLOBAL_CACHE_DIR=$PWD/zig-global \
    ./zig-x86_64-linux-%{zig_version}/zig build --prefix %{_prefix} \
    -Doptimize=ReleaseFast -Dcpu=baseline -Dinstalled-exe-path=%{_bindir}/ghostty -Dversion-string=%{version}
# libghostty-vt is for embedding, not needed by the app
rm -rf %{buildroot}%{_prefix}/lib %{buildroot}%{_includedir} %{buildroot}%{_datadir}/pkgconfig
# ncurses-term ships this entry
rm %{buildroot}%{_datadir}/terminfo/g/ghostty
%find_lang com.mitchellh.ghostty

%files -f com.mitchellh.ghostty.lang
%license LICENSE
%{_bindir}/ghostty
%{_datadir}/applications/com.mitchellh.ghostty.desktop
%{_datadir}/bash-completion/completions/ghostty.bash
%{_datadir}/bat/syntaxes/ghostty.sublime-syntax
%{_datadir}/dbus-1/services/com.mitchellh.ghostty.service
%{_datadir}/fish/vendor_completions.d/ghostty.fish
%{_datadir}/ghostty
%{_datadir}/icons/hicolor/*/apps/com.mitchellh.ghostty.png
%{_datadir}/kio/servicemenus/com.mitchellh.ghostty.desktop
%{_datadir}/metainfo/com.mitchellh.ghostty.metainfo.xml
%{_datadir}/nautilus-python/extensions/ghostty.py
%{_datadir}/nvim/site/*/ghostty.vim
%{_datadir}/systemd/user/app-com.mitchellh.ghostty.service
%{_datadir}/terminfo/x/xterm-ghostty
%{_datadir}/vim/vimfiles/*/ghostty.vim
%{_datadir}/zsh/site-functions/_ghostty

%changelog
* Wed Dec 16 2026 roworu - 1.4.0-5
- obsolete ghostty-kio, its file is already in this package

* Thu Dec 10 2026 roworu - 1.4.0-4
- build from the upstream release source on fedora, drop the appimage

* Mon Dec 07 2026 roworu - 1.4.0-3
- require wl-clipboard, clipboard paste is broken on wayland without it

* Sat Dec 05 2026 roworu - 1.4.0-2
- drop DBusActivatable and single-instance from the desktop file so the menu entry launches

* Sat Dec 05 2026 roworu - 1.4.0-1
- initial package from community appimage
