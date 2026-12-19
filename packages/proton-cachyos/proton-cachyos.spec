%global debug_package %{nil}
%global _build_id_links none
%global _missing_build_ids_terminate_build 0
%global __os_install_post %{nil}
%global _binary_payload w9T0.xzdio
# upstream tag is cachyos-11.0-20261015-slr, rpm versions cannot contain dashes
%define upver %(echo %{version} | sed -E 's/[.]([0-9][0-9][0-9][0-9][0-9][0-9][0-9][0-9])$/-\\1/')

Name:           proton-cachyos
Version:        11.0.20261204
Release:        1%{?dist}
Summary:        CachyOS build of Proton for Steam
License:        BSD-3-Clause AND LGPL-2.1-or-later AND Zlib AND MIT
URL:            https://github.com/CachyOS/proton-cachyos
Source0:        https://github.com/CachyOS/proton-cachyos/releases/download/cachyos-%{upver}-slr/proton-cachyos-%{upver}-slr-x86_64.tar.xz
# bundles wine and its libraries, steam provides the runtime
AutoReqProv:    no
ExclusiveArch:  x86_64

%description
Proton build from CachyOS with extra patches. Installed as a Steam
compatibility tool under /usr/share/steam/compatibilitytools.d.

%prep
%setup -q -n proton-cachyos-%{upver}-slr-x86_64

%build

%install
# bundled wine libraries carry their own runpaths
export QA_RPATHS=$(( 0x0001|0x0002|0x0010|0x0020 ))
tool=%{buildroot}%{_datadir}/steam/compatibilitytools.d/proton-cachyos
install -d "$tool"
cp -a . "$tool/"
# stable tool name so game selections survive updates
sed -i -e 's/^\(\s*\)"proton-cachyos-[^"]*"/\1"proton-cachyos"/' \
    -e 's/"display_name"\s*".*"/"display_name" "Proton CachyOS %{version}"/' \
    "$tool/compatibilitytool.vdf"

%post
if [ "$1" -eq 1 ]; then
cat <<'MSG'
for flatpak steam, run once as your user:
flatpak override --user --filesystem=host-os:ro --env=STEAM_EXTRA_COMPAT_TOOLS_PATHS=/run/host/usr/share/steam/compatibilitytools.d com.valvesoftware.Steam
MSG
fi

%files
%license LICENSE
%{_datadir}/steam/compatibilitytools.d/proton-cachyos

%changelog
* Sat Dec 19 2026 github-actions - 11.0.20261204-1
- update to 11.0.20261204
  * Proton (SLR and Native)
     - Bugfix release based on [`cachyos-11.0-20261203-slr`](https://github.com/CachyOS/proton-cachyos/releases/tag/cachyos-11.0-20261203-slr)
     - Fixed white screen on certain games, such **Fortnite** and **Caravan SandWitch**, when using `winewayland.drv`. Thanks to @BananaWorks07. Issue: https://github.com/CachyOS/proton-cachyos/issues/362
     - Worked around an issue which caused **Final Fantasy XII: The Zodiac Age** to not launch. This is a temporary workaround, pending further investigation, and works only on the regular `x86_64` and `x86_64_v3` builds. Issue: https://github.com/CachyOS/proton-cachyos/issues/183
     - Updated `dxvk` to fix an issue with the hud not rendering with `winewayland.drv` under certain conditions.
     - Updated `protonfixes` to remove a broken fix.
  * Proton (SLR only)
     - None
  * Proton (Native only)
     - None
  * Wine (Standalone)
     - None

  Brought to you by The Berries, [🍌](https://github.com/BananaWorks07) [🍈](https://github.com/NelloKudo) [🥭](https://github.com/M0n7y5) [🍊](https://github.com/CommandMC) [🍋](https://github.com/loathingKernel), and their seasonal friends.

  > [!IMPORTANT]
  > This release also contains Proton built with the LLVM toolchain. Thanks to upstream work, these builds
  > are quite usable nowadays, to the point that we felt they could be included for experimentation.
  > They are differentated from the regular builds by the `-llvm` suffix. Use them at your own discretion but **expect issues**.

  > [!IMPORTANT]
  > I know that we have a lot of different packages that might cause confusion. Our suggestion is to be conservative and use `x86_64`.
  > Feel free to experiment and see which fits better for your system of course.

  > [!NOTE]
  > * For Wayland specific flags and options, please refer to: https://github.com/Etaash-mathamsetty/Proton/blob/em-10/docs/EM-ADDITIONS.md
  > * For FSR4 related documentation, please refer to: https://github.com/Etaash-mathamsetty/Proton/blob/em-10/docs/FSR4.md
  > * For `dxvk-sarek` specific options to tune its behavior refer to: https://github.com/pythonlover02/DXVK-Sarek?tab=readme-ov-file#shader-compilation
  > * For `dxvk-low-latency` related options to tune its behavior refer to: https://github.com/netborg-afps/dxvk-low-latency?tab=readme-ov-file#dxvk-low-latency
  > * For `vkd3d-low-latency` related options to tune its behavior refer to: https://github.com/netborg-afps/vkd3d-low-latency?tab=readme-ov-file#vkd3d-low-latency

  **Base:** https://github.com/ValveSoftware/Proton/tree/experimental-11.0-20261203b
* Sat Dec 05 2026 roworu - 11.0.20261015-1
- initial package from upstream release tarball
