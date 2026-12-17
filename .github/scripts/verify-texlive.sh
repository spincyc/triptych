#!/bin/bash
# Run inside the new image before publishing.
set -euo pipefail
grep -F -q '$repo/os/$arch' /etc/pacman.d/mirrorlist \
  || { echo 'the mirrorlist lost pacman placeholders' >&2; exit 1; }
cat /etc/pacman.d/mirrorlist
pdflatex --version | sed -n 1,2p
test -n "${PACKAGES}"
# Deliberately unquoted: the package set is a word list.
# shellcheck disable=SC2086
pacman -Q ${PACKAGES}
command -v pdftotext pdfinfo make git xelatex xdvipdfmx
# The print-compile job typesets XeTeX editions and Latin hyphenation
# from this image without installing anything.
printf '%s\n' '\documentclass{article}' '\usepackage[latin]{babel}' \
  '\begin{document}Agnus Dei, qui tollis peccata mundi.\end{document}' > /tmp/xetex-probe.tex
xelatex -no-shell-escape -interaction=nonstopmode -halt-on-error \
  -output-directory=/tmp /tmp/xetex-probe.tex > /dev/null \
  || { tail -n 40 /tmp/xetex-probe.log; kpsewhich -all xelatex.fmt; exit 1; }
test -n "$(kpsewhich latin.ldf)"
test -n "$(kpsewhich hyph-la.tex)"
# XeTeX editions name these families through system fontconfig.
for family in 'Latin Modern Roman' 'Libertinus Serif' 'Libertinus Sans' \
    'Libertinus Mono' Junicode FreeSerif; do
  found="$(fc-match --format '%{family[0]}' "$family")"
  test "$found" = "$family" || { echo "font family $family resolves to $found" >&2; exit 1; }
done
