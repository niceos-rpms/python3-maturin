Name:           python3-maturin
Version:        1.8.3
Release:        1%{?dist}
Summary:        Build and publish Rust packages for Python using Maturin
Summary(ru):    Сборка и публикация пакетов Rust для Python с помощью Maturin
License:        MIT OR Apache-2.0
URL:            https://pypi.org/project/maturin/
Source0:        https://files.pythonhosted.org/packages/30/0b/3fd746cf5cfa3c8d7e20ea08c0dbc2c2c765ae051d0fc43d808a38bc9548/maturin-1.8.3.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:  cargo
BuildRequires:  patchelf
BuildRequires:  python3-devel
BuildRequires:  python3-pip
BuildRequires:  python3-setuptools
BuildRequires:  python3-wheel
BuildRequires:  rust
# BuildRequires:  python3-tomli
# BuildRequires:  zig

Requires:       patchelf
Requires:       python3
# Requires:       zig

%description
maturin is a build tool that compiles and publishes Python packages with Rust extension modules. It supports building
wheels for PyPI and conda, integrates with multiple build backends, and streamlines development and distribution of
native Rust-based Python extensions.

%description -l ru
maturin — инструмент для сборки и публикации Python-пакетов с расширениями на Rust. Он поддерживает создание wheel для
PyPI и conda, интеграцию с разными системами сборки и упрощает разработку и распространение нативных расширений.

%prep
%autosetup -n maturin-%{version}

%build
%py3_build

%install
%py3_install

%files
%{_bindir}/maturin
%{python3_sitearch}

%changelog
* Sat Jan 10 2026 NiceOS Team <niceos@ncsgp.ru> - 1.8.3-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
