# bash novos.sh numero programa   -> as quatro versões (completa, Alta, Média, Baixa) em novo/
cd /home/claude/gera; mkdir -p novo
for v in "_b .0092 13500 640" "_l .0076 21000 1024" "_m .0063 32000 1536" "x .0052 88000 2048";do set -- $v $1 $2;python3 $6.py novo/$5$([ $1 = x ]||echo $1).glb $2 $3 $4 2>&1 | tail -1;set -- $5 $6;done;echo PRONTO $1
