cp -n 000_esqueleto.glb orig.glb
g(){ python3 esculpe.py $1$2.glb $3 $4 $5 $6 $7 | tail -1 | cut -c1-100; }
f(){ g $1 _m .0140 1024 3200 2.45 $2 & g $1 _l .0185 1024 1100 3.5 $2 & wait; g $1 _b .0235 512 500 4.8 $2 & [ -z "$SOBATALHA" ] && g $1 "" .0076 2048 18000 1.25 $2; wait; }

L="${*:-000 002 005 006 007 008 001 003 004 009 010}"; declare -A N=([000]=solvexa [001]=verdanta [002]=solvarion [003]=florantia [004]=brotelha [005]=faiscote [006]=aurelion [007]=brasara [008]=kyubara [009]=vespero [010]=umbrix [011]=noctivar [012]=zorbin [013]=zefirin [014]=aerolin [015]=nerebin [016]=marelis [017]=gorbin [018]=gorath [019]=velbin [020]=umbralis [021]=florbin [022]=silvaris [023]=calangui [024]=calanguix [025]=albadrag [026]=lumenbra [027]=almalux [028]=tubalin [029]=tubaris [030]=carangui [031]=carangax [032]=pirolin [033]=pirotek [034]=mogulao [035]=lumbraxa [036]=veldrava [037]=voltixa [038]=tormantis [039]=zenkron [040]=aurelius [041]=pedrin [042]=rochelon [043]=sanctelon [044]=verdexa [045]=nebulor [046]=glacin [047]=glacior [048]=yetarion)
for i in $L; do f $i ${N[$i]}; done
