#!/bin/bash
# "EVERYONE X VS EVERYONE Y" Short: ikki party videosini yonma-yon qo'yadi.
# bash scripts/vs_short.sh <partyA.mp4> <partyB.mp4> <NAME_A> <NAME_B> <out.mp4>
set -e
D=$(cd "$(dirname "$0")" && pwd); F=${FONT:-$D/../assets/fonts/LuckiestGuy-Regular.ttf}
A=$1; B=$2; NA=$3; NB=$4; OUT=$5; T=${VS_SECONDS:-9}
ffmpeg -loglevel error -y -t $T -i "$A" -t $T -i "$B" -filter_complex "[0:v]scale=540:960[a];[1:v]scale=540:960[b];[a][b]hstack[ab];color=c=0x14102A:s=1080x1920:d=$T[bg];[bg][ab]overlay=0:520[v0];[v0]drawtext=fontfile=$F:text='EVERYONE $NA':fontsize=78:fontcolor=white:borderw=7:bordercolor=black:x=(w-tw)/2:y=170,drawtext=fontfile=$F:text='VS':fontsize=120:fontcolor=yellow:borderw=9:bordercolor=red:x=(w-tw)/2:y=270,drawtext=fontfile=$F:text='EVERYONE $NB':fontsize=78:fontcolor=white:borderw=7:bordercolor=black:x=(w-tw)/2:y=400,drawtext=fontfile=$F:text='WHICH IS BETTER? COMMENT!':fontsize=62:fontcolor=yellow:borderw=6:bordercolor=black:x=(w-tw)/2:y=1560,drawtext=fontfile=$F:text='SUBSCRIBE FOR MORE!':fontsize=54:fontcolor=white:borderw=5:bordercolor=red:x=(w-tw)/2:y=1680:enable='gte(t,6)',drawbox=x=538:y=520:w=4:h=960:color=white@0.9:t=fill[v]" -map "[v]" -map 0:a -c:v libx264 -preset fast -crf 20 -pix_fmt yuv420p -c:a aac -shortest "$OUT"
echo "VS $OUT"
