%global debug_package %{nil}

Name:           gh
Version:        2.106.1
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
* Sat Dec 05 2026 roworu - 2.106.1-1
- initial package from upstream release binary
