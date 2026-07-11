%global tl_name lydtype
%global tl_revision 76924

Name:		texlive-%{tl_name}
Epoch:		1
Version:	1.0
Release:	%{tl_revision}.1
Summary:	Typing in the Lydian alphabet
Group:		Publishing
URL:		https://www.ctan.org/tex-archive/fonts/lydtype
License:	lppl1.3c ofl
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/lydtype.r%{tl_revision}.tar.xz
Source1:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/lydtype.doc.r%{tl_revision}.tar.xz
BuildArch:	noarch
BuildSystem:	texlive
Provides:	texlive(%{tl_name}) = %{tl_revision}

%description
This package aims to allow platform-agnostic typing in the Lydian
alphabet using LaTeX, in particular as a way to deal with the fact that
Overleaf does not support direct input of certain characters outside of
a given Unicode range. The package was developed for use with LuaLaTeX
and XeLaTeX, functionality with other compilers is not guaranteed. The
package includes the Noto Sans Lydian font as developed by Google.

