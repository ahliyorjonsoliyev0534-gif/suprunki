# usage: compile.sh <render_dir> <out.mp4>
set -eu
D=$1; OUT=$2; S=$(dirname $0); F=${FONT:-$S/../assets/fonts/LuckiestGuy-Regular.ttf}; W=$D/_seg; mkdir -p $W; rm -f $W/*.mp4 $W/list.txt
i=0
for v in $(ls -d $D/2*/ | sort); do
  [ -f $v/video.mp4 ] || continue
  st=$(basename $v | sed 's/.*-crew-//'); st=${st%/}
  case $st in party) L="COLOR PARTY";; hero) L="NEW CHARACTER";; game) L="MAKE THE BEAT";; mix) L="WAKE UP MIX";; band) L="BUILD THE BAND";; shadow) L="GUESS THE SHADOW";; odd) L="FIND THE ODD ONE";; sleepy) L="EVERYONE SLEEPY";; baby) L="EVERYONE BABY";; dizzy) L="EVERYONE DIZZY";; upside) L="UPSIDE DOWN";; sad) L="EVERYONE SAD";; happy) L="EVERYONE HAPPY";; tiny) L="EVERYONE TINY";; giant) L="EVERYONE GIANT";; *) L="COREE CREW";; esac
  i=$((i+1)); n=$(printf %03d $i)
  ffmpeg -loglevel error -y -i $v/video.mp4 -filter_complex "\
[0:v]split[a][b];[a]scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080,boxblur=30:3,eq=brightness=-0.15[bg];\
[b]scale=-2:1080[fg];[bg][fg]overlay=(W-w)/2:0,\
drawtext=fontfile=$F:text='$L':fontsize=58:fontcolor=yellow:borderw=6:bordercolor=black:x=(w-608)/4-tw/2:y=430,\
drawtext=fontfile=$F:text='#$i':fontsize=110:fontcolor=white:borderw=7:bordercolor=black:x=(w-608)/4-tw/2:y=520,\
drawtext=fontfile=$F:text='SUBSCRIBE':fontsize=70:fontcolor=white:borderw=6:bordercolor=red:x=w-(w-608)/4-tw/2:y=440,\
drawtext=fontfile=$F:text='FOR MORE!':fontsize=60:fontcolor=yellow:borderw=6:bordercolor=black:x=w-(w-608)/4-tw/2:y=540,fps=30,format=yuv420p[v]" \
   -map "[v]" -map 0:a -c:v libx264 -preset veryfast -crf 20 -c:a aac -ar 48000 -ac 2 -b:a 192k $W/$n.mp4
  echo "file '$W/$n.mp4'" >> $W/list.txt
done
ffmpeg -loglevel error -y -f concat -safe 0 -i $W/list.txt -c copy -movflags +faststart $OUT
echo "segments: $i"; ffprobe -v error -show_entries format=duration -of csv=p=0 $OUT
