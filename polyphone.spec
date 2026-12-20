# qmake sucks
%undefine _debugsource_packages

Summary:	A sound-font editor for quickly designing musical instruments
Name: polyphone
Version: 2.7.4
Release: 1
License: GPL-3.0-only
Group: Sound
Url: https://www.polyphone.io/
Source0: https://github.com/davy7125/polyphone/archive/%{version}/%{name}-%{version}.tar.gz
BuildRequires:	cmake >= 3.22
BuildRequires:	make
BuildRequires:	python
#BuildRequires:	stk-devel
BuildRequires:	cmake(Qt6Concurrent)
BuildRequires:	cmake(Qt6Core)
BuildRequires:	cmake(Qt6Gui)
BuildRequires:	cmake(Qt6LinguistTools)
BuildRequires:	cmake(Qt6Network)
BuildRequires:	cmake(Qt6PrintSupport)
BuildRequires:	cmake(Qt6Svg)
BuildRequires:	cmake(Qt6Widgets)
BuildRequires:	pkgconfig(alsa)
BuildRequires:	pkgconfig(cups)
BuildRequires:	pkgconfig(flac)
BuildRequires:	pkgconfig(gl)
BuildRequires:	pkgconfig(glib-2.0)
BuildRequires:	pkgconfig(jack)
BuildRequires:	pkgconfig(ogg)
BuildRequires:	pkgconfig(openssl)
BuildRequires:	pkgconfig(portaudio-2.0)
BuildRequires:	pkgconfig(rtaudio)
BuildRequires:	pkgconfig(rtmidi)
BuildRequires:	pkgconfig(sndfile)
BuildRequires:	pkgconfig(vorbis)
BuildRequires:	pkgconfig(vorbisenc)
BuildRequires:	pkgconfig(vorbisfile)
BuildRequires:	pkgconfig(zlib)

%description
Polyphone is an open-source sound-font editor for creating musical
instruments, featuring:
  * editing of sf2, sf3, sfz and sfArk file formats;
  * compatible with jack and asio audio servers;
  * built-in synthesizer, controlled by a virtual keyboard
    or midi signals;
  * automatic recognition of root keys;
  * automatic loop of samples;
  * simultaneous editing of parameters;
  * specific tools for musical instrument creation;
  * recorder to keep a trace of what is played in a .wav file;
  * sound-font browser connected to the online repository.

%files -f %{name}.lang
%license LICENSE.txt
%doc %{_docdir}/%{name}/changelog
%doc %{_docdir}/%{name}/README.md
%{_bindir}/%{name}
%{_datadir}/mime/packages/%{name}.xml
%{_iconsdir}/hicolor/512x512/apps/%{name}.png
%{_iconsdir}/hicolor/*/mimetypes/*.png
%{_datadir}/applications/io.%{name}.%{name}.desktop
%{_metainfodir}/io.%{name}.%{name}.metainfo.xml
%{_mandir}/man1/%{name}.1*

#-----------------------------------------------------------------------------
  
%prep
%autosetup -p1

pushd sources
	sed -i 's|2.7.1-BETA|%{version}|' version.txt
popd



%build
#TODO: Find a way to build the plugin (need JUCE and clap-juce-extensions)
pushd sources
	%cmake -DPOLYPHONE_QT_VERSION=6
	%make_build
popd


%install
%make_install -C sources/build

%find_lang %{name} --with-man


