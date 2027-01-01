# rev.sh id : hoja de 24 cuadros del video terminado
ffmpeg -y -loglevel error -i sal/$1.mp4 -vf "fps=1/2.7,scale=270:-1,tile=8x3" -frames:v 1 q/R_$1.jpg
