%global debug_package %{nil}
%global _build_id_links none
%global __strip /bin/true
%global __brp_python_bytecompile %{nil}
%global __brp_mangle_shebangs %{nil}

Name:           ghostty
Version:        1.4.0
Release:        3%{?dist}
Summary:        Fast, feature-rich, GPU-accelerated terminal emulator
License:        MIT
URL:            https://ghostty.org
# community appimage of the official release, there is no upstream linux binary
Source0:        https://github.com/pkgforge-dev/ghostty-appimage/releases/download/v%{version}/Ghostty-%{version}-x86_64.AppImage
# self-contained bundle with its own glibc and gtk
AutoReqProv:    no
Requires:       wl-clipboard
ExclusiveArch:  x86_64

%description
Ghostty terminal emulator. This package repackages the community AppImage
build of the official release into /opt/ghostty.

%prep
%setup -q -c -T
cp %{SOURCE0} ghostty.AppImage
chmod +x ghostty.AppImage
./ghostty.AppImage --appimage-extract >/dev/null

%build

%install
# bundled libraries carry their own runpaths
export QA_RPATHS=$(( 0x0001|0x0002|0x0010|0x0020 ))
install -d %{buildroot}/opt/ghostty
cp -a squashfs-root/. %{buildroot}/opt/ghostty/
install -d %{buildroot}%{_bindir}
# AppRun.sh sets up the bundle's environment, ARGV0 selects the binary
cat > %{buildroot}%{_bindir}/ghostty <<'SH'
#!/bin/sh
APPDIR=/opt/ghostty ARGV0=ghostty exec /opt/ghostty/AppRun.sh "$@"
SH
chmod 0755 %{buildroot}%{_bindir}/ghostty
install -Dpm 0644 squashfs-root/share/applications/com.mitchellh.ghostty.desktop \
    %{buildroot}%{_datadir}/applications/com.mitchellh.ghostty.desktop
# dbus activation needs service files that the appimage keeps under /opt, run plain Exec instead
sed -i -e '/^DBusActivatable=/d' -e 's/ --gtk-single-instance=true//' \
    %{buildroot}%{_datadir}/applications/com.mitchellh.ghostty.desktop
install -d %{buildroot}%{_datadir}/icons
cp -a squashfs-root/share/icons/hicolor %{buildroot}%{_datadir}/icons/
install -Dpm 0644 squashfs-root/share/bash-completion/completions/ghostty.bash \
    %{buildroot}%{bash_completions_dir}/ghostty
install -Dpm 0644 squashfs-root/share/zsh/site-functions/_ghostty \
    %{buildroot}%{_datadir}/zsh/site-functions/_ghostty
install -Dpm 0644 squashfs-root/share/fish/vendor_completions.d/ghostty.fish \
    %{buildroot}%{_datadir}/fish/vendor_completions.d/ghostty.fish

%files
/opt/ghostty
%{_bindir}/ghostty
%{_datadir}/applications/com.mitchellh.ghostty.desktop
%{_datadir}/icons/hicolor
%{bash_completions_dir}/ghostty
%{_datadir}/zsh/site-functions/_ghostty
%{_datadir}/fish/vendor_completions.d/ghostty.fish

%changelog
* Mon Dec 07 2026 roworu - 1.4.0-3
- require wl-clipboard, clipboard paste is broken on wayland without it

* Sat Dec 05 2026 roworu - 1.4.0-2
- drop DBusActivatable and single-instance from the desktop file so the menu entry launches

* Sat Dec 05 2026 roworu - 1.4.0-1
- initial package from community appimage
