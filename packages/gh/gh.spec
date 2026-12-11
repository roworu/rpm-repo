%global debug_package %{nil}

Name:           gh
Version:        2.107.0
Release:        1%{?dist}
Summary:        GitHub command line tool
License:        MIT
URL:            https://cli.github.com
Source0:        https://github.com/cli/cli/releases/download/v%{version}/gh_%{version}_linux_amd64.tar.gz
ExclusiveArch:  x86_64

%description
gh is the official GitHub command line tool. It brings pull requests, issues,
releases and other GitHub concepts to the terminal. This package repackages the
upstream release binary.

%prep
%setup -q -n gh_%{version}_linux_amd64

%build

%install
install -Dpm 0755 bin/gh %{buildroot}%{_bindir}/gh
install -d %{buildroot}%{_mandir}/man1
install -pm 0644 share/man/man1/*.1 %{buildroot}%{_mandir}/man1/
install -d %{buildroot}%{bash_completions_dir} \
    %{buildroot}%{_datadir}/zsh/site-functions \
    %{buildroot}%{_datadir}/fish/vendor_completions.d
bin/gh completion -s bash > %{buildroot}%{bash_completions_dir}/gh
bin/gh completion -s zsh > %{buildroot}%{_datadir}/zsh/site-functions/_gh
bin/gh completion -s fish > %{buildroot}%{_datadir}/fish/vendor_completions.d/gh.fish

%files
%license LICENSE
%{_bindir}/gh
%{_mandir}/man1/gh*.1*
%{bash_completions_dir}/gh
%{_datadir}/zsh/site-functions/_gh
%{_datadir}/fish/vendor_completions.d/gh.fish

%changelog
* Fri Dec 11 2026 github-actions - 2.107.0-1
- update to 2.107.0
  ## Create SHA-256 repositories

  GitHub now supports SHA-256 Git repositories in [public preview](https://github.blog/changelog/2026-12-03-sha-256-git-repositories-are-now-in-public-preview/) on github.com and GHE.com. Use the new `--hash-algorithm` flag when creating a repository or extension:

  ```shell
  # Create a repository that uses SHA-256 object IDs
  gh repo create my-project --private --hash-algorithm sha256

  # Create an extension repository that uses SHA-256 object IDs
  gh extension create --hash-algorithm sha256 my-extension
  ```

  `gh repo create --source` now preserves the local repository's object format, and `gh pr create --fill` supports 64-character SHA-256 commit IDs.

  ## Attach files to pull request reviews

  `gh pr review` now accepts `--attach` for images and videos:

  ```shell
  # Request changes with an attached screenshot
  gh pr review 123 --request-changes --attach './login.png#The login error state'
  ```

  Repeat `--attach` to upload multiple files.

  ## What's Changed

  ### ✨ Features

  * Add SHA-256 repository support to `gh repo create`, `gh extension create`, and `gh pr create` by @babakks in [#15235](https://github.com/cli/cli/pull/15235)
  * Add `--attach` to `gh pr review` by @BagToad in [#15238](https://github.com/cli/cli/pull/15238)

  ### 🐛 Fixes

  * fix(pr diff): restore separators between filtered `--exclude` sections by @tidy-dev in [#15288](https://github.com/cli/cli/pull/15288)
  * fix(auth): check credential storage before refreshing a token and add opt-in local refresh logging by @babakks in [#15310](https://github.com/cli/cli/pull/15310)

  ### 📚 Docs & Chores

  * Install lint and `cli-exercise` prerequisites in Copilot setup steps by @tidy-dev in [#15232](https://github.com/cli/cli/pull/15232)
  * Split the `gh` agent skill into on-demand reference files by @BagToad in [#15276](https://github.com/cli/cli/pull/15276)
  * Add the `repo-hillclimb` skill for review-driven guidance updates by @BagToad in [#15296](https://github.com/cli/cli/pull/15296)

  ### :dependabot: Dependencies

  * chore(deps): update transitive npm dependencies in `cli-exercise` and `evals` by @BagToad in [#15239](https://github.com/cli/cli/pull/15239)
  * chore(deps): bump `cross-spawn` from 7.0.6 to 7.1.2 in `cli-exercise` by @niik in [#15279](https://github.com/cli/cli/pull/15279)
  * chore(deps): bump `actions/setup-node` from 7.1.0 to 7.2.0 by @dependabot in [#15281](https://github.com/cli/cli/pull/15281)
  * chore(deps): bump `golang.org/x/crypto` from 0.59.0 to 0.60.0 by @dependabot in [#15294](https://github.com/cli/cli/pull/15294)
  * chore(deps): bump Go from 1.27.4 to 1.27.5 by @github-actions[bot] in [#15306](https://github.com/cli/cli/pull/15306)
  * chore(deps): bump `golang.org/x/sys` from 0.50.0 to 0.51.0 by @dependabot in [#15302](https://github.com/cli/cli/pull/15302)

  **Full Changelog**: https://github.com/cli/cli/compare/v2.106.1...v2.107.0
* Sat Dec 05 2026 roworu - 2.106.1-1
- initial package from upstream release binary
