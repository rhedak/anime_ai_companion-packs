#!/bin/sh
# Puts the tall cover (thumbnail.py) on the trailer's first ten frames (a third of a second), so that a site which only
# offers a frame of the video as the cover can be given that one, and the video's first frame is it. Those ten frames are
# the trailer's fade up from black, so the length and the sound stay as they are. Writes a new file beside the trailer.
#   sh stories-art/malfoid-year4/trailer/cover-frame.sh [folder with the trailer and the cover, default ~/Downloads]
set -e
dir="${1:-$HOME/Downloads}"
ffmpeg -y -loglevel error \
  -i "$dir/malfoid-year-three-four-trailer.mp4" \
  -i "$dir/malfoid-year-three-four-thumbnail-tall.jpg" \
  -filter_complex "[1:v]scale=1080:1920:out_color_matrix=bt709:out_range=tv,format=yuv420p,setsar=1[cover];[0:v][cover]overlay=enable='lt(n,10)':eof_action=repeat,format=yuv420p[v]" \
  -map "[v]" -map 0:a -c:v libx264 -preset slow -crf 18 -c:a copy -movflags +faststart \
  "$dir/malfoid-year-three-four-trailer-with-cover.mp4"
echo "wrote $dir/malfoid-year-three-four-trailer-with-cover.mp4"
