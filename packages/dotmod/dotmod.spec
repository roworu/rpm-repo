%global debug_package %{nil}
%global _build_id_links none
# the binary embeds its runtime, stripping corrupts it
%global __strip /bin/true

Name:           dotmod
Version:        0.1.10
Release:        1%{?dist}
Summary:        Dotfiles manager with modules, profiles and age secrets
License:        Unspecified
URL:            https://github.com/roworu/dotmod
Source0:        https://github.com/roworu/dotmod/releases/download/v%{version}/dotmod-linux-x86_64
# hooks run inside bwrap
Recommends:     bubblewrap
ExclusiveArch:  x86_64

%description
dotmod manages dotfiles as modules with per-host profiles, reversible hooks
and age-encrypted secrets. This package repackages the upstream release binary.

%prep

%build

%install
install -Dpm 0755 %{SOURCE0} %{buildroot}%{_bindir}/dotmod

%files
%{_bindir}/dotmod

%changelog
* Fri Dec 11 2026 github-actions - 0.1.10-1
- update to 0.1.10

  - a `[[part]]` folder whose name has no `_` is no longer linked as common files when its `when` doesn't match
  - live and traced hooks can use `shutil.rmtree` and `tempfile.TemporaryDirectory`: their removals are no longer taken for writes into the dotfiles repo, and removing a dir `install()` never touched is rejected before any file in it goes
  - the hook template from `dotmod new --hook` no longer trips dotmod's own lint warning
  - a stored `uninstall()` blocked for writing into the dotfiles repo is retried with the repo's `_hook.py`, so a fixed hook gets unstuck
* Thu Dec 10 2026 github-actions - 0.1.9-1
- update to 0.1.9

  - `doctor` says why the bwrap sandbox is unavailable (e.g. bwrap missing or older than 0.11.0)
  - the `apply` prompt defaults to yes: `[Y/n]`, Enter applies
  - `apply`, `remove` and `hook` take a lock, so a second run waits instead of breaking the state
  - `sys.exit(0)` in a live or traced hook counts as success, not as a failure
  - `apply` warns when two modules' hooks change the same file
  - a hook can't write into the dotfiles repo, e.g. through a linked `~/.gitconfig`: the write is blocked and the hook fails
* Tue Dec 08 2026 github-actions - 0.1.8-1
- update to 0.1.8

  - `always_run = true` in `module.toml` reruns the module's hook on every `apply`, even if nothing changed
* Mon Dec 07 2026 github-actions - 0.1.7-1
- update to 0.1.7

* Sat Dec 05 2026 roworu - 0.1.3-1
- initial package from upstream release binary
