Summary:        Mail retrieval utility for remote mailboxes
Summary(ru):    Программа для получения почты из удалённых почтовых ящиков
Name:           fetchmail
Version:        6.5.2
Release:        1%{?dist}
License:        GPL-2.0-or-later AND LicenseRef-Fedora-Public-Domain
URL:            http://www.fetchmail.info/
Source0:        http://downloads.sourceforge.net/%{name}/%{name}-%{version}.tar.xz
Source1:        http://downloads.sourceforge.net/%{name}/%{name}-%{version}.tar.xz.asc

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:  gcc
BuildRequires:  gettext-devel
BuildRequires:  krb5-devel
BuildRequires:  make
BuildRequires:  openssl-devel
BuildRequires:  python3-devel

# RU: Для разбивки лицензирования по файлам смотрите COPYING в исходниках.
# EN: For a breakdown of licensing per file, see COPYING in the sources.

%description
Fetchmail is a mail-retrieval utility that downloads messages from remote mailboxes
(POP3, IMAP, ETRN, ODMR and related protocols) and forwards them to a local delivery
agent or SMTP/LMTP server. It can run interactively or as a daemon, periodically
polling mailboxes and supporting secure connections via SSL/TLS and GSSAPI/Kerberos.

%description -l ru
Fetchmail — утилита для получения электронной почты из удалённых почтовых ящиков
(POP3, IMAP, ETRN, ODMR и родственные протоколы) и передачи её локальному агенту
доставки или серверу SMTP/LMTP. Может работать в интерактивном режиме или как демон,
периодически опрашивая почтовые ящики, и поддерживает защищённые соединения SSL/TLS
и GSSAPI/Kerberos.

%prep
%setup -q

%build
%configure \
    --enable-POP3 \
    --enable-IMAP \
    --with-ssl \
    --without-hesiod \
    --enable-ETRN \
    --enable-NTLM \
    --enable-SDPS \
    --enable-RPA \
    --enable-nls \
    --with-kerberos5 \
    --with-gssapi \
    --enable-fallback=no
make

%install
make install DESTDIR=%{buildroot}

# RU: Удаляем fetchmailconf (GUI/скрипты) — в этом пакете не поставляется.
# EN: Remove fetchmailconf (GUI/scripts) — not shipped in this package.
rm -f %{buildroot}%{_bindir}/fetchmailconf*
rm -f %{buildroot}%{_mandir}/man1/fetchmailconf.1*
rm -f %{buildroot}%{python3_sitelib}/fetchmailconf.py*
rm -f %{buildroot}%{python3_sitelib}/__pycache__/fetchmailconf*

%find_lang %name

%files -f %{name}.lang
%license COPYING
%doc FAQ FEATURES NEWS NOTES README README.SSL TODO contrib/systemd
%{_bindir}/fetchmail
%{_mandir}/man1/fetchmail.1*

%changelog
* Sat Jan 10 2026 NiceOS Team <niceos@ncsgp.ru> - 6.5.2-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
