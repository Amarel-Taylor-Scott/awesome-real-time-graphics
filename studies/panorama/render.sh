#!/bin/sh
# Local synthetic stills only. Run from a writable copy of this source folder.
set -eu
cd "$(dirname "$0")"
nice -n 18 clang++ -std=c++17 -O3 -Wall -Wextra -pedantic gallery.cpp -o gallery
mkdir -p frames
for i in 1 3 0 2 4; do
 date -u
 free=$(df -k . | tail -1 | awk '{print $4}')
 if [ "$free" -lt 196608 ]; then echo "Low disk, pause"; exit 2; fi
 if [ ! -s "frames/gallery-$i.jpg" ];then
  /usr/bin/time -p nice -n 18 ./gallery "$i" 3072 11 > frames/partial.ppm
  nice -n 18 ffmpeg -hide_banner -loglevel error -filter_threads 1 -threads 1 -i frames/partial.ppm -pix_fmt yuvj444p -q:v 2 -frames:v 1 -threads 1 -y frames/still.jpg
  mv frames/still.jpg "frames/gallery-$i.jpg"
  rm frames/partial.ppm
  echo "Rendered $i"
 fi
done
wc -c frames/gallery-*.jpg
