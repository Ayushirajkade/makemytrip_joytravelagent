window.sl=ms=>new Promise(r=>setTimeout(r,ms)); window.EE=[]; addEventListener('error',e=>EE.push(e.message)); addEventListener('unhandledrejection',e=>EE.push('R:'+(e.reason&&e.reason.message||e.reason)));
window.SpeechRecognition=window.webkitSpeechRecognition=class{constructor(){this.results=[]} start(){window.MR=this;} stop(){this.onend&&this.onend()} abort(){} };
window.SAY=async(t)=>{const r=MR,i=r.results.length; r.results[i]=Object.assign([{transcript:t}],{isFinal:true}); r.onresult({results:r.results});};
window.jact=()=>document.body.classList.contains('jact');
window.idle=async(ms=30000)=>{const t0=Date.now(); await sl(1000); while((HF.busy||HF.q.length||jact())&&Date.now()-t0<ms) await sl(100); await sl(150);};
window.st0=()=>T.cv+(T.cv==='plan'?'/'+T.pmode+' D'+(T.day+1)+' '+(T.plan?T.plan.map(d=>d.stops.map(x=>x.k?x.k.slice(0,5):x.rest?'~':'^').join(' ')).join(' | '):[...T.picks].join(',')):'');
window.V=async t=>{const n=$$('#feed .row.j').length,t0=Date.now(); await SAY(t); await idle(); return `${t} [${((Date.now()-t0-150)/1000).toFixed(1)}s] => ${st0()} :: `+[...$$('#feed .row.j')].slice(n).map(x=>x.innerText.replace(/\s+/g,' ').slice(0,130)).join(' || ')};
window.VS=async l=>{const o=[]; for(const t of l) o.push(await V(t)); return o.join('\n')+'\n'+JSON.stringify(EE)};
window.go2=async(step,mode)=>{const t0=Date.now(); while(!(T.cv===step&&(!mode||T.pmode===mode))&&Date.now()-t0<36000){await sl(250); if(T.cv===step&&(!mode||T.pmode===mode))break; if(PEND&&PEND.res) try{PEND.res(0)}catch(e){}}; await sl(1200)};
