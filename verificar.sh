#!/bin/bash
set -euo pipefail
archivo=video/campo-flujo-9x16-v100.mp4
mkdir -p video/frames
for segundo in 1 6 15 22 30 39 44; do
    ffmpeg -v error -y -ss "$segundo" -i "$archivo" -frames:v 1 "video/frames/t${segundo}.png"
done
cp video/frames/t30.png video/campo-flujo-portada.png
ffprobe -v error -show_entries stream=codec_name,width,height,r_frame_rate,duration,nb_frames,sample_rate,channels:format=duration "$archivo"
ffmpeg -i "$archivo" -vn -af volumedetect -f null - 2>&1 | grep '_volume:'
md5sum "$archivo"
