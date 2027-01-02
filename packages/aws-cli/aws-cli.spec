%global debug_package %{nil}
%global _build_id_links none
%global __strip /bin/true
%global __provides_exclude_from ^/opt/aws-cli/
%global __requires_exclude_from ^/opt/aws-cli/

Name:           aws-cli
Version:        2.44.11
Release:        1%{?dist}
Summary:        Universal command line interface for Amazon Web Services
License:        Apache-2.0
URL:            https://aws.amazon.com/cli/
Source0:        https://awscli.amazonaws.com/awscli-exe-linux-x86_64-%{version}.zip
BuildRequires:  unzip
ExclusiveArch:  x86_64

%description
AWS CLI v2. This package repackages the upstream self-contained Linux
distribution into /opt/aws-cli.

%prep
%setup -q -n aws

%build

%install
# upstream bundles python with its own runpaths
export QA_RPATHS=$(( 0x0002 ))
install -d %{buildroot}/opt/aws-cli
cp -a dist/. %{buildroot}/opt/aws-cli/
install -d %{buildroot}%{_bindir}
ln -s /opt/aws-cli/aws %{buildroot}%{_bindir}/aws
ln -s /opt/aws-cli/aws_completer %{buildroot}%{_bindir}/aws_completer
install -d %{buildroot}%{bash_completions_dir}
echo "complete -C aws_completer aws" > %{buildroot}%{bash_completions_dir}/aws

%files
%license THIRD_PARTY_LICENSES
/opt/aws-cli
%{_bindir}/aws
%{_bindir}/aws_completer
%{bash_completions_dir}/aws

%changelog
* Sat Jan 02 2027 github-actions - 2.44.11-1
- update to 2.44.11
* Sun Dec 27 2026 github-actions - 2.44.8-1
- update to 2.44.8
* Mon Dec 21 2026 github-actions - 2.44.6-1
- update to 2.44.6
* Mon Dec 21 2026 github-actions - 2.44.5-1
- update to 2.44.5
* Thu Dec 10 2026 github-actions - 2.43.7-1
- update to 2.43.7
* Tue Dec 08 2026 github-actions - 2.43.5-1
- update to 2.43.5
* Tue Dec 08 2026 github-actions - 2.43.4-1
- update to 2.43.4

* Sat Dec 05 2026 roworu - 2.43.3-1
- initial package from upstream installer bundle
