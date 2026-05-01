Name:           plasma-discover-flatpak-only
Version:        6.6.80
Release:        1%{?dist}
Summary:        Flatpak-only KDE Discover build

License:        GPL-2.0-or-later AND LGPL-2.0-or-later AND BSD-3-Clause AND CC0-1.0
URL:            https://github.com/jheinem1/ForkedDiscover
Source0:        %{name}-%{version}.tar.gz

BuildRequires:  gcc-c++
BuildRequires:  cmake
BuildRequires:  extra-cmake-modules
BuildRequires:  gettext
BuildRequires:  kf6-rpm-macros
BuildRequires:  desktop-file-utils
BuildRequires:  libappstream-glib
BuildRequires:  cmake(AppStreamQt)
BuildRequires:  cmake(KF6Archive)
BuildRequires:  cmake(KF6Config)
BuildRequires:  cmake(KF6CoreAddons)
BuildRequires:  cmake(KF6Crash)
BuildRequires:  cmake(KF6DBusAddons)
BuildRequires:  cmake(KF6I18n)
BuildRequires:  cmake(KF6IconThemes)
BuildRequires:  cmake(KF6IdleTime)
BuildRequires:  cmake(KF6KCMUtils)
BuildRequires:  cmake(KF6KIO)
BuildRequires:  cmake(KF6Kirigami)
BuildRequires:  cmake(KF6KirigamiAddons)
BuildRequires:  cmake(KF6Notifications)
BuildRequires:  cmake(KF6Purpose)
BuildRequires:  cmake(KF6StatusNotifierItem)
BuildRequires:  cmake(KF6XmlGui)
BuildRequires:  cmake(QCoro6Core)
BuildRequires:  cmake(QCoro6DBus)
BuildRequires:  cmake(QCoro6Network)
BuildRequires:  cmake(Qt6Concurrent)
BuildRequires:  cmake(Qt6DBus)
BuildRequires:  cmake(Qt6Network)
BuildRequires:  cmake(Qt6Quick)
BuildRequires:  cmake(Qt6QuickControls2)
BuildRequires:  cmake(Qt6Test)
BuildRequires:  cmake(Qt6Widgets)
BuildRequires:  pkgconfig(flatpak)
BuildRequires:  pkgconfig(libmarkdown)

Requires:       flatpak

%description
A Fedora RPM build of KDE Discover configured with DISCOVER_FLATPAK_ONLY=ON.
This package is intended for systems that want Discover to manage Flatpak
applications without PackageKit, Snap, fwupd, or rpm-ostree backends.

%prep
%autosetup -n %{name}-%{version}

%build
%cmake_kf6 \
    -DDISCOVER_FLATPAK_ONLY=ON \
    -DBUILD_TESTING=OFF
%cmake_build

%install
%cmake_install
find %{buildroot} -type f -o -type l | sed "s#%{buildroot}##" > %{_builddir}/%{name}.files

%check
desktop-file-validate %{buildroot}%{_datadir}/applications/org.kde.discover.desktop
appstream-util validate-relax --nonet %{buildroot}%{_datadir}/metainfo/org.kde.discover.appdata.xml

%files -f %{_builddir}/%{name}.files
%license LICENSES/*
%doc README.md

%changelog
* Fri May 01 2026 James Heineman <jheinem1@users.noreply.github.com> - 6.6.80-1
- Initial Flatpak-only Discover RPM package.
