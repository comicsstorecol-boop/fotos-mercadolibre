# muxa.sh id : rehace solo el audio y lo pone al video
cd /home/claude/duelos; DUELO=$1 python3 d_audio.py >/dev/null 2>&1; ffmpeg -y -loglevel error -i sal/$1.mp4 -i $1/mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -shortest -movflags +faststart sal/$1.n.mp4 && mv sal/$1.n.mp4 sal/$1.mp4; DUELO=$1 python3 oye_f.py 2>/dev/null | sed -n '1p;9p'
