# gen <key> <pitch> <tempo> <length_scale> "<text>"  -> v_<key>.wav (44.1 kHz mono)
M=/home/claude/facts/en-us-ryan-high.onnx
gen(){ echo "$5" | python3 -m piper -m $M --length_scale $4 -f /tmp/raw_$1.wav >/dev/null 2>&1
 ffmpeg -y -loglevel error -i /tmp/raw_$1.wav -af "asetrate=22050*$2,aresample=44100,atempo=$3" -ac 1 -ar 44100 v_$1.wav; }
gen ow 1.18 0.9 0.9 "Owww! Ow!"
gen seriously 1.1 0.95 1.0 "Seriously?"
gen doors 1.22 0.88 0.75 "STUPID DOORS!"
gen never 1.0 1.0 1.15 "Never mind."
