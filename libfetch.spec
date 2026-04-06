Summary:	High-level interface for retreiving and uploading files using Uniform Resource Locators
Summary(pl.UTF-8):	Wysokopoziomowy interfejs do pobierania i przesyłania plików z użyciem URI
Name:		libfetch
Version:	2.26
Release:	1
License:	BSD
Group:		Libraries
Source0:	http://gogglesmm.googlecode.com/files/%{name}-%{version}-arch.tar.gz
# Source0-md5:	256b7875cddb348d35a6a1817819a76f
Patch0:		makefile-user-cflags.patch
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
%patch -P0 -p1

%{__sed} -i "s@^Q.*=.*@Q =@g" Makefile.linux

%build
%{__make} -f Makefile.linux \
	USERCFLAGS="%{rpmcflags}" \
	LDFLAGS="%{rpmcflags} %{rpmldflags}" \
	CC="%{__cc}" \
	LD="%{__cc}" \
	AR="%{__ar}"

%install
rm -rf $RPM_BUILD_ROOT

%{__make} -f Makefile.linux install \
	prefix="%{_prefix}" \
	libdir="%{_libdir}" \
	DESTDIR=$RPM_BUILD_ROOT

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
