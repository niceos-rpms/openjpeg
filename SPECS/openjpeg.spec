%bcond_with mingw
%bcond_without tests
%bcond_without docs

# RU: Conformance-тесты требуют большой набор данных, по умолчанию выключены.
# EN: Conformance tests require a large dataset and are disabled by default.
# %bcond_without runcheck

Name:           openjpeg
Version:        2.5.4
Release:        1%{?dist}
Summary:        JPEG 2000 codec library
Summary(ru):    Библиотека кодека JPEG 2000
License:        BSD-2-Clause AND MIT
URL:            https://github.com/uclouvain/openjpeg
Source0:        https://github.com/uclouvain/openjpeg/archive/v%{version}/%{name}-%{version}.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:  cmake
BuildRequires:  gcc
BuildRequires:  gcc-c++
BuildRequires:  make

BuildRequires:  jbigkit-devel
BuildRequires:  lcms2-devel
BuildRequires:  libjpeg-turbo-devel
BuildRequires:  liblerc-devel
BuildRequires:  libpng-devel
BuildRequires:  libtiff-devel
BuildRequires:  libwebp-devel
BuildRequires:  zlib-devel
BuildRequires:  zstd-devel

%global openjpeg2_obs_ver 2.5.3-10

Obsoletes:      openjpeg2 < %{openjpeg2_obs_ver}
Provides:       openjpeg2 = %{version}-%{release}
Obsoletes:      openjpeg-libs < 1.5.1-39
Provides:       openjpeg-libs = 1.5.1-39

%description
OpenJPEG is an open source JPEG 2000 codec library.

%description -l ru
OpenJPEG — библиотека с открытым исходным кодом для кодека JPEG 2000.

%package        devel
Summary:        Development files for OpenJPEG
Summary(ru):    Файлы для разработки OpenJPEG
Requires:       %{name}%{?_isa} = %{version}-%{release}
Requires:       %{name}-tools%{?_isa} = %{version}-%{release}
Obsoletes:      openjpeg2-devel < %{openjpeg2_obs_ver}
Provides:       openjpeg2-devel = %{version}-%{release}

%description -n %{name}-devel
Header files, pkg-config metadata and CMake config files for OpenJPEG.

%description -l ru -n %{name}-devel
Заголовочные файлы, метаданные pkg-config и CMake-конфиги для OpenJPEG.

%package        devel-docs
Summary:        OpenJPEG developer documentation
Summary(ru):    Документация для разработчиков OpenJPEG
BuildArch:      noarch
Obsoletes:      openjpeg2-devel-docs < %{openjpeg2_obs_ver}
Provides:       openjpeg2-devel-docs = %{version}-%{release}

%description -n %{name}-devel-docs
Developer documentation for OpenJPEG.

%description -l ru -n %{name}-devel-docs
Документация для разработчиков OpenJPEG.

%package        tools
Summary:        OpenJPEG command-line tools
Summary(ru):    Консольные утилиты OpenJPEG
Requires:       %{name}%{?_isa} = %{version}-%{release}
Obsoletes:      openjpeg2-tools < %{openjpeg2_obs_ver}
Provides:       openjpeg2-tools = %{version}-%{release}

%description -n %{name}-tools
Command line tools for JPEG 2000 file manipulation (opj_compress, opj_decompress, opj_dump).

%description -l ru -n %{name}-tools
Консольные утилиты для работы с файлами JPEG 2000 (opj_compress, opj_decompress, opj_dump).

%if %{with mingw}
BuildRequires:  mingw32-filesystem
BuildRequires:  mingw32-gcc
BuildRequires:  mingw32-lcms2
BuildRequires:  mingw32-libjpeg-turbo
BuildRequires:  mingw32-libpng
BuildRequires:  mingw32-libtiff
BuildRequires:  mingw32-libwebp
BuildRequires:  mingw32-zlib
BuildRequires:  mingw32-zstd

BuildRequires:  mingw64-filesystem
BuildRequires:  mingw64-gcc
BuildRequires:  mingw64-lcms2
BuildRequires:  mingw64-libjpeg-turbo
BuildRequires:  mingw64-libpng
BuildRequires:  mingw64-libtiff
BuildRequires:  mingw64-libwebp
BuildRequires:  mingw64-zlib
BuildRequires:  mingw64-zstd

%package        -n mingw32-%{name}
Summary:        MinGW32 OpenJPEG library
Summary(ru):    Библиотека OpenJPEG для MinGW32
BuildArch:      noarch
Obsoletes:      mingw32-openjpeg2 < %{openjpeg2_obs_ver}
Provides:       mingw32-openjpeg2 = %{version}-%{release}

%description -n mingw32-%{name}
MinGW32 build of OpenJPEG.

%description -l ru -n mingw32-%{name}
Сборка OpenJPEG для MinGW32.

%package        -n mingw32-%{name}-tools
Summary:        MinGW32 OpenJPEG tools
Summary(ru):    Утилиты OpenJPEG для MinGW32
Requires:       mingw32-%{name} = %{version}-%{release}
BuildArch:      noarch
Obsoletes:      mingw32-openjpeg2-tools < %{openjpeg2_obs_ver}
Provides:       mingw32-openjpeg2-tools = %{version}-%{release}

%description -n mingw32-%{name}-tools
MinGW32 OpenJPEG command-line tools.

%description -l ru -n mingw32-%{name}-tools
Консольные утилиты OpenJPEG для MinGW32.

%package        -n mingw64-%{name}
Summary:        MinGW64 OpenJPEG library
Summary(ru):    Библиотека OpenJPEG для MinGW64
BuildArch:      noarch
Obsoletes:      mingw64-openjpeg2 < %{openjpeg2_obs_ver}
Provides:       mingw64-openjpeg2 = %{version}-%{release}

%description -n mingw64-%{name}
MinGW64 build of OpenJPEG.

%description -l ru -n mingw64-%{name}
Сборка OpenJPEG для MinGW64.

%package        -n mingw64-%{name}-tools
Summary:        MinGW64 OpenJPEG tools
Summary(ru):    Утилиты OpenJPEG для MinGW64
Requires:       mingw64-%{name} = %{version}-%{release}
BuildArch:      noarch
Obsoletes:      mingw64-openjpeg2-tools < %{openjpeg2_obs_ver}
Provides:       mingw64-openjpeg2-tools = %{version}-%{release}

%description -n mingw64-%{name}-tools
MinGW64 OpenJPEG command-line tools.

%description -l ru -n mingw64-%{name}-tools
Консольные утилиты OpenJPEG для MinGW64.

%{?mingw_debug_package}
%endif

%prep
%autosetup -p1 -n openjpeg-%{version}

# RU: Удаляем third-party библиотеки, используем системные.
# EN: Remove bundled third-party libraries and use system ones.
find thirdparty/ -mindepth 1 -maxdepth 1 -type d -exec rm -rf {} \; 2>/dev/null || :

%build
%cmake \
    -DCMAKE_BUILD_TYPE=RelWithDebInfo \
    -DOPENJPEG_INSTALL_LIB_DIR=%{_lib} \
%if %{with docs}
    -DBUILD_DOC:BOOL=ON \
%else
    -DBUILD_DOC:BOOL=OFF \
%endif
    -DBUILD_STATIC_LIBS:BOOL=OFF \
    -DBUILD_SHARED_LIBS:BOOL=ON \
%if %{with tests}
    -DBUILD_TESTING:BOOL=ON \
%else
    -DBUILD_TESTING:BOOL=OFF \
%endif
    %{nil}
%cmake_build

%if %{with mingw}
# RU: Сборка MinGW.
# EN: MinGW build.
%mingw_cmake -DCMAKE_BUILD_TYPE=RelWithDebInfo -DBUILD_PKGCONFIG_FILES=ON .
%mingw_make_build
%endif

%install
%cmake_install

# RU: Документацию ставим через %%doc.
# EN: Documentation is installed via %doc.
rm -rf %{buildroot}%{_datadir}/doc/ 2>/dev/null || :

%{_fixperms} %{buildroot}/*

%if %{with mingw}
%mingw_make_install
# RU: Удаляем man и doc из mingw-дерева.
# EN: Remove man and doc from MinGW trees.
rm -rf %{buildroot}%{mingw32_mandir} %{buildroot}%{mingw64_mandir}
rm -rf %{buildroot}%{mingw32_datadir}/doc %{buildroot}%{mingw64_datadir}/doc
%mingw_debug_install_post
%endif

%check
%if %{with tests}
%ctest
%endif

%ldconfig_scriptlets

%files
%license LICENSE
%doc AUTHORS.md NEWS.md README.md THANKS.md
%{_libdir}/libopenjp2.so.*
%{_mandir}/man3/libopenjp2.3*

%files devel
%dir %{_includedir}/openjpeg-2.5/
%{_includedir}/openjpeg-2.5/openjpeg.h
%{_includedir}/openjpeg-2.5/opj_config.h
%{_libdir}/libopenjp2.so
%{_libdir}/cmake/openjpeg-2.5/
%{_libdir}/pkgconfig/libopenjp2.pc

%files devel-docs
%if %{with docs}
%doc %{_vpath_builddir}/doc/html
%endif

%files tools
%{_bindir}/opj_compress
%{_bindir}/opj_decompress
%{_bindir}/opj_dump
%{_mandir}/man1/opj_compress.1*
%{_mandir}/man1/opj_decompress.1*
%{_mandir}/man1/opj_dump.1*

%if %{with mingw}
%files -n mingw32-%{name}
%license LICENSE
%{mingw32_bindir}/libopenjp2.dll
%{mingw32_libdir}/libopenjp2.dll.a
%{mingw32_includedir}/openjpeg-2.5/
%{mingw32_libdir}/pkgconfig/libopenjp2.pc
%{mingw32_libdir}/cmake/openjpeg-2.5/

%files -n mingw32-%{name}-tools
%{mingw32_bindir}/opj_compress.exe
%{mingw32_bindir}/opj_decompress.exe
%{mingw32_bindir}/opj_dump.exe

%files -n mingw64-%{name}
%license LICENSE
%{mingw64_bindir}/libopenjp2.dll
%{mingw64_libdir}/libopenjp2.dll.a
%{mingw64_includedir}/openjpeg-2.5/
%{mingw64_libdir}/pkgconfig/libopenjp2.pc
%{mingw64_libdir}/cmake/openjpeg-2.5/

%files -n mingw64-%{name}-tools
%{mingw64_bindir}/opj_compress.exe
%{mingw64_bindir}/opj_decompress.exe
%{mingw64_bindir}/opj_dump.exe
%endif

%changelog
* Mon Jan 12 2026 NiceOS Team <niceos@ncsgp.ru> - 2.5.4-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
