%global debug_package %{nil}
%global _build_id_links none
%global __strip /bin/true

Name:           vm-curator
Version:        1.5.2
Release:        1%{?dist}
Summary:        TUI to build and manage QEMU/KVM virtual machines
License:        MIT
URL:            https://github.com/mroboff/vm-curator
Source0:        https://github.com/mroboff/vm-curator/releases/download/v%{version}/vm-curator-v%{version}-linux-x86_64.tar.gz
Requires:       qemu-kvm
Requires:       qemu-img
# tpm 2.0 emulation, needed for windows 11 guests
Requires:       swtpm
Recommends:     edk2-ovmf
ExclusiveArch:  x86_64

%description
vm-curator is a terminal UI to build and manage desktop QEMU/KVM virtual
machines. This package repackages the upstream release binary.

%prep
%setup -q -c

%build

%install
install -Dpm 0755 vm-curator %{buildroot}%{_bindir}/vm-curator

%files
%license LICENSE
%doc README.md
%{_bindir}/vm-curator

%changelog
* Sat Jan 02 2027 github-actions - 1.5.2-1
- update to 1.5.2
  **Full Changelog**: https://github.com/mroboff/vm-curator/compare/v1.5.1...v1.5.2
* Sat Dec 05 2026 roworu - 1.5.0-1
- initial package from upstream release binary
