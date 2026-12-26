%global	debug_package %{nil}

Summary:	ZynAddSubFX with improved RT capacities
Name:		yoshimi
Version:	2.3.6.6
Release:	1
License:	GPL-2.0-or-later
Group:	Sound
Url:		https://yoshimi.sourceforge.io/
Source0:	https://github.com/Yoshimi/yoshimi/archive/%{name}-%{version}.tar.gz
BuildRequires:	cmake  >= 3.12
BuildRequires:	desktop-file-utils
BuildRequires:	fltk-fluid
BuildRequires:	make
BuildRequires:	boost-devel
BuildRequires:	fltk-devel 
BuildRequires:	pkgconfig(alsa)
BuildRequires:	pkgconfig(cairo)
BuildRequires:	pkgconfig(fftw3)
BuildRequires:	pkgconfig(fontconfig) >= 0.22
BuildRequires:	pkgconfig(glu)
BuildRequires:	pkgconfig(jack)
BuildRequires:	pkgconfig(lv2)
BuildRequires:	pkgconfig(mxml4)
BuildRequires:	pkgconfig(ncurses)
BuildRequires:	pkgconfig(readline)
BuildRequires:	pkgconfig(sndfile)
BuildRequires:	pkgconfig(x11)
BuildRequires:	pkgconfig(xext)
BuildRequires:	pkgconfig(zlib)

%description
Yoshimi is the legendary and powerful ZynAddSubFX multitimbral standalone
synthesizer, but with improved real-time capacities. Yoshimi can use
either ALSA or JACK for both Audio and MIDI, the default now being JACK.

%files
%license COPYING
%doc %{_datadir}/doc/%{name}/
%{_bindir}/%{name}
%{_libdir}/lv2/%{name}.lv2/
%dir %{_datadir}/%{name}
%{_datadir}/%{name}/*
%{_datadir}/applications/%{name}.desktop
%{_datadir}/metainfo/%{name}.metainfo.xml
%{_datadir}/pixmaps/%{name}.png
%{_iconsdir}/hicolor/*/apps/%{name}.*
%{_iconsdir}/hicolor/scalable/apps/%{name}_alt.svg
%{_mandir}/man1/%{name}.1.*

#-----------------------------------------------------------------------------

%prep
%autosetup -p1

# Fix FSF address
sed -i 's/51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA/31 Milk Street, # 960789, Boston, MA 02196, USA/g' COPYING


%build
cd src
%cmake  \
	-DCMAKE_CXX_FLAGS="%{optflags} -fPIC" \
	-DFLTK_INCLUDE_DIR=%{_includedir}/FL \
	-DCMAKE_INSTALL_PREFIX=%{_prefix}

%make_build


%install
cd src
%make_install -C build

# Drop hidden files
rm -f %{buildroot}%{_datadir}/%{name}/banks/*/.bankdir

# We pick the example files as doc: avoid a zillion of "files-duplicate" rpmlint warnings
rm -rf %{buildroot}%{_datadir}/%{name}/examples/*
rmdir %{buildroot}%{_datadir}/%{name}/examples/
rm -rf %{buildroot}%{_datadir}/doc/%{name}/Yoshimi_License_History.txt

# Fix perms
chmod -R 755 %{buildroot}%{_datadir}/%{name}/banks
chmod -R 755 %{buildroot}%{_datadir}/%{name}/presets
chmod a-X %{buildroot}%{_datadir}/%{name}/banks/*/*
chmod a-X %{buildroot}%{_datadir}/%{name}/presets/*
chmod 755 %{buildroot}%{_docdir}/%{name}
chmod 755 %{buildroot}%{_docdir}/%{name}/Histories
chmod 755 %{buildroot}%{_docdir}/%{name}/examples
chmod 755 %{buildroot}%{_docdir}/%{name}/examples/themes
find %{buildroot}%{_docdir}/%{name}/%{name}_user_guide -type d| xargs chmod 755

# Fix .desktop file
desktop-file-edit \
	--remove-key="Version" \
	--add-category="X-OpenMandriva-Sound" \
	%{buildroot}%{_datadir}/applications/%{name}.desktop
