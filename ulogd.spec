Name:           ulogd
Version:        2.0.7
Release:        2%{?dist}
Summary:        Userspace logging daemon for netfilter/iptables

License:        GPL-2.0-only
URL:            https://www.netfilter.org/projects/ulogd/
Source0:        https://www.netfilter.org/projects/ulogd/files/%{name}-%{version}.tar.bz2
Source1:        ulogd.service
Source2:        ulogd.logrotate

BuildRequires:  gcc
BuildRequires:  make
BuildRequires:  systemd-rpm-macros
BuildRequires:  pkgconfig(libnfnetlink) >= 1.0.1
BuildRequires:  pkgconfig(libnetfilter_log) >= 1.0.0
BuildRequires:  pkgconfig(libnetfilter_conntrack) >= 1.0.2
BuildRequires:  pkgconfig(libmnl) >= 1.0.3
BuildRequires:  pkgconfig(libnetfilter_acct) >= 1.0.1
BuildRequires:  pkgconfig(jansson)
BuildRequires:  pkgconfig(libpcap)
BuildRequires:  pkgconfig(libpq)
BuildRequires:  pkgconfig(sqlite3)
BuildRequires:  pkgconfig(dbi)
BuildRequires:  mariadb-connector-c-devel

%{?systemd_requires}

%description
ulogd is a userspace logging daemon for netfilter/iptables related logging.
This includes NFLOG packet logging, connection tracking (NFCT) event logging,
and connection-based accounting (NFACCT). It uses a modular plugin architecture
for input, filtering, and output.

%package mysql
Summary:        MySQL/MariaDB output plugin for ulogd
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description mysql
This package contains the MySQL/MariaDB output plugin for ulogd, along with
the database schema SQL files.

%package pgsql
Summary:        PostgreSQL output plugin for ulogd
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description pgsql
This package contains the PostgreSQL output plugin for ulogd, along with
the database schema SQL files.

%package sqlite
Summary:        SQLite3 output plugin for ulogd
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description sqlite
This package contains the SQLite3 output plugin for ulogd, along with
the database schema SQL file.

%package pcap
Summary:        PCAP output plugin for ulogd
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description pcap
This package contains the PCAP output plugin for ulogd for writing logged
packets in libpcap format.

%package dbi
Summary:        DBI output plugin for ulogd
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description dbi
This package contains the libdbi database output plugin for ulogd.

%prep
%autosetup

%build
%configure \
    --with-dbi-lib=%{_libdir}
%make_build

%install
%make_install
find %{buildroot} -type f -name '*.la' -delete

install -Dpm 0644 ulogd.conf %{buildroot}%{_sysconfdir}/ulogd.conf
install -Dpm 0644 %{SOURCE1} %{buildroot}%{_unitdir}/ulogd.service
install -Dpm 0644 %{SOURCE2} %{buildroot}%{_sysconfdir}/logrotate.d/ulogd

%post
%systemd_post ulogd.service

%preun
%systemd_preun ulogd.service

%postun
%systemd_postun_with_restart ulogd.service

%files
%license COPYING
%doc AUTHORS README TODO doc/ulogd.sgml
%config(noreplace) %{_sysconfdir}/ulogd.conf
%dir %{_sysconfdir}/logrotate.d
%config(noreplace) %{_sysconfdir}/logrotate.d/ulogd
%{_sbindir}/ulogd
%{_unitdir}/ulogd.service
%{_mandir}/man8/ulogd.8*
%dir %{_libdir}/ulogd
%{_libdir}/ulogd/ulogd_filter_HWHDR.so
%{_libdir}/ulogd/ulogd_filter_IFINDEX.so
%{_libdir}/ulogd/ulogd_filter_IP2BIN.so
%{_libdir}/ulogd/ulogd_filter_IP2HBIN.so
%{_libdir}/ulogd/ulogd_filter_IP2STR.so
%{_libdir}/ulogd/ulogd_filter_MARK.so
%{_libdir}/ulogd/ulogd_filter_PRINTFLOW.so
%{_libdir}/ulogd/ulogd_filter_PRINTPKT.so
%{_libdir}/ulogd/ulogd_filter_PWSNIFF.so
%{_libdir}/ulogd/ulogd_inpflow_NFACCT.so
%{_libdir}/ulogd/ulogd_inpflow_NFCT.so
%{_libdir}/ulogd/ulogd_inppkt_NFLOG.so
%{_libdir}/ulogd/ulogd_inppkt_ULOG.so
%{_libdir}/ulogd/ulogd_inppkt_UNIXSOCK.so
%{_libdir}/ulogd/ulogd_output_GPRINT.so
%{_libdir}/ulogd/ulogd_output_GRAPHITE.so
%{_libdir}/ulogd/ulogd_output_JSON.so
%{_libdir}/ulogd/ulogd_output_LOGEMU.so
%{_libdir}/ulogd/ulogd_output_NACCT.so
%{_libdir}/ulogd/ulogd_output_OPRINT.so
%{_libdir}/ulogd/ulogd_output_SYSLOG.so
%{_libdir}/ulogd/ulogd_output_XML.so
%{_libdir}/ulogd/ulogd_raw2packet_BASE.so

%files mysql
%doc doc/mysql-ulogd2.sql doc/mysql-ulogd2-flat.sql
%{_libdir}/ulogd/ulogd_output_MYSQL.so

%files pgsql
%doc doc/pgsql-ulogd2.sql doc/pgsql-ulogd2-flat.sql
%{_libdir}/ulogd/ulogd_output_PGSQL.so

%files sqlite
%doc doc/sqlite3.table
%{_libdir}/ulogd/ulogd_output_SQLITE3.so

%files pcap
%{_libdir}/ulogd/ulogd_output_PCAP.so

%files dbi
%{_libdir}/ulogd/ulogd_output_DBI.so

%changelog
* Mon Dec 14 2026 Godvin Ouseph <godvvino@gmail.com> - 2.0.7-2
- Switch ulogd.service to Type=simple to avoid pidfile SELinux denial

* Mon Dec 14 2026 Godvin Ouseph <godvvino@gmail.com> - 2.0.7-1
- Initial package for ulogd
