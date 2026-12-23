/* =====================================================================
   A whole group in one sentence, and the filters that say who a list is for
   ===================================================================== */
const N23 = '(\\d{1,2}|one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|a|an|to|too)';
/* “add two senior citizens, three adults and one 4-year-old child” → who, and whether it is the whole group */
function group23(t){ let s = ageN(t).replace(/\b(senior citi[sz]ens?|elderly (people|persons?)|older (people|adults?)|old (people|persons?))\b/g, 'seniors').replace(/\b(for|fore) (?=year)/g, '4 ').replace(/\b(to|too) (?=years? old)/g, '2 ').replace(new RegExp(`\\b${YR} years?(?: olds?)?\\b`, 'g'), (_, n) => `${nV(n)} year old`); if (/\b(rooms?|seats?|beds?)\b/.test(s) || /^(what|which|how|is|are|do|does|why|where)\b/.test(s)) return null;
  if (/\b(places?|stays?|hotels?|villas?|resorts?|plans?|itinerary|days|flights?|beach(es)?|suit\w*|best|good for|easy for|friendly|show|suggest\w*|recommend\w*)\b/.test(s) && !/\badults?\b|\btravell?ers?\b/.test(s)) return null;
  const kid = [], g = {}, num = x => /^(to|too)$/.test(x) ? 2 : nV(x), eat = (rx, f) => { s = s.replace(rx, (...m) => { f(m); return ' , '; }); };
  eat(new RegExp(`\\b(?:${N23} )?(\\d{1,2}) year old(?:s)?(?: (${KIDW}|children|kids|boys?|girls?|sons?|daughters?))?\\b`, 'g'), m => { const a = +m[2]; if (a > 17) return; g.kid = 1; for (let i = 0, n = m[1] ? num(m[1]) : 1; i < n && i < 9; i++) kid.push(a); });
  eat(new RegExp(`\\b${N23} (?:small |little |young |more |extra |other )*(?:${KIDW}|kids|children|boys|girls|sons|daughters)\\b`, 'g'), m => { g.kid = 1; for (let i = 0, n = num(m[1]); i < n && i < 9; i++) kid.push(null); });
  if (kid.includes(null)) s = s.replace(/^(.*?)\b(?:aged?|ages|of) ((?:\d{1,2}|one|two|three|four|five|six|seven|eight|nine|ten)(?:(?: ?, ?| and | ?, ?and )(?:\d{1,2}|one|two|three|four|five|six|seven|eight|nine|ten))*)\b(?! ?(?:adults?|seniors?|people))/, (m, a, l) => { l.split(/ ?, ?and | ?, ?| and /).forEach(x => { const i = kid.indexOf(null); if (i >= 0 && nV(x) < 18) kid[i] = nV(x); }); return a; });
  let sr = 0, ad = 0; eat(new RegExp(`\\b${N23} (?:more |extra |other )*(?:seniors?|elders?|grandparents)\\b`, 'g'), m => { g.sr = 1; sr += num(m[1]); }); const par = /\b(my|our|both|the) parents\b/.test(s); if (par){ g.sr = 1; sr += 2; }
  eat(new RegExp(`\\b${N23} (?:more |extra |other )*adults?\\b`, 'g'), m => { g.ad = 1; ad += num(m[1]); }); if (Object.keys(g).length < 2) return null; if (ad && /\b(and|with|plus) me\b|\bme (and|with|plus)\b/.test(s)) ad++;
  return {ad, sr, kid, g, par, low:ageN(t)}; }
const parse23 = parseWho;
function set23(t){ const x = group23(t); if (!x) return null; const o = T.who, minus = /\b(remove|minus|without|not coming|isnt coming|arent coming|cant come|less|fewer|take (out|off)|drop)\b/.test(x.low), more = /\b(more|extra|another|also|as well|too)\b/.test(x.low.replace(/\btoo (?=(senior|adult|kid|child))/g, '')), add = /\b(add|plus|include|bring|joining|coming)\b/.test(x.low); let w;
  if (minus && o){ w = {ad:Math.max(0, o.ad - x.ad), sr:Math.max(0, o.sr - x.sr), kid:[...o.kid], tag:{...o.tag}}; x.kid.forEach(a => { const i = w.kid.indexOf(a); w.kid.splice(i >= 0 ? i : w.kid.length - 1, 1); }); }
  else if (o && (more || add && !(x.g.ad && x.g.sr && x.g.kid))) w = {ad:o.ad + x.ad, sr:o.sr + x.sr, kid:[...o.kid, ...x.kid], tag:{...o.tag, ...(x.par ? {par:true} : {})}};
  else { const tot = parse23(x.low.replace(/\bseniors?\b|\badults?\b|\bkids?\b|\bchild(ren)?\b/g, '~')), n = x.ad + x.sr + x.kid.length, all = tot && !tot.big ? whoN(tot) : 0; w = {ad:x.g.ad ? x.ad : Math.max(all - n, 1), sr:x.sr, kid:x.kid, tag:{...(tot?.tag || {}), ...(x.par ? {par:true} : {})}}; }
  if (w.ad + w.sr < 1) w.ad = 1; const n = whoN(w); return n > 12 ? {big:n} : w; }
whoIn = (old => t => set23(t) || old(t))(whoIn);
changeWho = (old => s => set23(s) || old(s))(changeWho);
parseWho = (old => s => set23(s) || old(s))(parseWho);
/* both groups at once: both filters are on */
FIL.both = k => FIL.kids(k) && FIL.elder(k);
