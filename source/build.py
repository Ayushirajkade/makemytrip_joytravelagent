import re,hashlib,urllib.parse,json
import os
D=os.path.dirname(os.path.abspath(__file__))+'/'; O=os.path.dirname(os.path.dirname(D))+'/'
s=open(D+'base-v18.html').read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: print('MISS',c,n,a[:120])
    s=s.replace(a,b)
def W(t,w=1920):
    n=t.replace(' ','_'); h=hashlib.md5(n.encode()).hexdigest(); q=urllib.parse.quote(n).replace("'",'%27')
    return f'https://upload.wikimedia.org/wikipedia/commons/thumb/{h[0]}/{h[:2]}/{q}/{w}px-{q}'
def O9(t):
    n=t.replace(' ','_'); h=hashlib.md5(n.encode()).hexdigest(); return f'https://upload.wikimedia.org/wikipedia/commons/{h[0]}/{h[:2]}/{urllib.parse.quote(n)}'
U=lambda i,w=1800:f'https://images.unsplash.com/photo-{i}?w={w}&q=78&auto=format&fit=crop'
HI={'goa':[U('1512343879784-a960bf40e7f2'),U('1614082242765-7c98ca0f3df3')],
 'mizoram':[W('Mountain Valley from Hlimen Damveng, Mizoram.jpg'),W('Aizawlcityfromabove.jpg'),W("Solomon's Temple, Mizoram, 2025.jpg")],
 'kutch':[W('Rann utsav 01.jpg'),W('Rann utsav 02.jpg')],
 'udaipur':[W('Evening view, City Palace, Udaipur.jpg'),W('A view of Udaipur City Palace and Lake Rajasthan India March 2015.jpg')],
 'kerala':[U('1593693397690-362cb9666fc2'),U('1602216056096-3b40cc0c9944')],
 'andaman':[U('1586053226626-febc8817962f')],
 'p':{'dolphin':[W('Goa Palolem beach sunset.jpg',1280)],'kayak':[U('1590050752117-238cb0fb12b1',1200)],'ferry':[W('Mandovi river.jpg',1280)],
  'pmarket':[W('Fruit Vendor in Colva Goa - panoramio.jpg',1280),W('Veg and fruit vendor at the Panjim market, Goa 2.jpg',960)],'spice':[U('1532336414038-cf19250c5757',1200)],
  'science':[W('Entrance to Goa Science Center.jpg',1280),W('Goa Science Centre at Miramar 3.jpg',1280)],'ashvem':[W('Ashvem Beach.jpg',1280)],
  'mangeshi':[W('Mangeshi Mandir in Goa.JPG',1280),W('Mangeshi Temple- Goa -Goa -Img001.jpg',1280),W('Shree Mangesh temple, Mangeshi village, Mardol, Goa vrvbgoa2k24 (9).jpg',1280)],'shanta':[O9('Shanta Durga temple1.jpg'),O9('Shanta Durga temple tower.jpg')],
  'braganza':[W('IN-Goa-Chandor-braganza-haus.jpg',1280),W('IN-Goa-Chandor-braganza-saal.jpg',1280)],'figueiredo':[W('Figueiredo mansion.jpg',1280)],
  'mog':[W('Scenes from the Museum of Goa (MoG) in Saligao-Pilerne, Goa ... 04.jpg',1280)],'houses':[W('Music room at Houses of Goa Museum.jpg',1280)]}}

P9=lambda i:f'https://images.unsplash.com/photo-{i}?w=1500&h=1700&q=82&auto=format&fit=crop'
B9=lambda t,w=3840:W(t,w)+"'),url('"+W(t,960)
LND={'goa':[P9('1512343879784-a960bf40e7f2'),P9('1614082242765-7c98ca0f3df3')],'mizoram':[B9('Mountain Valley from Hlimen Damveng, Mizoram.jpg'),B9("Solomon's Temple, Mizoram, 2025.jpg",1920)],'kutch':[B9('Rann utsav 01.jpg'),B9('Rann utsav 02.jpg')],'udaipur':[B9('Evening view, City Palace, Udaipur.jpg'),B9('A view of Udaipur City Palace and Lake Rajasthan India March 2015.jpg')],'kerala':[P9('1593693397690-362cb9666fc2'),P9('1602216056096-3b40cc0c9944')],'andaman':[P9('1586053226626-febc8817962f'),P9('1505142468610-359e7d316be0')]}
HI['mizoram']=[W("Solomon's Temple, Mizoram, 2025.jpg"),W('View from Reiek top, Mizoram.jpg'),W('Mountain Valley from Hlimen Damveng, Mizoram.jpg'),W('Aizawl de nuit.jpg')]
# ---------- 1. new places and destinations, before anything reads the lists ----------
rep("HF.t0 = Date.now(); r.lang = 'en-IN'; r.interimResults = true; r.continuous = true;", "HF.t0 = Date.now(); r.lang = 'en-IN'; r.interimResults = true; r.continuous = !HF.trk; r.maxAlternatives = 6;")
rep("s += ' ' + e.results[i][0].transcript.trim(); if (!e.results[i].isFinal) open = true;", "s += ' ' + best22(e.results[i]); if (!e.results[i].isFinal) open = true;")
rep("/\\b(and|to|from|with|the|for|then|add|on|or|of|a|my|by)$/.test(w) ? 2000 : open ? 1400 : 850", "wait22(w, open)")
rep("Promise.race([heard(t), hfFree(), sleep(30000)])", "Promise.race([heard(t), hfFree(), cutP22(), sleep(30000)])")
rep("T.src = T.pmode; if (T.pmode === 'pick') T.from = null;", "const lv22 = T.lv22, kp22 = T.keep22; T.src = T.pmode; if (T.pmode === 'pick') T.from = null;")
rep("planCheck(); if (T.nudge?.ims) T.day = T.nudge.ims.day; changed(); joyMood('happy');", "planCheck(); if (T.nudge?.ims) T.day = T.nudge.ims.day; if (!kp22 || !lv22) T.org22 = null; if (lv22) note22(lv22); changed(); joyMood('happy');")
rep("['museum', 'museums?', hasK('naval'), 'all']", "['museum', 'museums?', hasK('naval', 'mog', 'houses'), 'all'], ['temple', 'temples?', hasK('mangeshi', 'shanta'), 'all'], ['palace', 'palaces?|mansions?|old homes?', hasK('braganza', 'figueiredo'), 'all']")
rep("const DORDER = ['goa','kutch','udaipur','kerala','andaman'];", open(D+'v19/data.js').read().replace('__HI__',json.dumps(HI)).replace('__LND__',json.dumps(LND)).replace('__XIM__',json.dumps(W('Our Lady of the Immaculate Conception Church, Panaji at night.jpg',1920))))
rep("palolem:['palolem','dolphin']","palolem:['palolem']")
rep("market:['night market','saturday market','market','arpora'], ","")
rep("dudhsagar:['dudhsagar','waterfall']};","dudhsagar:['dudhsagar','waterfall'], dolphin:['dolphin'], kayak:['kayak'], ferry:['divar','ferry'], pmarket:['panjim market','local market','municipal market','city market'], spice:['spice'], science:['science centre','science center','science park','play park'], ashvem:['ashvem','ashwem'], market:['night market','saturday market','market','arpora']};")
rep("const BRIEF = {","const BRIEF = {\n  mizoram:'Mizoram celebrates Christmas like nowhere else in India. Churches in Aizawl sing through the night, every street is lit, and whole neighbourhoods cook and eat together. Around it are green hills, cloud-filled valleys and very few other visitors.',")
rep("const RVBY = {","const RVBY = {\n  mizoram:{couple:['Couples love the ridge-top views and the quiet. Most shops close on 25 December, so plan meals ahead.',['Ridge-top views','Church choirs'],'Shops shut on 25 Dec'], friends:['Friends come for the hills and the singing. Roads are slow and winding.',['Hill walks','Community feasts'],'Slow roads']},")
rep("['Andaman', 'The clearest seas of the year', 'andaman', [0, 1]]];","['Andaman', 'The clearest seas of the year', 'andaman', [0, 1]]];")

# ---------- 2. destination page ----------
rep("""ims = d.ims().slice(0, 4);
  return `<article class="dc ${T.wantDest === k ? 'want' : ''}\"""","""ims = [...(HI[k] || []), ...d.ims()].slice(0, 4), mine = T.dest === k;
  return `<article class="dc ${T.wantDest === k || mine ? 'want' : ''}\"""")
rep("""<span class="wpill dbd">${d.badge}</span><span class="wpill r drt">""","""${mine ? `<span class="wpill dbd pkd">${ic('check', 13)}Your pick</span>` : `<span class="wpill dbd">${d.badge}</span>`}<span class="wpill r drt">""")
rep("""</div><p>${d.about}</p>
      <div class="dca"><button class="btn k" data-a="dbook:${k}">Pick this place</button><button class="btn s" data-a="dsel:${k}">Look around</button></div>""","""</div><p>${d.about}</p>${AHEAD[k] ? `<p class="dcw">${ic('clock', 15)}<span>${AHEAD[k]}</span></p>` : ''}
      <div class="dca">${mine ? (T.booked ? '' : '<button class="btn k" data-a="next">Continue</button>') : T.booked ? '' : `<button class="btn k" data-a="dbook:${k}">Pick this place</button>`}<button class="btn s" data-a="dsel:${k}">Look around</button></div>""")
rep("function cvDest(){ if (T.dest !== 'goa') return cvDest0();","function cvDest(){ return cvDest19();")
rep("say('These five are at their best that week. Look around any of them, then pick the one that feels right.', {how:['Goa: Christmas in every village, flat beaches',","say('These six are at their best that week. <b>Goa</b> and <b>Mizoram</b> celebrate Christmas the most. Look around any of them, then pick the one that feels right.', {how:['Goa: Christmas in every village, flat beaches','Mizoram: carols all night in the hills, a longer journey',")
rep("'fourth', 'fifth'].findIndex","'fourth', 'fifth', 'sixth'].findIndex",3)
rep("|udaipur|kerala|andamans?)(?: card|","|udaipur|kerala|mizoram|andamans?)(?: card|")
# Goa named at the start goes straight to travel
rep("renderPill(); renderSteps(); renderTot(); view('dest'); me(text);","renderPill(); renderSteps(); renderTot(); if (goa){ goaSet(); T.datesOk = 1; renderPill(true); } view(goa && !T.skip?.flight ? 'flight' : 'dest'); me(text);")
rep("await askDates(); if (!T.who && !T.fast) await askWho(); if (goa) await say(`Goa it is${T.skip?.flight || bothOwn() ? '' : ', so let’s get you there'}. Changed your mind? Just say “show me other places”.`);","if (!goa){ await askDates(); if (!T.who && !T.fast) await askWho(); } if (goa) await say(`${dn ? '' : `I’ve set <b>${rng()}</b>, the best Christmas days. Tap the dates at the top to change them.`}${T.skip?.flight || bothOwn() ? '' : LEG.out.city ? '' : ' Goa is filled in both ways, so I only need your city.'}`);")
rep("T.wantDest = null; T.dest = 'goa'; logA('You', 'Chose Goa');","T.wantDest = null; T.dest = 'goa'; goaSet(); logA('You', 'Chose Goa');")
rep("LEG.back.city || LEG.back.goa ? 'back' : 'out';","LEG.back.city && !LEG.out.city ? 'back' : 'out';")
rep("""`You’re leaving from ${cityN('out')}. Where to?` : 'Where are you leaving from, and where are you coming back to?'} Fill in the blanks, or just say it, like <b>“Pune to Goa, and back to Mumbai”</b>. One way is fine too.`""","""`You’re leaving from ${cityN('out')}. Where to?` : LEG.out.goa ? 'Which city are you leaving from? Goa is already filled in, going and coming back.' : 'Where are you leaving from, and where are you coming back to?'} Type it, or just say it, like <b>“from Pune, and back to Mumbai”</b>.`""")

# ---------- 3. travel ----------
rep("const optRow = (d, o) => {","const optRow = (d, o) => optRow19(d, o), optRow18 = (d, o) => {")
rep("const scene2 = d => {","const scene2 = d => scene19(d), scene18 = d => {")
rep("autocomplete=\"off\" spellcheck=\"false\" aria-label=\"${LegW(d)}, ${e === 'a' ? 'from which city' : 'to which city'}\"><span class=\"cym\" hidden></span></span>`;","autocomplete=\"off\" spellcheck=\"false\" aria-label=\"${LegW(d)}, ${e === 'a' ? 'from which city' : 'to which city'}\"><span class=\"cym\" hidden></span></span>${portH(d, e)}`;")
rep("PM = [['phone', 'UPI', 'You’ll approve it in your UPI app', 'with UPI'], ['card', 'Card ending 4821', 'Your bank will send a one-time code', 'by card'], ['bank', 'Net banking', 'You’ll sign in to your bank next', 'by net banking']];","PM = [['phone', 'UPI', 'Google Pay, PhonePe, Paytm or any UPI app', 'with UPI'], ['card', 'Credit or debit card', 'Visa ending 4821, saved', 'by card'], ['bank', 'Net banking', 'All major banks', 'by net banking']];")

rep("<em>${a} to ${b}, ${legNm(o).split(',')[0]}</em>","<em>${a}${codeOf(d, 'a', o.f)} to ${b}${codeOf(d, 'b', o.f)}, ${legNm(o).split(',')[0]}${/fl|train/.test(o.f) ? ` ${o.no}` : ''}</em>")
# ---------- 4. calendar ----------
rep("function openCal(){ return new Promise","function openCal18(){ return new Promise")

# ---------- 5. itinerary ----------
rep("Plan on my own","Customize my own",s.count("Plan on my own")); rep("Plan on your own","Customize your own",s.count("Plan on your own")); rep("or plan on your own.'","or customize your own.'",s.count("or plan on your own.'"))
rep("T.from = j; const src = j >= 10 ? OTH[j - 10].list : PKG[j].list,","const jj = j >= 100 ? j - 100 : j; T.from = jj; const src = jj >= 10 ? OTH[jj - 10].list : PKG[jj].list,")
rep("[...PKG.map(p => p.n), 'Customize my own', 'Skip the itinerary']","[...PKG.slice(0, 3).map(p => p.n), 'Customize my own', 'Skip the itinerary']")
rep("Now the fun part. <b>A bit of everything</b> suits a family of all ages best. Open any plan to see its days, or customize your own.'","Now the fun part. I’d start with <b>A bit of everything</b>. Pick a ready-made plan, or customize your own.'")
rep("ans:() => { if (PEND","ans:() => { if (T.cv === 'plan' && T.pmode === 'pkg' && +v > 2 && PKG[+v]) return wait('plan', () => PEND.res(100 + +v, PKG[+v].n)); if (PEND")
rep("T.plan = buildPlan(list); T.pmode = 'days'; T.day = 0; planCheck();","T.plan = buildPlan(list); T.pmode = 'days'; T.day = 0; if (T.from === 5 && !T.twk) T.twk = 'free'; if (T.twk){ const w = T.twk; T.twk = null; twDo(w); } planCheck();")
rep("return `${ithead()}<nav class=\"dnums dcd\"","return `${ithead()}<div class=\"dn9\"><nav class=\"dnums dcd\"")
rep("</button>`).join('')}</nav>\n    <div class=\"cyc\">","</button>`).join('')}</nav>${top20()}</div>\n    <div class=\"cyc\">")
rep("${ic('plus', 13)}</button>`).join('')}</div></div>` : ''}</div></div>${nextBar()}`; }\n\n/* drag by","${ic('plus', 13)}</button>`).join('')}</div></div>` : ''}${end20()}</div></div>${nextBar()}`; }\n\n/* drag by")
rep("nudgeH2(); if (T.cv === 'plan'","if (T.cv === 'plan'")
rep("nudge(`<b>You’re going in the opposite direction</b>`,","nudge(`<b>You’re going in the opposite direction.</b> ${P(c).n} is ${fm(mins(pl, ll))} from ${pn}.`,")
rep("else if (isEve(s.k) && !s.mv) st = Math.max(st, 1020);","else if ((isEve(s.k) || s.eve) && !s.mv) st = Math.max(st, s.eve && d.stops.some(x => x.k && FIXT[x.k]) ? 960 : 1020);")
rep("""data-a="place:${s.k}">${P(s.k).n}</button></div><button class="rmx\"""","""data-a="place:${s.k}">${P(s.k).n}</button>${whyP(s.k) ? `<small class="wyp">${whyP(s.k)}</small>` : ''}</div><button class="rmx\"""")
rep("function planCards(){","function planCards(){ return planCards19(); } function planCards18(){")
rep("sub:P(k).own ? 'Your own stop' : P(k).ar})","sub:P(k).own ? 'Your own stop' : P(k).ar})")
rep("const poolH = () => {","const poolH = () => { if (!T.pq && T.pfil === 'all') return poolSec();")
rep("""<div class="pks grid" id="pgrid">""","""<div class="pks grid " id="pgrid">""")
rep("inp.oninput = () => { T.pq = inp.value;","inp.oninput = () => { T.pq = inp.value; $$('.ln9 [data-a^=pfil]').forEach(b => b.classList.toggle('on', !T.pq && b.dataset.a === 'pfil:' + T.pfil));")
rep("const ithead = () =>","const ithead = () => T.booked || T.noPlan ? ithead18() : T.pmode === 'days' ? ithead20() : ithead19(), ithead18 = () =>")

rep("MID().forEach(j => { if (j === i ||","MID().forEach(j => { if (j === i || T.plan[j].stops.some(s => /^A free day/.test(s.rest || '')) ||")
rep("'plan on my own'","'customize my own'",2)
rep("""<div class="bht"><h1>Goa, Christmas 2026</h1><p>${rng()}</p></div>""","""<span class="bup">Upcoming trip</span><div class="bht"><h1>${ttl9()}</h1><p><b>${dd > 1 ? `${dd < 8 ? 'Just ' : ''}${dd} days to go` : dd ? 'You leave tomorrow' : 'It starts today'}</b><span>${rng()}</span></p></div>""")
rep("</i>Experience the trip</button>","</i>Play your trip movie</button>")
rep("<span>${dd ? `${dd} ${dd === 1 ? 'day' : 'days'} to go` : 'Today’s the day'}</span>","")
rep("/movie|film|glimpse|experience the trip/","/movie|film|glimpse|preview|adventure|experience the trip/")
rep("...rp], {pad:64, max:9, anim:false})","...rp], {pad:64, max:9, anim:false, top:innerWidth > 860 ? -110 : 0})")
rep("""src="${MEDIA + sh.v}.webm#t=${sh.at}\"""","""src="${/^http/.test(sh.v) ? sh.v : MEDIA + sh.v + '.webm'}#t=${sh.at}\"""")
rep("{t:'full', im:GAL.goa[0], c:`${t12(g.arr)}. First breath of sea air.`}","{t:'clip', v:MXK(1570), at:.1, im:GAL.goa[0], c:`${t12(g.arr)}. First breath of sea air.`}")
rep("h:'Our Christmas in Goa'","h:xmas9() ? 'Our Christmas in Goa' : 'Our days in Goa'")
rep("[{t:'full', im:sp[(i + 1) % sp.length], c:i === ND - 1 ?","[{t:'clip', v:MXK(kidG() ? [2172, 2173][i % 2] : 2176), at:.1, im:sp[(i + 1) % sp.length], c:i === ND - 1 ?")
rep("j, a:a.length})))]","j, a:a.length}))), ...(i === T.plan.findIndex((_, x) => ksOf(x).some(y => /each|Miramar/.test(P(y.k).n))) ? [{t:'clip', v:MXK(1583), at:.1, im:GAL.goa[1], c:'Shoes in one hand, sea in the other.'}] : [])]")
rep("sh:[{t:'full', im:GAL.crib[0], c:'Merry Christmas, from all six of us.'}","sh:[...(xmas9() ? [{t:'full', im:XIM, c:'Merry Christmas, from all six of us.'}] : []), {t:'clip', v:MXK(kidG() ? 2171 : 2176), at:.1, im:GAL.goa[2], c:kidG() ? 'One last run before the sun goes in.' : 'One last look at the sea.'}")

# the movie: Earth once, Pune to Goa, then each place with its name and clock
rep(""", {t:'clip', v:MXK(1570), at:.1, im:GAL.goa[0], c:`${t12(g.arr)}. First breath of sea air.`}""","")
rep("""...(ks.length > 1 ? [{t:'dayw', ks:ks.map(x => x.k), c:''}] : []), ""","")
rep(""", ...(i === T.plan.findIndex((_, x) => ksOf(x).some(y => /each|Miramar/.test(P(y.k).n))) ? [{t:'clip', v:MXK(1583), at:.1, im:GAL.goa[1], c:'Shoes in one hand, sea in the other.'}] : [])""","")
rep("earth:11400","earth:8000")
rep("wall:6500","wall:9500")
rep(r'''<div class="pickg"><div>${tabsH(FILN, T.pfil, 'pfil')}<div''',r'''<div class="pickg"><div><div''')
rep(r'''Pick a ready-made plan, or customize your own.', [...PKG''',r'''Or pick another, or customize your own.', [...PKG''')
rep(r'''<div class="dhd"><p class="dsum">${ks.length ? `${ks.length} ${ks.length === 1 ? 'stop' : 'stops'}${dd.tot ? `, ${fm(dd.tot)} on the road` : ''}` : 'Nothing planned'}</p><button class="addp" data-a="pool">${ic('plus', 15)}Add a stop</button></div><ol class="tline t2 t3">${rows.join('')}</ol>''',r'''${road9(ks, dd, i)}<ol class="tline t2 t3">${addS9(rows, i)}</ol>''')
# Skip: one word, one look, one behaviour on every page
# itinerary: first only two choices, then only what was chosen
rep("  if (m === 'ways') return `${ithead()}", "  if (m === 'ways') return wayH();\n  if (m === 'ways0') return `${ithead()}")
rep("T.pmode = 'pkg'; renderCV(); }\n    if (T.pmode === 'pkg'){ const j = await ask('Now the fun part. I’d start with <b>A bit of everything</b>. Or pick another, or customize your own.',", """renderCV();
      const j = await ask('Now the fun part, your days in Goa! Shall I show you ready-made plans, or would you like to customize your own?', ['Ready-made plans', 'Customize my own', 'Skip the itinerary'], {view:'plan', keys:[['ready','readymade','package','yes','ok','sure','you choose','you pick','surprise'],['custom','my own','our own','myself','ourselves','places'],['skip','no itinerary','no plan']]});
      if (j === 40 || j === 2) return dropPlan(); if (j === 30){ backOld(); break; }
      if (j === 1 || j === 3){ T.pmode = 'pick'; T.picks = new Set([...T.picks, ...T.saved]); renderCV(); continue; }
      T.pmode = 'pkg'; if (j >= 10){ setTimeout(() => wait('plan', () => PEND.res(j)), 60); } renderCV(); }
    if (T.pmode === 'pkg'){ const j = await ask('I’d start with <b>A bit of everything</b>. Pick any plan you like, you can change every day later.',""")

# travel: one box, each half is one whole trip
rep("const legSw = () => `", "const legSw = () => legSw19(), legSw18 = () => `")
rep("""<div class="rlr ${d}"><div class="ep f"><small>From</small>${blank(d, 'a')}</div><div class="epm" aria-hidden="true">${ic('arrow', 20)}</div><div class="ep t"><small>To</small>${blank(d, 'b')}</div></div>""", "")

rep("const h = e.target.closest('[data-hc]'); if (!h){","const h = e.target.closest('[data-hc]'); if (!h || !P(h.dataset.hc)){")

# the route is said once, in its own box; the tabs carry the heading, the date and what was chosen
rep("${o.f === 'car' ? 'Hired car' : t12(o.dep)}, ${routeTxt(d)}` : LEG[d].own ? 'On your own' : routed(d) ? routeTxt(d) : 'Not chosen yet'; };", "${o.f === 'car' ? 'Hired car' : `${t12(o.dep)} ${{fl:'flight', train:'train', bus:'bus'}[o.f] || ''}`}` : LEG[d].own ? 'On your own' : ''; };")
rep("<small>${settled(d) ? ic('check', 13) : ''}${legSt(d)}</small>", "${legSt(d) ? `<small>${settled(d) ? ic('check', 13) : ''}${legSt(d)}</small>` : ''}")
rep(r"[/\b(shut|dismiss|get out of|get rid of this)\b/g, 'close'],", r"[/\b(go|switch|change) back to (the )?(flights?|trains?|bus(es)?|cars?)\b/g, 'show me $3'], [/\b(shut|dismiss|get out of|get rid of this)\b/g, 'close'],")

rep("${tabsH(WAYS, f, d === 'out' ? 'wyo' : 'wyb')}", "${tabsH(WAYS.map(([k, n]) => [k, k === 'own' ? n : ic({fl:'plane', train:'train', bus:'bus', car:'car'}[k], 19) + n]), f, d === 'out' ? 'wyo' : 'wyb')}")

SR = r'''<label class="psr">${ic('search', 19)}<input id="pq" value="${esc(T.pq || '')}" placeholder="Search a place, or type your own stop" autocomplete="off" aria-label="Search a place or add your own"></label><div id="pown"></div>'''
rep(SR, '')
rep('<aside class="plist"><div class="smap" id="pmap">', '<aside class="plist">' + SR.replace('Search a place, or type your own stop', 'Search or add a stop') + '<div class="smap" id="pmap">')

rep(r'''data-a="${act}:${k}">${n}${counts''',r'''data-a="${act}:${k}" ${k === 'own' ? 'aria-label="Skip this step"' : ''}>${k === 'own' ? 'Skip' : n}${counts''')
rep(r'''T.jsk = Date.now(); const inS''',r'''T.jsk = 0; const inS''')
rep(r'''await say('Okay, no itinerary. Your days are yours.'); };''',r'''const o = await ask('Okay, no itinerary. Your days are yours.', [nextBtn('plan'), 'Add an itinerary'], {view:'plan', keys:[['yes','ok','continue','sure','next','fine','done'],['add','show','itinerary','plan']]}); if (o === 1){ T.noPlan = 0; changed(); return FL.plan(false); } };''')
# skipping the cab stays on the cab page until you press Continue
rep(r'''if (T.cab === 'none' && said){ await say('Okay, no cab. Taxis are easy to find once you’re there.'); break; } ''','')
rep(r'''T.cab === 'none' ? 'No cab, then. Taxis are easy to find once you’re there.' :''',r'''T.cab === 'none' ? 'Okay, no cab. Taxis are easy to find once you’re there.' :''')
rep(r'''...(isOwn() ? [] : [isFl('out') && isFl('back') ? 'Airport pickup and drop only' : 'Pickup and drop only']), 'Skip the cab'], {view:'cab', keys:[''',r'''...(said && T.cab === 'none' ? ['Add a cab'] : [...(isOwn() ? [] : [isFl('out') && isFl('back') ? 'Airport pickup and drop only' : 'Pickup and drop only']), 'Skip the cab'])], {view:'cab', keys:said && T.cab === 'none' ? [['yes','ok','continue','sure','next'],['add','a cab','need a cab']] : [''')
rep(r'''if (i === 0) break; if (i !== 11) T.cab =''',r'''if (i === 0) break; if (i !== 11) T.cab = said && T.cab === 'none' && i === 1 ? 'full' :''')
rep(r'''(T.cab === 'none' ? 'Skip the cab' : CARS[T.car].n)''',r'''(T.cab === 'none' ? nextBtn('cab') : CARS[T.car].n)''')
rep(r'''if (!['stay', 'cab', 'plan'].includes(k)) return; const t0''',r'''return; const t0''')
rep(r'''nx = !own || /\bskip\b/.test(s),''',r'''nx = false,''')
# what the travellers need, said once and quietly
rep(r'''d === 'out' ? 'wyo' : 'wyb')}${body}''',r'''d === 'out' ? 'wyo' : 'wyb')}${routed(d) && f !== 'own' ? care9(f) : ''}${body}''')
rep(r'''<p class="usub">${USED[u]}</p>''',r'''<p class="usub">${USED[u]}</p>${care9('cab')}''')
rep(r'''${ic(CICO[i], 16)}${f}''',r'''${ic(i === 2 && kidG() && !srG() ? 'child' : CICO[i], 16)}${f}''')
rep(r'''${T.who?.kid.length ? ', with a child seat fitted' : ''}. Driver details''',r'''. Driver details''')
rep("ea.draw(p * 11.4);","{ const t = p * 8, z = $m('.mxq'); ea.draw(t); if (t > 3.4 && !z.dataset.go){ z.dataset.go = 1; z.classList.remove('in'); void z.offsetWidth; const b = document.createElement('b'), x = el('mxc'); b.textContent = `${(homeC() || CITY.pune).n} to Goa`; x.textContent = g.own ? 'On your way' : `${g.a}, ${t12(g.dep)} to ${t12(g.arr)}`; z.replaceChildren(b, x); z.classList.add('in'); } }")
rep("const z = $m('.mxq'); z.classList.remove('in');","const z = $m('.mxq'); delete z.dataset.go; z.classList.remove('in');")
rep("""<div><b>${all.length}</b>places</div><div><b>${Math.round(there / 60)} hr</b>together at them</div><div><b>${fm(road)}</b>on the road</div><div><b>${ND - 2}</b>${ND - 2 === 1 ? 'afternoon' : 'afternoons'} for naps</div>""","""<p class="q9 a">In Goa, even the clocks take a nap.</p><div class="q9 z"><p>Come for the beach.<br>Stay for one more sunset.</p><ul><li><b>${ND - 1}</b> ${ND === 2 ? 'sunset' : 'sunsets'}</li><li><b>${all.length}</b> ${all.length === 1 ? 'place' : 'places'} to explore</li><li><b>${PAX * 2}</b> sandy feet</li></ul></div>""")
# ---------- 6. stays ----------
rep("const sOK2 = k => sOK(k)","const sOK2 = k => sOK(k) && (!top39() || T.top3.ks.includes(k)) && [...(T.sam || [])].every(a => AM[k].includes(a))")
rep("""<p class="stq">“${STX[k].q[0].replace(/[“”]/g, '')}”</p>""","""${whyS9(k)}""")
rep("""<button class="ownb ${T.sfil === 'own' ? 'on' : ''}" data-a="sfil:own">Skip stay</button></div>""","""<button class="ownb ${T.sfil === 'own' ? 'on' : ''}" data-a="sfil:own">Skip stay</button></div>${amBar()}""")
rep("sclr:() => {","sclr:() => { T.sam = new Set();")
rep("(b === 'sb') - (a === 'sb') || (little() != null ?","(b === 'sb') - (a === 'sb') || fitS(b) - fitS(a) || (little() != null ?")
rep("<b>Nothing in that range.</b><span>I checked twice. Try another price or type.</span>","<b>No stay has all of that.</b><span>Try removing one filter, or another price.</span>")

css=open(D+'v19/v19.css').read(); js=open(D+'v19/v19.js').read()+open(D+'v19/ask20.js').read()+open(D+'v19/show22.js').read()+open(D+'v19/days22.js').read()+open(D+'v19/pick22.js').read()+open(D+'v19/note22.js').read()+open(D+'v19/who23.js').read()+open(D+'v19/turns.js').read()+open(D+'v19/ear22.js').read()
# payment: only the chosen way is open
_a=s.index("function pickPm(i){"); _b=s.index("\n",_a); s=s[:_a]+"function pickPm(i){ if (T.pm === i) return; T.pm = i; const y = $('#cv').scrollTop; renderCV(); $('#cv').scrollTop = y; }"+s[_b:]
# customize: no search box, the bottom bar finds places
import re as _r
_a=s.index("<label class=\"psr\">${ic('search', 19)}<input id=\"pq\""); _b=s.index('<div class="smap" id="pmap">',_a); s=s[:_a]+s[_b:]
rep('<div class="pickg"><div><div class="pks grid " id="pgrid">','<div class="pickg"><div>${T.pq ? `<div class="fl99"><b>Places for “${esc(T.pq)}”</b><button class="lk" data-z="pqx">Show all places</button></div>` : \'\'}<div id="pown"></div><div class="pks grid " id="pgrid">')
_a=s.index("function bindPick(){"); _b=s.index("own(); }",s.index("inp.onkeydown",_a))+len("own(); }"); s=s[:_a]+"function bindPick(){ const o = $('#pown'); if (!o || !T.pq || matchP(T.pq).length) return; o.innerHTML = ownRow(T.pq); bindOwn(o, () => T.pq, k => { T.picks.add(k); T.pq = ''; renderCV(); toast(`${P(k).n} is on your list`); }); }"+s[_b:]
_a=s.index("    if (T.cv === 'plan' && T.pmode === 'pick' && /^(search|find|show me|look for)"); _b=s.index("renderCV(); return; }",_a)+len("renderCV(); return; }"); s=s[:_a]+"    if (T.cv === 'plan' && T.pmode === 'pick' && (/^(search|find|look for|look up)\\s+/.test(s) || (/^show me\\s+/.test(s) && !pk))){ me(t); return say(find9(t)); }"+s[_b:]
rep("P(k).cat.toLowerCase().includes(s) || (ALIAS","P(k).cat.toLowerCase().includes(s) || grp9(k, s) || (ALIAS")
rep("No place by that name in my list yet. Add it as your own stop above.","No place by that name in my list yet.")
# "children of 4 and 7 years old", "kids aged 4, 6 and 9": every age counts, not only the last
rep("""function parseWho(s){ s = s.toLowerCase().replace(/[’']/g, "'");""","""function parseWho(s){ s = agesIn(s.toLowerCase().replace(/[’']/g, "'"));""")
# "the second one" means the second card on screen
rep("view|check|look at|look inside|tell me about|details of)(?: me)?(?: more)?","view|check|look at|look around|look inside|tell me about|details of)(?: me)?(?: more)?")
rep("k = nn >= 0 ? DORDER[nn]","k = nn >= 0 ? shown9()[nn]")
rep("k = n >= 0 ? DORDER[n] : side","k = n >= 0 ? shown9()[n] : side")
# skipping the cab (or asking for the pickup only) in the chat is an answer: straight on to the next step
rep("? 'air' : 'none'; said = 1; changed(); }","? 'air' : 'none'; if (i !== 11 && T.cab !== 'full'){ if (T.cab === 'none') toast('No cab in this trip. You can add one any time'); break; } said = 1; changed(); }")
# skipping the stay is an answer too: Joy says where the days start from, and moves on
rep("if (i === 9) continue; T.staySaid = 0;","if (i === 9){ if (T.stay === 'own') T.jsk = Date.now(); continue; } T.staySaid = 0;")
# "swap day 2 and day 3" is about the days, not an answer to Joy's note
rep("if ((ws.length || dn) && ws.every(","if (!/\\bday \\d\\D+day \\d/.test(s) && (ws.length || dn) && ws.every(")
# "add a beach to day three" opens the list on day three
rep("await jtype(r, '#plq', cat[3]); }, `Here are","if (day && day <= ND) await jtap(r, `.side [data-d=\"${day - 1}\"]`, 900); await jtype(r, '#plq', cat[3]); }, `Here are")
# ---------- luxury stays ----------
rep("const STYPE = {Resort:'res',", """Object.assign(H, {x1:US('1571003123894-1f0594d2b5d9'), x2:US('1540541338287-41700207dee6'), x3:US('1618773928121-c32242e63f39'), x4:US('1582719478250-c89cae4dc85b'), y1:US('1613490493576-7fde63acd811'), y2:US('1613977257363-707ba9348227'), y3:US('1578683010236-d716f9a3f461'), y4:US('1600607687939-ce8a6c25118c'), z1:US('1564013799919-ab600027ffc6'), z2:US('1631049307264-da0ec9d70304'), z3:US('1455587734955-081b22074882')});
STAYS.push(
  {k:'lx', ty:'Luxury resort', n:'Azulmar Grand Resort', ar:'Candolim', ll:[15.5135,73.7642], im:['x1','x2','x3','x4'], rate:4.93, cnt:684, p:16500, was:18900, per:'room', g:'Beachfront, spa, kids club', notes:['Right on Candolim beach','Spa and a sea-view pool','Kids club with staff'], beach:1},
  {k:'lv', ty:'Luxury villa', n:'Palmeira Pool Villa', ar:'Assagao', ll:[15.5930,73.7730], im:['y1','y2','y3','y4'], rate:4.95, cnt:72, p:38000, was:43500, per:'night', units:'Whole villa, 4 bedrooms', g:'Whole villa, 4 bedrooms, butler', notes:['Cook and butler included','A private pool','12-minute drive to Vagator'], beach:12},
  {k:'lq', ty:'Luxury hotel', n:'Quinta Real Palace', ar:'Ribandar', ll:[15.5020,73.8680], im:['z1','z2','z3'], rate:4.88, cnt:231, p:12500, was:14800, per:'room', g:'Restored mansion, pool, spa', notes:['A restored Portuguese mansion','Between Panjim and Old Goa','20-minute drive to the beach'], beach:20}
);
const LUX9 = ['lx','lv','lq'];
const STYPE = {'Luxury resort':'lux', 'Luxury villa':'lux', 'Luxury hotel':'lux', Resort:'res',""")
rep("['all','All stays'],['res','Resorts']", "['all','All stays'],['lux','Luxury'],['res','Resorts']")
rep("const STONE2 = {sb:", "const STONE2 = {lx:'#2A3558', lv:'#33403A', lq:'#4A3A2C', sb:")
rep("const unitsTxt = k => ST(k).ty === 'Villa'", "const unitsTxt = k => ST(k).units ? ST(k).units : ST(k).ty === 'Villa'")
rep("const BPL = {sb:", "const BPL = {lx:'sinquerim', lv:'goa', lq:'fontainhas', sb:")
rep("Object.assign(STX.sb, {ov:", """Object.assign(STX, {
  lx:{walk:1, beachN:'Candolim beach', bll:[15.5150,73.7620], hosp:13, fam:'4.9', step:'Lift, and buggies to the beach', kid:'A shallow kids pool and a kids club', food:'Four restaurants, one vegetarian', deal:0, ov:'A beachfront resort with a sea-view pool, a spa and a staffed kids club.',
      q:['My parents took the buggy to the beach every morning, like royalty.','Leena, with her parents, Dec 2025'], bars:[['Easy for older guests',95],['Kids pool',94],['Clean rooms',98],['Vegetarian food',92],['Quiet at night',90]],
      rv:[['Leena','With her parents','Dec 2025','My parents took the buggy to the beach every morning, like royalty.','e'],['Rohit','With a 5-year-old','Jan 2026','The kids club was so good we had to go and collect him.','k']]},
  lv:{walk:12, bdrive:1, beachN:'Vagator beach', bll:[15.6030,73.7336], hosp:14, fam:'4.9', step:'Two ground-floor bedrooms', kid:'A fenced private pool with a shallow step', food:'A cook and butler, included', deal:0, ov:'A whole 4-bedroom villa with a private pool, a cook and a butler.',
      q:['The butler learnt all our tea orders by day two.','Nandini, family of seven, Dec 2025'], bars:[['Easy for older guests',91],['Kids pool',85],['Clean rooms',98],['Vegetarian food',96],['Quiet at night',97]],
      rv:[['Nandini','Family of seven','Dec 2025','The butler learnt all our tea orders by day two.','e'],['Imran','With two kids','Jan 2026','The pool fence let us finally finish a cup of coffee.','k']]},
  lq:{walk:20, bdrive:1, beachN:'Miramar beach', bll:[15.4790,73.8090], hosp:6, fam:'4.8', step:'Lift to every floor', kid:'A garden to run in, and a shallow pool end', food:'Goan and vegetarian restaurant', deal:0, ov:'A restored Portuguese mansion with a garden pool and a spa, close to Panjim and Old Goa.',
      q:['High tea on the veranda was my mother’s favourite part of Goa.','Aditi, with her mother, Jan 2026'], bars:[['Easy for older guests',94],['Kids pool',72],['Clean rooms',97],['Vegetarian food',90],['Quiet at night',96]],
      rv:[['Aditi','With her mother','Jan 2026','High tea on the veranda was my mother’s favourite part of Goa.','e'],['Neel','With a 6-year-old','Dec 2025','Big lawns to run on. The beach is a drive, so plan for that.','k']]}
});
Object.assign(STX.sb, {ov:""")
rep(" three restaurants. The most expensive.'", " three restaurants.'")
rep("'Kids club with staff','The most expensive']", "'Kids club with staff','Three restaurants']")
rep("(b === 'sb') - (a === 'sb') || fitS(b) - fitS(a)", "(b === 'sb') - (a === 'sb') || LUX9.includes(a) - LUX9.includes(b) || fitS(b) - fitS(a)")
rep("STW = s => /\\bvillas?\\b/", "STW = s => /\\bluxur\\w+\\b/.test(s) && !/\\b(cars?|cabs?|suv|flights?|bus|train|trip|holiday|vacation)\\b/.test(s) ? 'lux' : /\\bvillas?\\b/")
rep("{vil:'a villa', apt:'an apartment'", "{lux:'a luxury stay', vil:'a villa', apt:'an apartment'")
rep("SFIL.find(x => x[0] === sf)[1].toLowerCase()", "(sf === 'lux' ? 'luxury stays' : SFIL.find(x => x[0] === sf)[1].toLowerCase())")
rep("(ST(b).ty === 'Villa') - (ST(a).ty === 'Villa')", "/villa/i.test(ST(b).ty) - /villa/i.test(ST(a).ty)")
rep("Object.keys(H).forEach(k => H[k] = ", "Object.keys(H).filter(k => !/^[xyz]\\d$/.test(k)).forEach(k => H[k] = ")
rep("(luxur\\w+|premium|expensive|fancy)\\b/.test(s) &&", "(premium|expensive|fancy)\\b/.test(s) &&")
rep("['home','Homestays and cottages']", "['home','Homestays']")
# no example questions on screen
rep("({t:'I’m Joy. I plan, compare and book your whole trip, and nothing is paid until you say yes. On this page you can ask me things like:', c:(HINT[T.cv] || HINT.dest)})","'I’m Joy. I plan, compare and book your whole trip, and nothing is paid until you say yes. Ask me anything, the way you’d ask a friend.'")
rep("`On this page, try ${(HINT[T.cv] || HINT.dest).slice(0, 4).map(x => `“${x.toLowerCase().replace(/\\bgoa\\b/g, 'Goa')}”`).join(', ')}. Say “next” to move on, or “undo” to go back on a change.`","'Ask me anything about this trip, or tell me what to change. Say “next” to move on, or “undo” to go back on a change.'")
rep("typePh($('#q'), () => HINT[T.cv] || HINT.dest);","$('#q').placeholder = 'Type or speak to Joy';")
rep('placeholder="Type or speak: “show me villas”, “add Fort Aguada to day 2”"','placeholder="Type or speak to Joy"')
rep('placeholder="Pune to Goa over Christmas"','placeholder="Tell Joy where, when and who’s coming"')
# a place picked on the landing page is remembered, whichever it is
rep("other = DORDER.find(k => k !== 'goa' && new RegExp(DX[k].n.split(' ').slice(-1)[0].toLowerCase()).test(s))","other = goa ? null : DORDER.find(k => k !== 'goa' && (s.includes(k) || new RegExp(DX[k].n.split(' ').slice(-1)[0].toLowerCase()).test(s)))")
rep("T.bset = !!(lk || kk || k0);","T.look9 = other || null; T.bset = !!(lk || kk || k0);")
rep("goa ? ['pin', 'Goa'] : ['sun', 'Open to ideas']","goa ? ['pin', 'Goa'] : other ? ['pin', DX[other].n] : ['sun', 'Open to ideas']")
rep("${T.wantDest === k || mine ? 'want' : ''}","${T.wantDest === k || mine || (T.look9 === k && !T.dest) ? 'want' : ''}")
# leaving the itinerary out never loses the days that were made
rep("const dropPlan = async () => { setOff('plan');","const dropPlan = async () => { const kp = T.plan ? {plan:T.plan, planList:T.planList, later:T.later, src:T.src, from:T.from} : T.old ? {...T.old, from:T.from} : null; setOff('plan');")
rep("[nextBtn('plan'), 'Add an itinerary'], {view:'plan'","[nextBtn('plan'), kp ? 'Bring my days back' : 'Add an itinerary'], {view:'plan'")
rep("['add','show','itinerary','plan']]}); if (o === 1){ T.noPlan = 0; changed();","['add','show','itinerary','plan','back','bring','undo']]}); if (o === 1){ T.noPlan = 0; if (kp && T.pmode === 'ways') Object.assign(T, kp, {pmode:'days', as9:1}); changed();")
# the plan that fits the people going comes first, by click and by voice
rep("const poolH = ","let poolH = ")
rep("+v > 2 && PKG[+v]) return wait","PKG[+v]) return wait")
rep("ask('I’d start with <b>A bit of everything</b>. Pick any plan you like, you can change every day later.', [...PKG.slice(0, 3).map(p => p.n),","ask(`${startP9()} Pick any plan you like, you can change every day later.`, [PKG[0].n, PKG[1].n, PKG[bestP9()].n,")
rep("const jj = j >= 100 ? j - 100 : j; T.from = jj;","const jj = j >= 100 ? j - 100 : j === 2 ? bestP9() : j; T.from = jj;")
rep("/\\b(everything|mix\\w*|best|recommended|joys pick)\\b/.test(s) ? 2 : ord ? [2, 0, 1][(ord < 0 ? 3 : ord) - 1] : null","/\\b(everything|mix\\w*)\\b/.test(s) ? 2 : /\\b(best|recommended|joys pick)\\b/.test(s) ? bestP9() : ord ? topP9()[(ord < 0 ? 3 : ord) - 1] : null")
rep("""await jtap(r, '#cv [data-a="ans:2"]'); }, '', 'Choosing the best plan')""","""await jtap(r, `#cv [data-a="ans:${bestP9()}"]`); }, '', 'Choosing the best plan')""")
rep("T.noPlan = 0; T.planList = list; T.plan = buildPlan(list);","T.noPlan = 0; T.as9 = 1; T.planList = list; T.plan = buildPlan(list);")
rep("T.pkx ?? T.lastPk ?? 2;","T.pkx ?? T.lastPk ?? bestP9();")
rep("await say('Your days are ready. Drag a stop","await say(suitSay9() + ' Drag a stop")
i=s.index('</style>'); s=s[:i]+css+s[i:]
rep("setWho(null); Object.defineProperty(HINT,", js+"\nsetWho(null); Object.defineProperty(HINT,")
rep("Compare the first two","Compare the first two",s.count("Compare the first two"))
rep("so ? so[1](a, b) : (b === 'sb') - (a === 'sb') || LUX9.includes(a)", "so ? so[1](a, b) : T.sam.size ? rnk22(T.sam)(a, b) : (b === 'sb') - (a === 'sb') || LUX9.includes(a)")
rep("[f, all.filter(k => f === 'all' || STYPE[ST(k).ty] === f).length]", "[f, cnt22(f)]")
rep("${so ? so[2](k) : `${beachTxt(k)}`}</p>", "${so ? so[2](k) : T.sam.size ? has22(k, T.sam) : `${beachTxt(k)}`}</p>")
rep("const PHON = 'Speak any time';", "let PHON = 'Speak any time';")
rep("if (HF.on && !HF.busy) hfCap('Listening', 'l'); };", "if (HF.on && !HF.busy) TK.on ? hfCap('Joy is speaking') : hfCap('Listening', 'l'); };")
rep("else { hfCap('Done, what’s next?');", "else if (TK.on) hfIdle(); else { hfCap('Done, what’s next?');")
rep('`.rpop .rpb [data-a="ndg:${i}"]`, 900','`.nt22 [data-a="ndg:${i}"]`, 900')
rep(r"/^(close|dismiss|hide|cancel|got it)\b/.test(raw + ' ')", r"/^(close|dismiss|hide|cancel|got it|not now|skip (it|this)|remove (this|the) (box|card|note|pop ?up))\b/.test(raw + ' ')")
rep(r"\b(fix|revise|solve|sort|correct|improve|better) ?(it|this|that|the|my)? ?(order|route|day|out|one)?$/.test(raw)", r"\b(fix|revise|solve|sort|correct|improve|better) ?(it|this|that|the|my)? ?(order|route|day|out|one)?$/.test(raw) || /^(calm|calmer|relax|slow)\b.*(down|day|it|this)?$|\b(less|not so) (hectic|busy|tiring)\b/.test(raw) && /calmer/.test(b[0])")
rep("try { r.start(); } catch (e){ setTimeout(() => HF.on", "try { HF.trk ? r.start(HF.trk) : r.start(); } catch (e){ setTimeout(() => HF.on")
# the hosted copy says plainly what it is, and stays out of search results
NOTE='A student design concept, not connected to MakeMyTrip. Nothing here is really booked or paid.'
rep('<title>Plan and book a family trip with Joy · MakeMyTrip</title>','<title>Joy, an AI trip planner (student concept)</title>\n<meta name="robots" content="noindex">')
rep('content="Joy, the MakeMyTrip trip planner, plans and books a whole family trip with you in one conversation."','content="A student design concept: Joy plans a whole family trip with you in one conversation."')
rep('<p class="cvnote">Prototype. Prices','<p class="cvnote">Student concept, not connected to MakeMyTrip. Nothing is really booked or paid. Prices')
rep('<div class="sugg" id="sugg"></div>','<div class="sugg" id="sugg"></div><p class="lnote">'+NOTE+'</p>')
i=s.index('</style>'); s=s[:i]+'.lnote{margin:18px 0 0;font-size:13px;line-height:1.45;color:#4F5D6A}'+s[i:]
open(O+'index.html','w').write(s)
js=s[s.index('<script>')+8:s.rindex('</script>')]; open(D+'v19/out.js','w').write(js); n=re.findall(r'^(?:async )?(?:function|const|let|class) ([\w$]+)',js,re.M); print('ok',len(s),{x for x in n if n.count(x)>1})
