%global debug_package %{nil}
%global _build_id_links none
%global __brp_python_bytecompile %{nil}
# latest commit on main, kept current by scripts/check-updates.sh
%global commit 2f1c682bc2443198540ddf5eca5e863b65489fb5
%global shortcommit %(c=%{commit}; echo ${c:0:7})
%global commit_date 20261210
%global base_version 1.4.1
# from minimum_zig_version in build.zig.zon, kept current by scripts/check-updates.sh
%global zig_version 0.17.0

Name:           ghostty-master
# ~dev sorts below the release of the same base version
Version:        %{base_version}~dev^%{commit_date}git%{shortcommit}
Release:        1%{?dist}
Summary:        Ghostty terminal emulator, built from the latest commit
License:        MIT
URL:            https://ghostty.org
Source0:        https://github.com/ghostty-org/ghostty/archive/%{commit}/ghostty-%{commit}.tar.gz
# fedora's zig is older than ghostty needs
Source1:        https://ziglang.org/download/%{zig_version}/zig-x86_64-linux-%{zig_version}.tar.xz
BuildRequires:  gtk4-devel libadwaita-devel gtk4-layer-shell-devel libglvnd-devel libX11-devel
BuildRequires:  gettext ncurses blueprint-compiler
Conflicts:      ghostty
ExclusiveArch:  x86_64

%description
Ghostty terminal emulator, built from the latest commit on the
upstream main branch. Conflicts with the ghostty package.

%prep
%setup -q -a 1 -n ghostty-%{commit}

%build

%install
# zig fetches the dependencies pinned by hash in build.zig.zon
DESTDIR=%{buildroot} ZIG_GLOBAL_CACHE_DIR=$PWD/zig-global \
    ./zig-x86_64-linux-%{zig_version}/zig build --prefix %{_prefix} \
    -Doptimize=ReleaseFast -Dcpu=baseline -Dinstalled-exe-path=%{_bindir}/ghostty -Dversion-string=%{base_version}-dev+%{shortcommit}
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
* Thu Dec 10 2026 roworu - 1.4.1~dev^20261210git2f1c682-1
- initial package
