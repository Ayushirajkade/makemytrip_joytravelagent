/* shortlists narrow on the page: load in the page, then await SHORT('stay') or SHORT('plan') */
window.SHLOAD = async () => { for (const f of ['source-v18/test-driver','source-v18/test-words','source-v19/test-voice19','source-v19/test-overlap','source-v19/test-ask20','source-v19/test-turns']) (0,eval)(await (await fetch(f+'.js?'+Date.now())).text()); begin('A trip for 6 including a child of 2 years old and my parents, Pune to Goa and back to Pune by flight, under 1.8 lakh'); await sl(6500); };
window.SH = () => T.cv === 'stay' ? `${[...T.sam]} | ${top39()?.ks || 'no shortlist'} | page ${stKs()} | ${PAX} people` : `${T.pfil} | ${pk22()?.ks || 'no shortlist'} | page ${[...$$('#pgrid [data-hv]')].slice(0, 6).map(x => x.dataset.hv)} | ${PAX} people`;
window.SHORT = async l => { const o = []; for (const q of l){ if (q === '--'){ document.querySelector('.modal .x,.side .x')?.click(); T.sam = new Set(); T.top3 = T.sband = T.sask = T.pk3 = null; T.sfil = T.pfil = 'all'; renderCV(); o.push(''); continue; } const f = ask20(q); heard(q); await sl(3600); o.push(`${q} [${f?.fn || (f ? 'yes' : 'old')}] => ${SH()}`); } return o.concat(JSON.stringify(EE.concat(EE20))).join('\n'); };
/* who is travelling, from one sentence */
window.WHO2 = () => T.who ? `${T.who.ad}ad ${T.who.sr}sr kids[${T.who.kid}] = ${PAX}` : 'none';
window.WSET = l => l.map(q => { const w = whoIn(q); return `${q} => ${w ? w.big ? 'big ' + w.big : `${w.ad}ad ${w.sr}sr [${w.kid}]` : null}`; }).join('\n');
/* the blue box: set a day, then speak */
window.NT = () => document.querySelector('.nt22')?.innerText.replace(/\s+/g, ' ') || '(no box)';
window.DD = () => `D${T.day + 1} ${T.plan[T.day].stops.map(x => (x.k || '~') + ' ' + x.time)} ${dayDrive(T.day).tot}min | ${NT()}`;
window.K = []; window.say1 = async (q, w = 5500) => { heard(q); await sl(w); K.push(`"${q}" ${DD()}`); };
window.DAY4 = async (l, mv) => { T.hush = 1; ksOf(3).map(x => x.k).forEach(k => removeStop(k)); l.forEach(k => addPlace(k, 3)); T.day = 3; const ix = k => T.plan[3].stops.findIndex(x => x.k === k); if (mv) moveStop(ix(mv[0]), ix(mv[1]), 3); T.hush = 0; T.nudge = null; changed(); await sl(400); K.push(DD()); };
