Summary:	Simple and fast implementation of enumerations with native PHP
Name:		php-marc-mabe-php-enum
Version:	4.7.2
Release:	1
License:	BSD
Group:		Development/Libraries
Source0:	https://github.com/marc-mabe/php-enum/archive/refs/tags/v%{version}/php-enum-%{version}.tar.gz
# Source0-md5:	caa93ef5d72b15fdc9e86adc07013658
URL:		https://github.com/marc-mabe/php-enum
Requires:	php(core) >= 7.1
Requires:	php(reflection)
BuildArch:	noarch
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%description
Simple and fast implementation of enumerations with native PHP.

This library provides Enum, EnumSet and EnumMap classes for PHP.

%prep
%setup -q -n php-enum-%{version}

%install
rm -rf $RPM_BUILD_ROOT
install -d $RPM_BUILD_ROOT%{php_data_dir}/MabeEnum
cp -a src/* $RPM_BUILD_ROOT%{php_data_dir}/MabeEnum
cp -a stubs/* $RPM_BUILD_ROOT%{php_data_dir}/MabeEnum

%clean
rm -rf $RPM_BUILD_ROOT

%files
%defattr(644,root,root,755)
%doc README.md LICENSE.txt
%{php_data_dir}/MabeEnum
