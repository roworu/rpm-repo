Name:           zsh-syntax-highlighting
Version:        0.8.0
Release:        1%{?dist}
Summary:        Fish-like syntax highlighting for zsh
License:        BSD-3-Clause
URL:            https://github.com/zsh-users/zsh-syntax-highlighting
Source0:        %{url}/archive/refs/tags/%{version}.tar.gz#/%{name}-%{version}.tar.gz
BuildRequires:  make
Requires:       zsh
BuildArch:      noarch

%description
Fish-like syntax highlighting for zsh, installed to
/usr/share/zsh-syntax-highlighting.

%prep
%setup -q

%build

%install
make install DESTDIR=%{buildroot} PREFIX=%{_prefix}

%files
%{_datadir}/%{name}
%{_docdir}/%{name}

%changelog
* Sat Dec 05 2026 roworu - 0.8.0-1
- initial package from upstream release tag
