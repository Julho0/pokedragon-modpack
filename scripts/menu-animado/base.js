const K='#16211d',G='#7ba766',GS='#4f7c48',GL='#93bd7c',Y='#f6cf5c',R='#e2604a',O='#f07a2b';
const TAU=Math.PI*2, sin=x=>Math.sin(x*TAU);
const f=n=>n.toFixed(1);
let uid=0;
// nuvem: círculos unidos, contorno por fora e sombra chapada embaixo
function nuvem(cs,{luz='#fff6e4',som='#f3d3b0',ol=7,dy=16,cor=K}={}){
  const id='c'+uid++, c=(e,dx=0,d=0,a='')=>cs.map(([x,y,r])=>`<circle cx="${f(x+dx)}" cy="${f(y+d)}" r="${f(r+e)}" ${a}/>`).join('');
  return `<clipPath id="${id}">${c(0)}</clipPath>${ol?`<g fill="${cor}">${c(ol)}</g>`:''}<g fill="${som}">${c(0)}</g><g clip-path="url(#${id})" fill="${luz}">${c(-3,-4,-dy)}</g>`;
}
// membro: traço grosso com contorno e sombra
function membro(d,w,o=8,sx=-4,sy=-10){
  const id='m'+uid++, p=(c,l,x='')=>`<path d="${d}" fill="none" stroke="${c}" stroke-width="${l}" stroke-linecap="round" stroke-linejoin="round" ${x}/>`;
  return p(K,w+2*o)+`<mask id="${id}" maskUnits="userSpaceOnUse" x="-500" y="-500" width="3000" height="3000">${p('#fff',w)}</mask>`+p(GS,w)+`<g mask="url(#${id})">${p(G,w,`transform="translate(${sx} ${sy})"`)}</g>`;
}
const anel=(x,y,rx,ry,r=0)=>`<g transform="translate(${f(x)} ${f(y)}) rotate(${f(r)})"><ellipse rx="${rx}" ry="${ry}" fill="${Y}" stroke="${K}" stroke-width="7"/><ellipse rx="${rx*.48}" ry="${ry*.54}" fill="${G}"/></g>`;
const pe=(x,y,r)=>`<g transform="translate(${x} ${y}) rotate(${f(r)})" stroke="${K}" stroke-width="8" stroke-linejoin="round" stroke-linecap="round">
<path d="M-34,-30 C-46,0 -44,30 -18,34 C-6,42 10,42 18,35 C32,42 48,38 52,28 C68,30 78,16 70,4 C62,-14 40,-30 24,-34 Z" fill="${G}"/>
<path d="M-38,10 C-36,28 -30,32 -18,32 C-6,40 10,40 18,33 C32,40 46,36 50,26 C60,28 70,20 69,10 C40,24 -10,22 -38,10Z" fill="${GS}" stroke="none"/>
<path d="M18,35 C14,26 16,18 22,13 M52,28 C46,20 46,12 50,6" fill="none"/></g>`;
function cauda(t){
  let x=575,y=520; const n=46,L=430,P=[];
  for(let i=0;i<=n;i++){const s=i/n;
    const a=(58-175*Math.pow(s,1.5)+ s*20*sin(t-s*.45))*Math.PI/180;
    P.push([x,y,a,s]); x+=Math.cos(a)*L/n; y+=Math.sin(a)*L/n;}
  const w=s=>50*Math.pow(1-s,.62)+2, lado=(k,e=0)=>P.map(([x,y,a,s])=>[x-Math.sin(a)*k*(w(s)+e),y+Math.cos(a)*k*(w(s)+e)]);
  const pts=a=>a.map(p=>p.map(f).join(',')).join(' ');
  const corpo=pts([...lado(-1),...lado(1).reverse()]), som=pts([...lado(.25),...lado(1).reverse()]);
  const em=s=>P[Math.round(s*n)], q=em(.74),g=q[2]*180/Math.PI, ww=w(.74);
  return `<g transform="translate(${f(q[0])} ${f(q[1])}) rotate(${f(g)})"><path d="M-30,${-ww+6} C-16,${-ww-24} 4,${-ww-40} 22,${-ww-42} C18,${-ww-20} 22,${-ww} 28,${-ww+10}Z" fill="${R}" stroke="${K}" stroke-width="8" stroke-linejoin="round"/></g>
  <polygon points="${corpo}" fill="${G}" stroke="${K}" stroke-width="16" stroke-linejoin="round"/><polygon points="${corpo}" fill="${G}"/><polygon points="${som}" fill="${GS}"/>`+
  [.3,.52,.7].map((s,i)=>{const p=em(s);return anel(p[0],p[1],[27,23,17][i],[20,17,12][i],p[2]*180/Math.PI)}).join('');
}
function olho(cx,ab){ // pálpebra: 0 fechado, 1 aberto
  const id='o'+uid++; const y=278+ab*125;
  if(ab>.97) return '';
  const yb=ab<.03?338:276+ab*108, c=ab<.03?22:-10;
  return `<g><clipPath id="${id}"><rect x="${cx-70}" y="250" width="140" height="${ab<.03?190:yb-250}"/></clipPath>
  <ellipse cx="${cx}" cy="324" rx="60" ry="76" fill="${G}" clip-path="url(#${id})"/>
  <path d="M${cx-46},${yb-(ab<.03?2:0)} Q${cx},${yb+c*1.7} ${cx+46},${yb-(ab<.03?2:0)}" fill="none" stroke="${K}" stroke-width="12" stroke-linecap="round"/></g>`;
}
const suave=(a,b,x)=>{x=Math.max(0,Math.min(1,(x-a)/(b-a)));return x*x*(3-2*x)};
function cabeca(t){
  const esp=suave(.56,.6,t)*(1-suave(.76,.8,t));   // uma espiada por volta
  const br=((t*1.0+.15)%1)*520-120;
  return `<image href="cabeca.png" width="678" height="528"/>
  <g transform="translate(-42 -10)">${olho(275,0)}${olho(487,esp)}
  <g transform="translate(381 226) rotate(-3)" stroke-linejoin="round">
   <path d="M-178,-14 L-150,-26 M178,-14 L150,-26" stroke="${K}" stroke-width="16" stroke-linecap="round"/>
   <clipPath id="lente"><path d="M-150,-34 C-110,-46 -50,-46 -14,-32 C-12,14 -34,44 -80,44 C-128,44 -148,12 -150,-34Z M150,-34 C110,-46 50,-46 14,-32 C12,14 34,44 80,44 C128,44 148,12 150,-34Z"/></clipPath>
   <path d="M-150,-34 C-110,-46 -50,-46 -14,-32 L14,-32 C50,-46 110,-46 150,-34 C148,12 128,44 80,44 C34,44 12,14 10,-8 L-10,-8 C-12,14 -34,44 -80,44 C-128,44 -148,12 -150,-34Z" fill="${O}" stroke="${K}" stroke-width="30"/>
   <path d="M-150,-34 C-110,-46 -50,-46 -14,-32 L14,-32 C50,-46 110,-46 150,-34 C148,12 128,44 80,44 C34,44 12,14 10,-8 L-10,-8 C-12,14 -34,44 -80,44 C-128,44 -148,12 -150,-34Z" fill="${O}" stroke="${O}" stroke-width="13"/>
   <g clip-path="url(#lente)"><rect x="-160" y="-50" width="320" height="100" fill="#24343a"/><rect x="-160" y="-50" width="320" height="42" fill="#35505a"/>
   <g fill="#fff" opacity=".75"><path d="M${f(br-160)},60 l50,-120 h26 l-50,120z M${f(br-116)},60 l50,-120 h11 l-50,120z"/></g></g>
  </g></g>`;
}
function mascote(t){
  const r=sin(t*2), fo=sin(t*2+.2);   // respira duas vezes por volta
  const by=-3*r, F=8*fo;
  const copo=`<g transform="translate(560 ${f(372+by*1.6)}) rotate(8)" stroke="${K}" stroke-width="8" stroke-linejoin="round" stroke-linecap="round">
   <path d="M14,-40 L34,-122 L66,-132" fill="none" stroke-width="22"/><path d="M14,-40 L34,-122 L66,-132" fill="none" stroke="${R}" stroke-width="9"/>
   <path d="M-34,-52 L-8,-104" /><path d="M-64,-92 C-52,-134 0,-152 36,-122 C22,-122 14,-116 8,-108 C-2,-116 -14,-114 -24,-104 C-36,-108 -52,-104 -64,-92Z" fill="${O}"/><path d="M-24,-104 C-22,-118 -14,-132 -8,-139" fill="none" stroke-width="6"/>
   <path d="M-58,-42 C-62,20 -36,52 0,52 C36,52 62,20 58,-42Z" fill="#8a5a34"/><path d="M-54,4 C-46,38 -26,49 0,49 C28,49 48,34 55,0 C30,24 -26,26 -54,4Z" fill="#69401f" stroke="none"/>
   <ellipse cy="-42" rx="58" ry="17" fill="#fff6e4"/><ellipse cy="-40" rx="42" ry="9" fill="#ffd27a" stroke="none"/></g>`;
  return `<g transform="translate(330 430) scale(.86 .95) translate(-330 -430)">
  ${membro('M360,440 C260,505 85,490 55,405 C45,350 110,305 210,310',62)}
  ${cauda(t)}
  ${membro(`M650,440 C690,380 730,318 768,322 C808,330 822,420 838,520`,70)}
  ${pe(860,530,0)}
  <g transform="translate(0 ${f(by*.5)})">
   <path id="tor" d="M318,430 C330,345 440,${f(300+by*2.4)} 545,${f(322+by*2.4)} C650,345 716,400 712,470 C708,548 620,576 515,568 C400,562 312,520 318,430Z" fill="${GS}" stroke="${K}" stroke-width="9"/>
   <path d="M325,425 C338,350 442,${f(305+by*2.4)} 543,${f(327+by*2.4)} C640,347 700,392 706,452 C660,520 560,540 470,524 C390,512 330,480 325,425Z" fill="${G}"/>
   <g fill="none" stroke="${K}" stroke-width="7" stroke-linecap="round">
    <path d="M400,${f(334+by*2)} C500,${f(326+by*2)} 610,${f(358+by*2)} 680,428"/><path d="M372,500 C450,548 560,552 640,520"/>
    <path d="M470,${f(330+by*2)} C510,400 496,480 462,528"/><path d="M548,${f(344+by*2)} C590,410 582,490 546,541"/><path d="M620,${f(378+by*1.5)} C656,430 650,490 622,526"/></g>
  </g>
  <g transform="rotate(${f(F)} 770 372)">
   ${membro('M770,372 C810,362 850,338 886,300',62,8,-6,-9)}
   ${pe(912,262,-74)}
  </g>
  ${membro('M640,500 C660,440 705,392 772,372',92)}
  ${anel(664,470,27,36,28)}
  ${copo}
  ${membro(`M424,446 C450,520 520,520 ${566},${f(428+by*1.4)}`,54)}
  <g transform="translate(572 ${f(398+by*1.4)}) rotate(-6)" fill="${G}" stroke="${K}" stroke-width="7"><rect x="-38" y="-24" width="66" height="25" rx="12.5"/><rect x="-42" y="-3" width="72" height="26" rx="13"/><rect x="-38" y="19" width="62" height="24" rx="12"/><path d="M-34,-18 C-52,0 -50,30 -30,40 L-20,34 L-20,-14Z" stroke="none"/></g>
  </g><g transform="translate(292 ${f(244+by*.9)}) rotate(${f(-13+1.4*sin(t+.1))}) scale(.79) translate(-339 -320)">${cabeca(t)}</g>`;
}
function zzz(t){return [0,1,2].map(i=>{const p=(t+i/3)%1,e=Math.min(1,p*5)*(1-suave(.7,1,p));
  return `<text x="${f(560+p*110+14*sin(p*1.5))}" y="${f(170-p*190)}" font-family="Poppins,Arial Black" font-weight="800" font-size="${f(40+p*44)}" fill="#fff6e4" stroke="${K}" stroke-width="9" paint-order="stroke" stroke-linejoin="round" opacity="${e.toFixed(2)}" transform="rotate(${f(10*sin(p))} 600 80)">z</text>`}).join('')}
function ilha(t){
  const telha=(y,w,h)=>`<path d="M${-w-22},${y-6} C${-w},${y-4} ${-w*.7},${y-h+8} ${-w*.52},${y-h} L${w*.52},${y-h} C${w*.7},${y-h+8} ${w},${y-4} ${w+22},${y-6} C${w+8},${y+14} ${w-10},${y+14} ${w-20},${y+12} L${-w+20},${y+12} C${-w+10},${y+14} ${-w-8},${y+14} ${-w-22},${y-6}Z" fill="${O}"/><path d="M${-w-8},${y+4} L${w+8},${y+4} L${w-18},${y+11} L${-w+18},${y+11}Z" fill="#b9501a" stroke="none"/>`;
  const and=(y,w,h)=>`<rect x="${-w}" y="${y}" width="${2*w}" height="${h}" fill="#fbe6c4"/><rect x="${w*.35}" y="${y}" width="${w*.65}" height="${h}" fill="#e8c496" stroke="none"/><rect x="${-w*.28}" y="${y+h*.3}" width="${w*.56}" height="${h*.7}" rx="6" fill="#7a3f22"/>`;
  const ag=(t*3)%1;
  return `<g stroke="${K}" stroke-width="6" stroke-linejoin="round" stroke-linecap="round">
  <path d="M-190,0 C-170,50 -120,62 -100,110 C-70,130 -58,190 -20,206 C10,190 14,140 60,120 C80,76 160,60 186,0Z" fill="#b98a62"/>
  <path d="M-20,203 C8,186 14,140 58,118 C78,74 158,58 183,2 L60,2 C40,70 -10,110 -20,203Z" fill="#8f6442" stroke="none"/>
  <path d="M-110,40 l26,14 M-70,92 l24,8 M20,60 l28,-10" fill="none"/>
  <path d="M-204,2 C-206,-22 -170,-26 -150,-22 C-60,-36 80,-36 150,-22 C180,-26 206,-20 200,4 C186,26 160,10 146,24 C124,40 104,12 84,24 C60,44 34,16 10,26 C-14,46 -44,16 -66,28 C-92,44 -112,14 -136,24 C-160,34 -196,22 -204,2Z" fill="#8dbb60"/>
  <path d="M118,-14 L118,40 C118,110 122,150 118,${f(196)} C136,204 150,204 160,196 C156,150 160,110 158,40 L158,-14Z" fill="#8fd9e0"/>
  <g stroke="#fff" stroke-width="5">${[0,1,2,3].map(i=>{const y=((i/4+ag/4)%1)*170;return `<path d="M${130+(i%2)*14},${f(y)} v22"/>`}).join('')}</g>
  ${nuvem([[118,204,20],[140,212,24],[164,204,18]],{ol:5,dy:7})}
  <g transform="translate(-30 -28)">${and(-58,58,58)}${telha(-58,84,34)}${and(-140,42,48)}${telha(-140,64,30)}${and(-212,28,42)}${telha(-212,48,34)}<path d="M0,-246 V-282" stroke-width="9"/><circle cy="-284" r="9" fill="${Y}"/>
   ${[[-92,-46],[92,-46]].map(([x,y],i)=>`<g transform="translate(${x} ${y}) rotate(${f(7*sin(t+i*.4))})"><path d="M0,0 V12"/><rect x="-11" y="12" width="22" height="26" rx="8" fill="${R}"/><path d="M-5,25 H5" stroke="${Y}"/></g>`).join('')}</g>
  <g transform="translate(-140 -24)"><path d="M0,0 V-40" stroke-width="16"/><path d="M0,0 V-40" stroke="#8a5a34" stroke-width="6"/><path d="M-34,-34 C-52,-60 -30,-84 -14,-84 C-6,-112 34,-104 32,-78 C54,-70 48,-34 26,-34Z" fill="#5f9150"/></g></g>`;
}
function balao(){return `<g stroke="${K}" stroke-width="7" stroke-linejoin="round"><path d="M-34,76 L-22,122 M34,76 L22,122" fill="none"/>
 <path d="M0,-110 C74,-110 104,-52 92,0 C82,40 48,62 38,84 L-38,84 C-48,62 -82,40 -92,0 C-104,-52 -74,-110 0,-110Z" fill="#fff6e4"/>
 <path d="M0,-110 C-44,-104 -60,-50 -54,0 C-48,42 -26,64 -20,84 L20,84 C26,64 48,42 54,0 C60,-50 44,-104 0,-110Z" fill="${O}"/><path d="M0,-110 C-18,-80 -20,-30 -18,0 C-16,42 -8,64 -7,84 L7,84 C8,64 16,42 18,0 C20,-30 18,-80 0,-110Z" fill="#fff6e4"/>
 <path d="M60,-86 C100,-50 104,0 80,28 C62,52 46,66 38,84 L24,84 C36,50 78,20 60,-86Z" fill="${K}" opacity=".14" stroke="none"/>
 <rect x="-26" y="120" width="52" height="38" rx="8" fill="#a8703f"/><path d="M-26,132 H26" /></g>`}
const passaro=(x,y,s,p)=>{const a=14*sin(p);return `<path transform="translate(${f(x)} ${f(y)}) scale(${s})" d="M-34,${f(-a)} Q-16,${f(-16-a*.4)} 0,4 Q16,${f(-16-a*.4)} 34,${f(-a)}" fill="none" stroke="${K}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>`};
function folha(t,x,y,i){const p=(t+i*.37)%1,e=Math.min(1,p*6)*(1-suave(.8,1,p));return `<g transform="translate(${f(x+p*150+26*sin(p*2))} ${f(y+p*150)}) rotate(${f(p*300+i*70)})" opacity="${e.toFixed(2)}"><path d="M-18,0 C-8,-14 10,-14 20,0 C10,12 -8,12 -18,0Z" fill="${i%2?O:'#8dbb60'}" stroke="${K}" stroke-width="5"/></g>`}
const BASE=[[-60,640,92],[40,600,88],[60,680,110],[190,590,70],[200,690,120],[330,640,110],[360,720,110],[500,650,112],[520,740,104],[660,640,104],[690,720,110],[820,640,92],[840,710,104],[950,650,84],[1030,690,66]];
function cena(t){uid=0;
 const b=(a,p=0)=>f(a*sin(t+p));
 return `<rect width="1920" height="1080" fill="#ffc47e"/>
 <g transform="translate(1085 520)"><circle r="640" fill="#ffcf90"/><circle r="500" fill="#ffdba4"/><circle r="372" fill="#ffe9bd"/><circle r="262" fill="#fff4d2"/></g>
 <g transform="translate(${b(10)} 0)">${nuvem([[60,250,60],[140,220,84],[240,240,70],[320,262,46]],{ol:0,luz:'#ffe2b6',som:'#ffd29a'})}${nuvem([[1180,120,44],[1250,96,62],[1330,112,50],[1390,130,32]],{ol:0,luz:'#ffeecb',som:'#ffdca6'})}</g>
 <g transform="translate(${b(-12,.3)} 0)">${nuvem([[700,440,46],[770,410,64],[850,440,50]],{ol:0,luz:'#fff0cf',som:'#ffdca6'})}${nuvem([[1500,560,60],[1590,520,84],[1700,540,96],[1810,520,80],[1900,560,70]],{ol:0,luz:'#ffe6bd',som:'#ffd29a'})}</g>
 <g transform="translate(0 ${b(8,.15)})"><g transform="translate(1665 ${NEWS?222:380}) scale(${NEWS?.62:1})">${ilha(t)}</g></g>
 <g transform="translate(790 ${f(150+10*sin(t+.5))}) rotate(${b(3,.2)}) scale(.78)">${balao()}</g>
 ${passaro(1085+14*sin(t),150+8*sin(t+.3),.9,t*4)}${passaro(1165+14*sin(t+.1),196+8*sin(t+.4),.66,t*4+.4)}${passaro(1020+12*sin(t+.2),215+8*sin(t+.5),.55,t*4+.7)}
 ${nuvem([[-20,1000,130],[150,1040,120],[320,1010,140],[520,1050,130],[700,1030,120],[1500,1040,130],[1690,1000,150],[1860,1020,140],[1980,990,120]],{ol:0,luz:'#ffeccb',som:'#ffd6a0'})}
 <g transform="translate(716 ${f(268+9*sin(t))}) scale(.78)">${nuvem(BASE,{ol:9,dy:26})}<g transform="translate(20 0)">${mascote(t)}</g>
  ${nuvem([[-40,740,76],[60,772,84],[180,770,80],[300,784,78]],{ol:9,dy:20})}${nuvem([[860,772,76],[960,754,78],[1040,770,56]],{ol:9,dy:20})}${zzz(t)}</g>
 <g transform="translate(0 ${b(6,.6)})">${nuvem([[-40,1090,120],[110,1120,110],[260,1110,120],[430,1140,110],[600,1130,90]],{ol:8,dy:24})}${nuvem([[1330,1140,90],[1470,1120,110],[1630,1110,130],[1790,1100,120],[1930,1080,130]],{ol:8,dy:24})}</g>
 ${folha(t,1240,60,0)}${folha(t,1290,250,1)}${folha(t,1180,820,2)}`;
}
