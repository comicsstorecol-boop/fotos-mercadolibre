#!/bin/bash
# parche.sh id : cambia el letrero por el logo nuevo en un video ya hecho, sin rehacerlo todo
cd /home/claude/duelos; export DUELO=$1; d=$1
[ -f $d/t1.mp4 ] || python3 duelo.py tramos 0 2>/dev/null & [ -f $d/t1.mp4 ] || python3 duelo.py tramos 1 2>/dev/null & wait
printf "file '%s'\n" $PWD/$d/b1.mp4 $PWD/$d/b2.mp4 > $d/l2.txt
# el cuerpo empieza en el cuadro 18 del video
ffmpeg -y -loglevel error -f concat -safe 0 -i $d/l2.txt -i $d/t0.mp4 -i $d/t1.mp4 -filter_complex "[0]split=3[p][q][r];[p]trim=start_frame=0:end_frame=276,setpts=PTS-STARTPTS[a];[q]trim=start_frame=420:end_frame=756,setpts=PTS-STARTPTS[b];[r]trim=start_frame=900,setpts=PTS-STARTPTS[c];[1]setpts=PTS-STARTPTS[x];[2]setpts=PTS-STARTPTS[y];[a][x][b][y][c]concat=n=5" -c:v libx264 -preset medium -b:v 20M -maxrate 26M -bufsize 40M -pix_fmt yuv420p -r 24 $d/b.mp4
Z=/home/claude/kit-fabrica/ejemplos/versus/cierre/cierre_listo.mp4
printf "file '%s'\n" /home/claude/vs/a.mp4 $PWD/$d/b.mp4 $Z > $d/l.txt
ffmpeg -y -loglevel error -f concat -safe 0 -i $d/l.txt -i $d/mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -shortest -movflags +faststart sal/$d.mp4
echo $d $(ffprobe -v error -count_frames -select_streams v -show_entries stream=nb_read_frames -of csv=p=0 sal/$d.mp4) cuerpo $(ffprobe -v error -show_entries stream=nb_frames -of csv=p=0 $d/b1.mp4 $2) $(ffprobe -v error -show_entries stream=nb_frames -of csv=p=0 $d/b.mp4)
