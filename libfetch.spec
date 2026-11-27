Summary:	High-level interface for retreiving and uploading files using Uniform Resource Locators
Summary(pl.UTF-8):	Wysokopoziomowy interfejs do pobierania i przesyłania plików z użyciem URI
Name:		libfetch
Version:	2.33
Release:	2
License:	BSD
Group:		Libraries
Source0:	https://sources.archlinux.org/other/libfetch/%{name}-%{version}.tar.gz
# Source0-md5:	a176b94f7f30344ef8a71c047ca2136b
# https://gitlab.alpinelinux.org/alpine/aports/-/raw/v3.8.5/main/libfetch/Makefile?ref_type=tags&inline=false
Source1:	libfetch-Makefile
Patch0:		makefile-user-cflags.patch
Patch1:		libfetch-CVE-2021-36159.patch
URL:		https://cvsweb.netbsd.org/bsdweb.cgi/pkgsrc/net/libfetch/
BuildRequires:	openssl-devel
BuildRequires:	sed >= 4.0
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%description
Provides a high-level interface for retreiving and uploading files
using Uniform Resource Locators.

%description -l pl.UTF-8
Ta biblioteka zapewnia wysokopoziomowy interfejs do pobierania i
przesyłania plików z użyciem URI (Uniform Resource Locator).

%package devel
Summary:	Header files for libfetch library
Summary(pl.UTF-8):	Pliki nagłówkowe biblioteki libfetch
Group:		Development/Libraries
Requires:	%{name} = %{version}-%{release}

%description devel
Header files for libfetch library.

%description devel -l pl.UTF-8
Pliki nagłówkowe biblioteki libfetch.

%package static
Summary:	Static libfetch library
Summary(pl.UTF-8):	Statyczna biblioteka libfetch
Group:		Development/Libraries
Requires:	%{name}-devel = %{version}-%{release}

%description static
Static libfetch library.

%description static -l pl.UTF-8
Statyczna biblioteka libfetch.

%prep
%setup -q
cp -p %{SOURCE1} Makefile.linux
%patch -P0 -p1
%patch -P1 -p1

%build
%{__make} -f Makefile.linux \
	USERCFLAGS="%{rpmcflags}" \
	LDFLAGS="%{rpmcflags} %{rpmldflags}" \
	CC="%{__cc}" \
	LD="%{__cc}" \
	AR="%{__ar}" \
	Q=

%install
rm -rf $RPM_BUILD_ROOT

%{__make} -f Makefile.linux install \
	prefix="%{_prefix}" \
	libdir="%{_libdir}" \
	DESTDIR=$RPM_BUILD_ROOT \
	Q=

%clean
rm -rf $RPM_BUILD_ROOT

%post	-p /sbin/ldconfig
%postun	-p /sbin/ldconfig

%files
%defattr(644,root,root,755)
%attr(755,root,root) %{_libdir}/libfetch.so

%files devel
%defattr(644,root,root,755)
%{_includedir}/fetch.h
%{_mandir}/man3/fetch.3*

%files static
%defattr(644,root,root,755)
%{_libdir}/libfetch.a
