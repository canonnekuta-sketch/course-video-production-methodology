#!/bin/bash
# Fish stream wav headers report a wrong length: re-mux, then trim edge silence (keep about 80 ms).
cd "$(dirname "$0")"; mkdir -p fixed trim
for f in main/t*.wav; do b=$(basename $f)
  ffmpeg -v error -y -i $f -c:a pcm_s16le -ar 44100 -ac 1 fixed/$b
  ffmpeg -v error -y -i fixed/$b -af "silenceremove=start_periods=1:start_threshold=-50dB:start_silence=0.08,areverse,silenceremove=start_periods=1:start_threshold=-50dB:start_silence=0.12,areverse" trim/$b
done
