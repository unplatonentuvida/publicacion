# código entrada salida y pequeño(1/0)
c=$1; in=$2; out=$3; y=$4; p=$5
vf="drawtext=fontfile=/tmp/fb/EBG.ttf:text='$c':fontsize=58:fontcolor=0xE0B050:x=976-tw:y=$y:enable='lt(t,1)'"
[ "$p" = 1 ] && vf="$vf,drawtext=fontfile=/tmp/fb/EBG.ttf:text='$c':fontsize=30:fontcolor=white:alpha='if(lt(t,3),0,min(0.5,(t-3)))':x=w-tw-44:y=120"
ffmpeg -nostdin -v error -y -threads 2 -i src/$in -vf "$vf" -c:v libx264 -crf 18 -preset fast -pix_fmt yuv420p -c:a copy -movflags +faststart out/$out.mp4
