cp -n 000_esqueleto.glb orig.glb
g(){ python3 esculpe.py $1$2.glb $3 $4 $5 $6 $7 | tail -1 | cut -c1-40; }
f(){ g $1 _m .0112 1024 6000 1.95 $2 & g $1 _l .0155 1024 1700 3.0 $2 & wait; g $1 "" .0072 2048 30000 1.05 $2 & g $1 _b .021 512 750 4.0 $2 & wait; }
f 000 solvexa; f 002 solvarion; f 005 faiscote; f 006 aurelion; f 007 brasara; f 008 kyubara
