#!/bin/bash
# rehace.sh id escenaA escenaB : vuelve a hacer solo esas escenas y las empalma en sal/id.mp4
cd /home/claude/duelos; d=$1; r=$(DUELO=$d python3 duelo.py escena $2 $3 2>/dev/null | tail -1); a=${r% *}; b=${r#* }
ffmpeg -y -loglevel error -i sal/$d.mp4 -i $d/e.mp4 -filter_complex "[0:v]split=2[p][q];[p]trim=start_frame=0:end_frame=$a,setpts=PTS-STARTPTS[x];[q]trim=start_frame=$b,setpts=PTS-STARTPTS[y];[1]setpts=PTS-STARTPTS[m];[x][m][y]concat=n=3[v]" -map "[v]" -map 0:a -c:v libx264 -preset medium -b:v 20M -maxrate 26M -bufsize 40M -pix_fmt yuv420p -r 24 -c:a copy -movflags +faststart sal/$d.n.mp4 && mv sal/$d.n.mp4 sal/$d.mp4; echo $d $a $b $(ffprobe -v error -show_entries stream=nb_frames -of csv=p=0 sal/$d.mp4 | tr '\n' ' ')
