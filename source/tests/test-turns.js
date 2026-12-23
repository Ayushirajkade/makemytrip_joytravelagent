/* a pretend speaker and microphone in one room: what Joy says is fed back to the mic, misheard in places. Load after source-v18/test-driver.js */
window.SPK = {now:null, q:[], log:[], echo:0, stuck:0};
(() => {
  const S = speechSynthesis, bad = ['choose', 'book', 'yes', 'cheaper', 'next'];
  const wrong = t => t.toLowerCase().replace(/[^a-z0-9 ]/g, '').split(' ').map((w, i) => i % 2 ? w : bad[i % 5]).join(' ');
  const leak = t => { if (HF.on && window.MR){ SPK.echo++; SAY(wrong(t)); } };
  Object.defineProperty(S, 'speaking', {configurable:true, get:() => !!SPK.now});
  Object.defineProperty(S, 'pending', {configurable:true, get:() => SPK.q.length > 0});
  const step = () => {
    if (SPK.now || !SPK.q.length) return;
    const u = SPK.now = SPK.q.shift(), ms = 300 + u.text.length * 25; SPK.log.push(u.text); u.dispatchEvent(new Event('start'));
    setTimeout(() => SPK.now === u && leak(u.text), ms * .6);
    if (SPK.stuck) return;
    setTimeout(() => { if (SPK.now !== u) return; SPK.now = null; u.dispatchEvent(new Event('end')); setTimeout(() => leak(u.text), 250); step(); }, ms);
  };
  S.speak = u => { SPK.q.push(u); setTimeout(step, 30); };
  S.cancel = () => { SPK.q = []; SPK.now = null; };
})();
/* what actually went in as the traveller's words */
window.MINE = []; hfSay = (old => t => { MINE.push(t); return old(t); })(hfSay);
window.quietJoy = async (ms = 25000) => { const t0 = Date.now(); await sl(400); while ((window.TKon() || !HF.rec) && Date.now() - t0 < ms) await sl(60); return ((Date.now() - t0) / 1000).toFixed(1); };
window.TKon = () => { try { return !!TK.on; } catch (e){ return !!SPK.now || SPK.q.length > 0; } };
/* a pretend microphone line: counts how often permission would be asked, and how each listening round started */
window.MIC = {asks:0, held:0, plain:0};
navigator.mediaDevices.getUserMedia = async () => { MIC.asks++; await sl(200); const t = {readyState:'live', stop(){ this.readyState = 'ended'; }}; return {getAudioTracks:() => [t]}; };
SpeechRecognition.prototype.start = (old => function(t){ t ? MIC.held++ : MIC.plain++; old.call(this); setTimeout(() => this.onstart && this.onstart(), 30); })(SpeechRecognition.prototype.start);
