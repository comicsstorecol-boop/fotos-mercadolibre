#!/bin/bash
# hace.sh id [nombre_final] : render (2 procesos) + audio + cierre fijo + revisión
cd /home/claude/duelos; export DUELO=$1; d=$1
python3 duelo.py $d/b1.mp4 0 .5 >$d/b1.log 2>&1 & A=$!; python3 duelo.py $d/b2.mp4 .5 1 >$d/b2.log 2>&1 & B=$!; wait $A $B
python3 d_audio.py >$d/a.log 2>&1
Z=/home/claude/kit-fabrica/ejemplos/versus/cierre/cierre_listo.mp4
printf "file '%s'\n" /home/claude/vs/a.mp4 $PWD/$d/b1.mp4 $PWD/$d/b2.mp4 $Z > $d/l.txt
ffmpeg -y -loglevel error -f concat -safe 0 -i $d/l.txt -i $d/mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -shortest -movflags +faststart sal/$d.mp4 2>$d/c.log
python3 oye_f.py 2>/dev/null > $d/oye.txt
echo "$d $(ffprobe -v error -show_entries stream=nb_frames,duration -of csv=p=0 sal/$d.mp4 | tr '\n' ' ') $(ffmpeg -hide_banner -i sal/$d.mp4 -af ebur128=peak=true -f null - 2>&1 | grep -E ' I:|Peak:' | tail -2 | tr -s ' \n' ' ')" >> hechos.txt
