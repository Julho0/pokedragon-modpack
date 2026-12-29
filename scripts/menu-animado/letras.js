// Logo desenhada letra a letra (não é fonte)
const LK='#1a2422';
const GLIFO={P:['M0,0 L80,-4 L102,18 L100,64 L80,84 L40,84 L42,122 L-2,120Z','M38,26 L62,25 L62,55 L39,56Z',104],
K:['M0,0 L40,-3 L39,38 L62,-4 L108,0 L76,56 L110,120 L64,124 L40,82 L40,121 L-2,120Z','',110],
E:['M0,0 L96,-5 L88,29 L39,30 L39,45 L78,43 L76,74 L39,75 L39,90 L98,88 L91,121 L-2,120Z','',98],
D:['M0,0 L74,-4 L104,26 L104,92 L76,122 L-2,120Z','M38,31 L58,30 L66,40 L66,80 L58,89 L38,89Z',108],
R:['M0,0 L80,-4 L102,18 L101,58 L84,74 L112,122 L66,122 L47,84 L40,84 L41,121 L-2,120Z','M38,26 L62,25 L62,54 L39,55Z',110],
A:['M34,0 L78,-3 L114,121 L70,122 L65,99 L45,99 L40,121 L-4,120Z','M55,38 L62,72 L48,72Z',112],
G:['M20,0 L98,-5 L91,30 L46,31 L38,40 L38,82 L46,90 L66,89 L66,77 L50,77 L50,49 L104,48 L104,102 L84,122 L20,121 L0,100 L0,20Z','',108],
N:['M0,0 L38,-3 L70,54 L69,0 L107,-2 L106,121 L70,122 L37,66 L37,121 L-2,120Z','',110],
O:['M22,0 L82,-4 L106,20 L106,98 L84,122 L22,121 L0,100 L0,20Z','',110]};
function letra(c,x,y,r,s,cor,luz,lado){
  const [d,h]=GLIFO[c],id='g'+x+y; let olho='';
  if(c==='O') olho=lado.olho?`<ellipse cx="53" cy="59" rx="30" ry="37" fill="#f6cf5c" stroke="${LK}" stroke-width="9"/><path d="M53,26 C66,44 66,74 53,92 C40,74 40,44 53,26Z" fill="${LK}"/><ellipse cx="47" cy="45" rx="6" ry="9" fill="#fff"/>`
    :`<ellipse cx="53" cy="59" rx="29" ry="36" fill="#f6cf5c" stroke="${LK}" stroke-width="9"/><ellipse cx="53" cy="59" rx="12" ry="18" fill="#7fa971"/>`;
  return {tras:`<g transform="translate(${x} ${y}) rotate(${r}) scale(${s})"><path d="${d}" transform="translate(0 15)" fill="${LK}" stroke="${LK}" stroke-width="30" stroke-linejoin="round"/><path d="${d}" fill="${LK}" stroke="${LK}" stroke-width="30" stroke-linejoin="round"/></g>`,
   frente:`<g transform="translate(${x} ${y}) rotate(${r}) scale(${s})"><path d="${d}" transform="translate(0 13)" fill="${lado.cor}" stroke="${lado.cor}" stroke-width="7" stroke-linejoin="round"/><path d="${d}" fill="${cor}" stroke="${LK}" stroke-width="7" stroke-linejoin="round"/>
   <clipPath id="${id}"><path d="${d}"/></clipPath><path clip-path="url(#${id})" d="M-10,-10 H130 V50 L100,58 L70,48 L36,60 L-10,50Z" fill="${luz}"/><path d="${d}" fill="none" stroke="${LK}" stroke-width="8" stroke-linejoin="round"/>
   ${h?`<path d="${h}" fill="${LK}" stroke="${LK}" stroke-width="5" stroke-linejoin="round"/>`:''}${olho}</g>`}}
function logo(){
  const L=[]; let x=150;
  [['P',34,-6],['O',16,-3],['K',14,3],['E',26,6]].forEach(([c,y,r])=>{L.push(letra(c,x,y,r,1.02,'#f3dcae','#fff5df',{cor:'#c99a5b',olho:1}));x+=GLIFO[c][2]*1.02+14});
  x=30;[['D',196,-6],['R',180,-4],['A',170,-1],['G',170,1],['O',178,4],['N',192,7]].forEach(([c,y,r])=>{L.push(letra(c,x,y,r,1.1,'#ee7426','#ff9d3f',{cor:'#a8431a'}));x+=GLIFO[c][2]*1.1+13});
  // orelhas do Rayzinho saindo de trás de POKE
  const or=(m)=>`<g transform="${m}" stroke="${LK}" stroke-width="13" stroke-linejoin="round"><path d="M0,30 C-24,0 -34,-14 -66,-34 C-96,-54 -112,-92 -126,-134 C-84,-116 -36,-104 -14,-74 C6,-46 22,-26 44,0Z" fill="#7fa971"/><path d="M0,30 C-24,0 -34,-14 -66,-34 C-80,-44 -90,-56 -98,-72 C-60,-52 -26,-36 22,16Z" fill="#48774a" stroke="none"/></g>`;
  const lanterna=(x,y,c)=>`<g transform="translate(${x} ${y})" stroke="${LK}" stroke-width="7" stroke-linejoin="round"><path d="M0,-60 V${c}" stroke-width="8"/><g transform="translate(0 ${c})"><path d="M0,66 V92" stroke="#ffb347" stroke-width="6"/><path d="M-20,0 H20 C40,14 40,52 20,66 H-20 C-40,52 -40,14 -20,0Z" fill="#e2604a"/><path d="M-6,3 C-18,20 -18,46 -6,63 H6 C18,46 18,20 6,3Z" fill="#ffd27a" stroke="none"/><path d="M-22,0 H22 M-22,66 H22" stroke="#f6cf5c" stroke-width="16"/><path d="M-24,-8 H24 V7 H-24Z M-24,59 H24 V74 H-24Z" fill="#f6cf5c" stroke-width="6"/></g></g>`;
  return lanterna(776,372,34)+or('translate(200 30) rotate(-14) scale(.74)')+or('translate(568 34) rotate(14) scale(-.74 .74)')+L.map(l=>l.tras).join('')+L.map(l=>l.frente).join('');
}
// folhinhas no canto da tábua
const ramo=(x,m)=>`<g transform="translate(${x} ${m>0?16:14}) scale(${m*.8} .8)" fill="#8dbb60" stroke="${LK}" stroke-width="7"><path d="M4,8 C-14,20 -40,14 -50,-2 C-32,-14 -8,-10 4,8Z" fill="#7fa971"/><path d="M4,8 C14,22 12,42 0,54 C-14,42 -14,22 4,8Z"/></g>`;
// tábua de madeira irregular; largura w, altura h
function tabua(x,y,w,h,txt,{cor='#a86d3c',luz='#c08650',som='#7c4a26',tinta='#fff5df',icone='',i=0,fs=44}={}){
  const j=[[0,4,-3,2],[3,0,2,-3],[-2,3,0,4],[4,-2,3,0],[0,3,4,-2]][i%5];
  const d=`M10,${j[0]} L${w*.38},${-3+j[1]} L${w-14},${j[2]} L${w},14 L${w-7},${h*.5} L${w-1},${h-13} L${w-12},${h+j[3]} L${w*.55},${h+3} L12,${h-j[1]} L0,${h-14} L6,${h*.46} L-2,14Z`,id='t'+i;
  return `<g transform="translate(${x} ${y})" stroke-linejoin="round" stroke-linecap="round"><path d="${d}" transform="translate(0 10)" fill="${LK}" stroke="${LK}" stroke-width="10"/><path d="${d}" fill="${cor}" stroke="${LK}" stroke-width="10"/>
  <clipPath id="${id}"><path d="${d}"/></clipPath><g clip-path="url(#${id})"><path d="M-10,-10 H${w+10} V${h*.13} H-10Z" fill="${luz}"/><path d="M-10,${h*.84} H${w+10} V${h+12} H-10Z" fill="${som}"/>
  <path d="M${w*.6},${h*.32} H${w*.84} M${w*.7},${h*.62} H${w*.93} M22,${h*.7} H${w*.1}" stroke="${som}" stroke-width="5" fill="none"/></g>
  <path d="${d}" fill="none" stroke="${LK}" stroke-width="8"/>
  ${[[22,h*.3],[w-24,h*.3]].map(([a,b])=>`<circle cx="${a}" cy="${b}" r="6.5" fill="#f6cf5c" stroke="${LK}" stroke-width="5"/>`).join('')}
  ${ramo(i%2?20:w-20,i%2?-1:1)}
  <g transform="translate(${h*.5+30} ${h*.49})">${icone}</g>
  <text x="${h+22}" y="${h*.5+fs*.35}" font-family="PoppinsB" word-spacing="10" font-size="${fs}" fill="${tinta}" stroke="${LK}" stroke-width="13" paint-order="stroke">${txt}</text></g>`}
const st=`stroke="${LK}" stroke-width="7"`;
const IC={play:`<path d="M-15,-23 L25,0 L-15,23Z" fill="#fff5df" ${st}/>`,
um:`<g fill="#fff5df" ${st}><path d="M-22,24 C-22,-2 22,-2 22,24Z"/><circle cy="-11" r="13"/></g>`,
op:`<g fill="#fff5df" ${st}><path d="M-6,-25 H6 L8,-16 L15,-20 L22,-12 L17,-6 L25,-4 V6 L17,8 L20,16 L12,22 L6,17 L5,25 H-6 L-8,17 L-15,20 L-22,12 L-17,6 L-25,4 V-6 L-17,-8 L-20,-15 L-12,-21 L-7,-17Z"/><circle r="7" fill="${LK}" stroke="none"/></g>`,
dc:`<g fill="#fff5df" ${st}><path d="M-25,-19 H25 V13 H0 L-13,25 V13 H-25Z"/></g><g fill="${LK}"><circle cx="-11" cy="-3" r="4"/><circle cy="-3" r="4"/><circle cx="11" cy="-3" r="4"/></g>`,
sair:`<path d="M-15,-15 L15,15 M15,-15 L-15,15" stroke="${LK}" stroke-width="20"/><path d="M-15,-15 L15,15 M15,-15 L-15,15" stroke="#fff5df" stroke-width="9"/>`};
function menu(){
  const corda=(x,a,b)=>`<path d="M${x},${a} V${b}" stroke="${LK}" stroke-width="17"/><path d="M${x},${a} V${b}" stroke="#e3bf83" stroke-width="7"/>`;
  return [170,630].map(x=>corda(x,380,880)).join('')+
  tabua(94,456,612,112,'Jogar',{cor:'#ee7426',luz:'#ff9d3f',som:'#b34c18',icone:IC.play,i:0,fs:58})+
  tabua(124,602,552,88,'Um jogador',{icone:IC.um,i:1})+tabua(114,722,572,88,'Opções',{icone:IC.op,i:2})+
  tabua(100,842,326,88,'Discord',{icone:IC.dc,i:3,fs:38})+tabua(446,842,254,88,'Sair',{icone:IC.sair,i:4,fs:38});
}
