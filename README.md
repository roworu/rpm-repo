# rpm-repo

Personal RPM repository for EL10 (RHEL, AlmaLinux, Rocky) and Fedora, x86_64.
Fedora uses `personal-fedora.repo`: it skips packages that Fedora, Terra or RPM Fusion already have.

```bash
sudo curl -fsSLo /etc/yum.repos.d/personal.repo \
  https://roworu.github.io/rpm-repo/personal.repo
```

Available packages: https://roworu.github.io/rpm-repo/el10/x86_64/
