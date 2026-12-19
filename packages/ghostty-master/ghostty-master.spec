%global debug_package %{nil}
%global _build_id_links none
%global __brp_python_bytecompile %{nil}
# latest commit on main, kept current by scripts/check-updates.sh
%global commit 5707cac2801a739718724905a9e3851db3083495
%global shortcommit %(echo %{commit} | cut -c1-7)
%global commit_date 20261218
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
* Sat Dec 19 2026 github-actions - 1.4.1~dev^20261218git5707cac-1
- update to 1.4.1~dev^20261218git5707cac
  - po/zh_TW: translate new strings
  - deps: Update iTerm2 color schemes
  - Update iTerm2 colorschemes (#15592)
  - Update VOUCHED list (#15595)
  - Update VOUCHED list (#15599)
  - datastruct: remove compat/thread and use std.Io.Condition.waitTimeout
  - datastruct: remove compat/thread and use std.Io.Condition.waitTimeout (#15600)
  - macOS: allow dragging window by single-tab title label
  - Update VOUCHED list (#15609)
  - macOS: allow dragging window by single-tab title label (#15610)
  - datastruct: recheck for room when a timed push times out
  - nix: leave `vendor` out of libghostty's source
  - nix: leave `vendor` out of libghostty's source (#15616)
  - termio: don't pass an inherited OSC7577_TOKEN to child processes
  - build(deps): bump softprops/action-gh-release from 3.0.5 to 3.0.6
  - Update VOUCHED list (#15625)
  - cli: report errors from compatibility handlers
  - cli: report errors from compatibility handlers (#15626)
  - build(deps): bump peter-evans/create-pull-request from 8.1.3 to 8.1.4
  - build(deps): bump cachix/install-nix-action from 32.1.0 to 32.1.1
  - build(deps): bump cachix/install-nix-action from 32.1.0 to 32.1.1 (#15632)
  - build(deps): bump peter-evans/create-pull-request from 8.1.3 to 8.1.4 (#15631)
  - po/zh_TW: translate new strings (#15398)
  - Update VOUCHED list (#15636)
  - Update VOUCHED list (#15640)
* Thu Dec 10 2026 github-actions - 1.4.1~dev^20261210git90c6085-1
- update to 1.4.1~dev^20261210git90c6085
  - terminal: clear every row of a wrapped line for redraw=last
  - terminal: test a prompt ending a soft wrap without redraw
  - terminal: only unwrap above a prompt on 133;A
  - Update VOUCHED list (#15577)
  - libghostty-vt: Fix CMake module for when static library is not present
  - libghostty-vt: Fix CMake module for when static library is not present (#15579)
  - input: fixes for win32 key records on non-US layouts
  - input: add optional key event field for Win32 event metadata
  - terminal: fix crash when cloneRow is used without managed mem space
  - libghostty-vt v1.1.0
  - fix typos in libghostty-vt 1.1 release notes
  - prep for libghostty dev branch
* Thu Dec 10 2026 roworu - 1.4.1~dev^20261210git2f1c682-1
- initial package
