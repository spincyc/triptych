# SPDX-License-Identifier: MIT
# pages.yml owns both immutable pins and the full package list.
ARG BASE
FROM ${BASE}

ARG BASE
ARG SNAPSHOT
ARG PACKAGES
ARG REPOSITORY
LABEL org.opencontainers.image.source="https://github.com/${REPOSITORY}" \
      org.opencontainers.image.description="TeX Live toolchain for the Triptych corpus, resolved from ${BASE} against the Arch Linux Archive snapshot ${SNAPSHOT}." \
      triptych.arch-image="${BASE}" \
      triptych.arch-snapshot="${SNAPSHOT}" \
      triptych.arch-packages="${PACKAGES}"

# Pacman must receive its own two placeholders literally.
RUN printf 'Server=https://archive.archlinux.org/repos/%s/$repo/os/$arch\n' "$SNAPSHOT" > /etc/pacman.d/mirrorlist \
 && pacman -Sy --noconfirm --needed archlinux-keyring \
 && pacman -Syu --noconfirm --needed ${PACKAGES} \
 && ln -sf /usr/share/fontconfig/conf.avail/09-texlive-fonts.conf /etc/fonts/conf.d/09-texlive-fonts.conf \
 && fmtutil-sys --byfmt xelatex \
 && mktexlsr \
 && fc-cache -f \
 && pacman -Scc --noconfirm
