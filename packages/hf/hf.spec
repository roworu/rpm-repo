%global debug_package %{nil}
%global _build_id_links none
%global __strip /bin/true
%global __brp_python_bytecompile %{nil}
%global __brp_mangle_shebangs %{nil}
%global __provides_exclude_from ^/opt/hf/
%global __requires_exclude_from ^/opt/hf/

Name:           hf
Version:        2.6.0
Release:        1%{?dist}
Summary:        Hugging Face Hub command line tool
License:        Apache-2.0
URL:            https://huggingface.co/docs/huggingface_hub/guides/cli
# hash-pinned dependency lock, regenerate with pip-compile --generate-hashes
Source0:        requirements.txt
BuildRequires:  python3 python3-pip
Requires:       python3
ExclusiveArch:  x86_64

%description
The hf command line tool from huggingface_hub, installed with its pinned
dependencies in an isolated virtual environment under /opt/hf.

%prep

%build

%install
python3 -m venv %{buildroot}/opt/hf
%{buildroot}/opt/hf/bin/pip install --no-cache-dir --require-hashes -r %{SOURCE0}
find %{buildroot}/opt/hf -name __pycache__ -prune -exec rm -rf {} +
grep -rIl %{buildroot} %{buildroot}/opt/hf | xargs sed -i 's#%{buildroot}##g'
%{buildroot}/opt/hf/bin/python -m compileall -q -s %{buildroot} %{buildroot}/opt/hf/lib
install -d %{buildroot}%{_bindir}
ln -s /opt/hf/bin/hf %{buildroot}%{_bindir}/hf

%files
/opt/hf
%{_bindir}/hf

%changelog
* Sat Dec 05 2026 roworu - 2.6.0-1
- initial package
