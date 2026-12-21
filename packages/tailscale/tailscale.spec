%global debug_package %{nil}

Name:           tailscale
Version:        1.106.6
Release:        1%{?dist}
Summary:        The easiest, most secure way to use WireGuard and 2FA
License:        BSD-3-Clause
URL:            https://tailscale.com
Source0:        https://pkgs.tailscale.com/stable/tailscale_%{version}_amd64.tgz
ExclusiveArch:  x86_64
BuildRequires:  systemd-rpm-macros
Requires:       (iptables or nftables)
Requires:       iproute

%description
Tailscale is a private WireGuard network service. This package repackages the
upstream static release binaries.

%prep
%setup -q -n tailscale_%{version}_amd64

%build

%install
install -Dpm 0755 tailscale %{buildroot}%{_bindir}/tailscale
# the upstream unit runs /usr/sbin/tailscaled
install -Dpm 0755 tailscaled %{buildroot}%{_sbindir}/tailscaled
install -Dpm 0644 systemd/tailscaled.defaults %{buildroot}%{_sysconfdir}/default/tailscaled
install -d %{buildroot}%{_unitdir}
install -pm 0644 systemd/*.service systemd/*.target %{buildroot}%{_unitdir}/
install -d %{buildroot}%{_sharedstatedir}/tailscale %{buildroot}%{_localstatedir}/cache/tailscale

%post
%systemd_post tailscaled.service

%preun
%systemd_preun tailscaled.service

%postun
%systemd_postun_with_restart tailscaled.service

%files
%{_bindir}/tailscale
%{_sbindir}/tailscaled
%config(noreplace) %{_sysconfdir}/default/tailscaled
%{_unitdir}/tailscaled.service
%{_unitdir}/tailscale-wait-online.service
%{_unitdir}/tailscale-online.target
%dir %attr(0700,root,root) %{_sharedstatedir}/tailscale
%dir %attr(0750,root,root) %{_localstatedir}/cache/tailscale

%changelog
* Tue Dec 22 2026 roworu - 1.106.6-1
- initial package from upstream release binary
