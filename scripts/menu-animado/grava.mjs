// node grava.mjs <consulta> <saída> t1,t2,...   |  node grava.mjs <consulta> <pasta> N
import {spawn} from 'node:child_process';import fs from 'node:fs';import path from 'node:path';import {pathToFileURL} from 'node:url';
const [,,pag,saida,ts,transp]=process.argv;const lista=ts.includes('.')||ts.includes(',')?ts.split(',').map(Number):Array.from({length:+ts},(_,i)=>i/+ts);
const perfil=fs.mkdtempSync(path.join(process.cwd(),'perfil-'));
const p=spawn('C:/Program Files/Google/Chrome/Application/chrome.exe',['--headless=new','--remote-debugging-port=9377','--user-data-dir='+perfil,'--allow-file-access-from-files','--hide-scrollbars','--window-size=1920,1080','about:blank'],{stdio:'ignore'});
let alvo;for(let i=0;i<50&&!alvo;i++){await new Promise(r=>setTimeout(r,200));try{alvo=(await (await fetch('http://127.0.0.1:9377/json')).json()).find(x=>x.type==='page')}catch{}}
const ws=new WebSocket(alvo.webSocketDebuggerUrl);await new Promise(r=>ws.onopen=r);let n=0;const esp={};
ws.onmessage=e=>{const m=JSON.parse(e.data);if(esp[m.id]){esp[m.id](m);delete esp[m.id]}else if(m.method==='Runtime.exceptionThrown')console.log('ERRO',JSON.stringify(m.params.exceptionDetails).slice(0,400))};
const cmd=(method,params={})=>new Promise(r=>{esp[++n]=r;ws.send(JSON.stringify({id:n,method,params}))});
await cmd('Runtime.enable');await cmd('Emulation.setDeviceMetricsOverride',{width:1920,height:1080,deviceScaleFactor:1,mobile:false});
if(transp)await cmd('Emulation.setDefaultBackgroundColorOverride',{color:{r:0,g:0,b:0,a:0}});await cmd('Page.navigate',{url:pathToFileURL(path.resolve(pag.split('?')[0])).href+'?parado&'+(pag.split('?')[1]||'')});await new Promise(r=>setTimeout(r,1500));
fs.mkdirSync(saida,{recursive:true});
for(const [i,t] of lista.entries()){await cmd('Runtime.evaluate',{expression:`quadro(${t});Promise.all([...document.querySelectorAll('image,img')].map(i=>i.decode?i.decode().catch(()=>0):0)).then(()=>new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r))))`,awaitPromise:true});
 const r=await cmd('Page.captureScreenshot',{format:'png'});fs.writeFileSync(path.join(saida,String(i).padStart(3,'0')+'.png'),Buffer.from(r.result.data,'base64'))}
await cmd('Browser.close').catch(()=>{});ws.close();setTimeout(()=>{fs.rmSync(perfil,{recursive:true,force:true,maxRetries:5});process.exit()},1500);
