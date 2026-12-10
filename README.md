# rpm-repo

Personal RPM repository for EL10 (RHEL, AlmaLinux, Rocky) and Fedora, x86_64.

EL10:

```bash
sudo curl -fsSLo /etc/yum.repos.d/personal.repo \
  https://roworu.github.io/rpm-repo/personal.repo
```

Fedora:

```bash
sudo curl -fsSLo /etc/yum.repos.d/personal-fedora.repo \
  https://roworu.github.io/rpm-repo/personal-fedora.repo
```

Both repos share the same rpms, but list different packages:

- EL10 does not get ghostty and ghostty-master. They are built on Fedora, because EL10 GTK is too old.
- Fedora does not get wl-clipboard and zsh-syntax-highlighting. Fedora already ships them.

Available packages, with the distros each one is for: https://roworu.github.io/rpm-repo/
