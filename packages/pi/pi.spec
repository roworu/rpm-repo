%global debug_package %{nil}
%global _build_id_links none
# the binary embeds its runtime, stripping corrupts it
%global __strip /bin/true
%global __provides_exclude_from ^/opt/pi/
%global __requires_exclude_from ^/opt/pi/

Name:           pi
Version:        1.9.1
Release:        1%{?dist}
Summary:        Terminal coding agent with read, bash, edit and write tools
License:        MIT
URL:            https://github.com/earendil-works/pi
Source0:        https://github.com/earendil-works/pi/releases/download/v%{version}/pi-linux-x64.tar.gz
ExclusiveArch:  x86_64
# both ship /usr/bin/pi
Conflicts:      pi-coding-agent

%description
pi is a coding agent for the terminal. This package repackages the upstream
release binary with the files it loads at runtime. Fedora ships an older
version as pi-coding-agent.

%prep
%setup -q -n pi

%build

%install
install -d %{buildroot}/opt/pi
cp -a . %{buildroot}/opt/pi/
install -d %{buildroot}%{_bindir}
ln -s /opt/pi/pi %{buildroot}%{_bindir}/pi

%files
/opt/pi
%{_bindir}/pi

%changelog
* Fri Dec 11 2026 github-actions - 1.9.1-1
- update to 1.9.1
  ### New Features

  - Shipped Radius memberships. Radius extends Pi, starting with Inference. Read more [here](https://earendil.com/posts/radius/).

  ### Changed

  - The system prompt now names the model it is sent to in a `model` section, which follows model switches. Without it, Qwen4 35B A3B skipped reasoning on about half of its agent turns.
  - Radius now defaults to `deepseek-v4.1-flash`; the `balanced` virtual model was retired.

  ### Fixed

  - Fixed the exported session header (`/export`, `/share`, `--export`) to count the same token and cost usage as `/session`: tool results, cache warming, compactions and branch summaries, not only assistant replies ([#12762](https://github.com/earendil-works/pi/issues/12762), [#12763](https://github.com/earendil-works/pi/pull/12763) by [@acmerfight](https://github.com/acmerfight))
  - Fixed slow resizes and redraws of long transcripts, where width measurement of framed lines (box drawing, block elements) and other non-ASCII text such as Latin, arrows and CJK fell back to `Intl.Segmenter` on every line ([#12869](https://github.com/earendil-works/pi/issues/12869), [#12883](https://github.com/earendil-works/pi/pull/12883) by [@muyiyr](https://github.com/muyiyr))
  - Fixed `pi update` on Bun global installs resetting a launcher edited to run pi on Bun (`#!/usr/bin/env bun`) back to Node; the update now keeps the Bun shebang
  - Fixed pi hanging on exit, `/reload`, or disabling an MCP server when a stdio server's launcher exited and left a process holding its output open; closing now gives up after about 2.5 seconds ([#12749](https://github.com/earendil-works/pi/issues/12749))
  - Fixed MCP servers started through a wrapper (`cmd /c x.bat`, `npx`) and what they started being left running on Windows when pi exits without closing them, for example after a crash or a repeated SIGTERM during shutdown ([#12749](https://github.com/earendil-works/pi/issues/12749))
* Thu Dec 10 2026 roworu - 1.9.0-1
- initial package from upstream release binary
