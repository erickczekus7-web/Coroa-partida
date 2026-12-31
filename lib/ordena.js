// Trabalha em segundo plano: põe os triângulos de um bloco do cenário na ordem da frente para o fundo (a câmera nunca gira).
// Recebe cópias; devolve o índice já ordenado e a ordem dos grupos. O jogo só troca a lista, sem conta pesada na hora de andar.
onmessage=e=>{const{id,I,P,st,of,c,gr}=e.data;try{const n=Math.ceil(I.length/gr),pr=new Float32Array(n),pa=gr>6?9:1,[a,b,d]=c;
for(let q=0;q<n;q++){let f=0,k=0;for(let v=q*gr,z=Math.min(I.length,v+gr);v<z;v+=pa){const i=I[v]*st+of;f+=a*P[i]+b*P[i+1]+d*P[i+2];k++}pr[q]=f/k}
const or=new Uint32Array(n);for(let q=0;q<n;q++)or[q]=q;or.sort((u,v)=>pr[u]-pr[v]);const S=new I.constructor(I.length);let o=0;for(let k=0;k<n;k++){const u=or[k]*gr,z=Math.min(I.length,u+gr);for(let v=u;v<z;v++)S[o++]=I[v]}
postMessage({id,S,or},[S.buffer,or.buffer])}catch(x){postMessage({id})}};
