%global debug_package %{nil}
%global _build_id_links none
%global __strip /bin/true

Name:           session-manager-plugin
Version:        1.2.936.0
Release:        1%{?dist}
Summary:        AWS Session Manager plugin for the AWS CLI
License:        Apache-2.0
URL:            https://github.com/aws/session-manager-plugin
Source0:        https://s3.amazonaws.com/session-manager-downloads/plugin/%{version}/linux_64bit/session-manager-plugin.rpm
BuildRequires:  cpio
ExclusiveArch:  x86_64

%description
Plugin that lets the AWS CLI start and end Session Manager sessions. This
package repackages the upstream RPM, installing the binary into /usr/bin
instead of /usr/local.

%prep
%setup -q -c -T
rpm2cpio %{SOURCE0} | cpio -idm --quiet

%build

%install
install -Dpm 0755 usr/local/sessionmanagerplugin/bin/session-manager-plugin \
    %{buildroot}%{_bindir}/session-manager-plugin

%files
%license usr/local/sessionmanagerplugin/LICENSE usr/local/sessionmanagerplugin/NOTICE
%{_bindir}/session-manager-plugin

%changelog
* Mon Dec 21 2026 github-actions - 1.2.936.0-1
- update to 1.2.936.0
  - Validate the session type and local listener from the managed node against the session request
  - Keep newline bytes unchanged in port sessions
  - Fix port forwarding sessions hanging before streams are ready
  - Handle malformed client messages and websocket reconnects safely
  - Report data channel connection failures instead of hanging
  - Update Go version to 1.26 in Dockerfile
* Sat Dec 05 2026 roworu - 1.2.896.0-1
- initial package from upstream rpm
