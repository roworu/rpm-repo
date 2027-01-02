%global debug_package %{nil}
%global _build_id_links none
%global __brp_python_bytecompile %{nil}
# latest commit on main, kept current by scripts/check-updates.sh
%global commit 4ec11bdae3f03915107a4903ec0b3ad8e9725e1f
%global shortcommit %(echo %{commit} | cut -c1-7)
%global commit_date 20261231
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
# we ship the kio servicemenu ourselves, replace terra's split package
Obsoletes:      ghostty-kio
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
* Sat Jan 02 2027 github-actions - 1.4.1~dev^20261231git4ec11bd-1
- update to 1.4.1~dev^20261231git4ec11bd
  - gtk: release the right button when the context menu opens
  - Update VOUCHED list (#15728)
  - Update VOUCHED list (#15731)
  - Update VOUCHED list (#15734)
  - gtk: release the right button when the context menu opens (#15663)
  - gtk: set an offset on the KDE slide object
  - macos: add unit tests for QuickTerminalSize (#15699)
  - gtk: set an offset on the KDE slide object (#15735)
  - build(deps): bump softprops/action-gh-release from 3.1.0 to 3.1.1
  - build(deps): bump softprops/action-gh-release from 3.1.0 to 3.1.1 (#15741)
  - Update VOUCHED list (#15749)
  - build(deps): bump peter-evans/create-pull-request from 8.1.4 to 8.1.5
  - build(deps): bump peter-evans/create-pull-request from 8.1.4 to 8.1.5 (#15751)
  - config: add filter option to file formatter
  - cli: add option filter to `+show-config` action
  - extra: fix completion of optional options in fish and zsh
  - feat(cli): add option filter to `+show-config` action (#14206)
* Sun Dec 27 2026 github-actions - 1.4.1~dev^20261227git277bf81-1
- update to 1.4.1~dev^20261227git277bf81
  - build(deps): bump actions/create-github-app-token from 3.4.0 to 3.5.0
  - build(deps): bump actions/create-github-app-token from 3.4.0 to 3.5.0 (#15670)
  - Update VOUCHED list (#15680)
  - Update VOUCHED list (#15685)
  - build(deps): bump softprops/action-gh-release from 3.0.6 to 3.1.0
  - build(deps): bump softprops/action-gh-release from 3.0.6 to 3.1.0 (#15689)
  - Update VOUCHED list (#15696)
  - Update VOUCHED list (#15706)
  - Update VOUCHED list (#15715)
  - deps: Update iTerm2 color schemes
  - Update iTerm2 colorschemes (#15717)
* Mon Dec 21 2026 github-actions - 1.4.1~dev^20261221git546aed3-1
- update to 1.4.1~dev^20261221git546aed3
  - Update VOUCHED list (#15668)
* Mon Dec 21 2026 github-actions - 1.4.1~dev^20261221git5123a91-1
- update to 1.4.1~dev^20261221git5123a91
  - build(deps): bump cachix/install-nix-action from 32.1.0 to 32.1.1 (#15632)
  - build(deps): bump peter-evans/create-pull-request from 8.1.3 to 8.1.4 (#15631)
  - po/zh_TW: translate new strings (#15398)
  - Update VOUCHED list (#15636)
  - Update VOUCHED list (#15640)
  - Update VOUCHED list (#15649)
  - deps: Update iTerm2 color schemes
  - lib/tinyio: use llseek on 32-bit Linux without libc
  - renderer: cancel queued unloads for visible Kitty images
  - renderer: remove unused image conversion code
  - terminal: copy the primary cursor before erasing on mode 1049 entry
  - terminal: erase protected cells when switching alt screens
  - terminal/kitty: check the storage limit before decoding images
  - terminal: don't grow a capacity to a max that adds no room
  - fix: implement requested changes
  - gtk: close dmabuf frame fds on OOM in rebuildDmabufTexture
  - terminal: route DECCOLM through window resize requests
  - terminal: match xterm for DECCOLM erase and RIS, document resize timing
  - terminal/kitty: free anonymous images that leave history
  - terminal/kitty: free anonymous images orphaned by a pruned parent
  - terminal/kitty: free anonymous images with their last placement
  - terminal/kitty: free unplaced images on ED3
  - terminal/kitty: clip scaled images by their displayed size
  - terminal: scroll images off the top without scrollback
  - gtk: close dmabuf frame fds if plane allocation fails (#15653)
  - gtk: release dmabuf frame fds with a single errdefer
  - gtk: forbid errors after a memory texture's bytes own its pixels
  - gtk: free GError when dmabuf texture build fails
  - gtk: free GError on dmabuf texture build failure (#15656)
  -  gtk: tighten frame ownership in texture rebuilds (#15654)

* Wed Dec 16 2026 roworu - 1.4.1~dev^20261210git90c6085-2
- obsolete ghostty-kio, its file is already in this package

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
