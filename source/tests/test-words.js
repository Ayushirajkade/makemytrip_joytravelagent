/* what Joy makes of a sentence, without doing it (load after test-driver.js) */
window.R = t => { let a; try { const S = readStart(t), D = S ? null : startDo(t), B = (S || D) ? null : answerBtn(t); a = (D ? [D] : S ? readMsg(t) : B || readMsg(t)) || []; } catch (e){ a = [{id:'ERR ' + e.message}]; } return a.map(x => x.id).join('+') || '-'; };
window.RL = l => l.map(x => x + ' => ' + R(x)).join('\n');
window.WHO = l => l.map(x => { T.who = null; T.kidN = 0; const w = whoIn(x), k = T.kidN; return x + ' => ' + (w ? JSON.stringify([w.ad, w.sr, w.kid]) : 'null') + (k ? ' kid ' + k : '') + ' / ' + (startDo(x)?.id || '-'); }).join('\n');
window.S = () => '   -> ' + [T.cv, T.dest, T.who && [T.who.ad, T.who.sr, T.who.kid], 'pop-up ' + (document.querySelector('.modal h3,.modal h2,.side h2')?.innerText || '-'), PEND && PEND.view + ' ' + PEND.who].join(' ; ');
