#!/bin/sh
# Builds the three versions for Linux. Needs gcc and upx.
set -e
F="-O2 -s -Wl,--build-id=none"
python3 mkstrings.py 0    && gcc $F -DVERSION=1 -o coursesim_v1 coursesim.c
python3 mkstrings.py 0x5A && gcc $F -DVERSION=2 -o coursesim_v2 coursesim.c
rm -f coursesim_v3
gcc $F -DVERSION=3 -o coursesim_v3_unpacked coursesim.c
upx -q --best -o coursesim_v3 coursesim_v3_unpacked >/dev/null
rm -f strings_v.h coursesim_v3_unpacked
sha256sum coursesim_v1 coursesim_v2 coursesim_v3
