const DORDER = ['goa','mizoram','kutch','udaipur','kerala','andaman'];
/* v19: sharper photos (with the small local copy behind them), Mizoram, and more local places */
const XIM = __XIM__, LND = __LND__, HI = __HI__, HI1 = {...HI};
['goa','kutch','udaipur','kerala','andaman'].forEach(k => HI[k] = HI[k].map((u, i) => `${u}'),url('trip-media/${k}-0.jpg`));
DX.mizoram = {n:'Mizoram', loc:'North-east India, fly to Aizawl', ims:() => HI1.mizoram, rate:'4.6', revs:'2,140', badge:'Christmas all night', tags:['Carols','Hills','Local food'], fest:'Carols and community feasts, 24–26 Dec', est:149000, wx:'18°C, clear', fly:'5 hr 30 min, one stop', about:'Church choirs, lit-up streets and green hills in the clouds.',
  note:'A Christmas few travellers have seen, but the journey is long and shops close on the 25th.', sum:'Families remember the carol singing and how welcome they felt. Roads are slow and winding, which tired small children.', love:['Carols in every church','Shared Christmas feasts','Cool, clean air'], watch:'Slow mountain roads',
  pl:[['Solomon’s Temple', 0, 'White marble, choirs at Christmas'],['Reiek hill', 1, 'A ridge walk above the clouds'],['Aizawl at night', 3, 'A whole hillside of Christmas lights']], rv:[['Lalrin','With her husband and son','Dec 2025','We came for one carol service and stayed for the feast. Nobody let us leave hungry.']]};
const NEWP = {
  dolphin:{n:'Dolphin boat trip', cat:'Experience', ar:'North Goa', ll:[15.4990,73.7745], when:'Morning', dur:'1.5 hr', cost:2400, t:'👵🧒', d:'Local boatmen take you out from Sinquerim jetty. Dolphins come up most mornings before 10.', how:'₹400 a person · 8 am–5 pm · life jackets for all ages', open:'Closes 5 pm'},
  ferry:{n:'Divar island ferry', cat:'Experience', ar:'Old Goa', ll:[15.5050,73.9080], when:'Morning', dur:'1.5 hr', cost:0, t:'👵🧒', d:'Goans take this free ferry every day. Ten minutes across the river to a quiet island of old houses and fields.', how:'Free on foot · every 20 minutes, 7 am–10 pm', open:'Open all day'},
  pmarket:{n:'Panjim local market', cat:'Market', ar:'Panjim', ll:[15.4975,73.8215], when:'Morning', dur:'1 hr', cost:0, t:'👵', d:'Where Panjim buys its fish, fruit and fresh poi bread. Good for cashews, spices and kokum to take home.', how:'Free · 7 am–8 pm · closed Sundays', open:'Closes 8 pm'},
  spice:{n:'Spice farm and lunch', cat:'Nature', ar:'Old Goa', ll:[15.4400,74.0100], when:'Morning', dur:'2 hr', cost:3000, t:'👵🧒', d:'A shaded walk among pepper, vanilla and cashew trees near Ponda, then a Goan lunch on banana leaves.', how:'₹500 a person, lunch included · 9 am–4 pm', open:'Closes 4 pm'},
  science:{n:'Science park and play area', cat:'Experience', ar:'Panjim', ll:[15.4805,73.8080], when:'Afternoon', dur:'1.5 hr', cost:300, t:'👵🧒', d:'Goa Science Centre has a big garden of things to climb, push and spin, a minute from Miramar beach.', how:'₹50 a person · 10 am–6 pm', open:'Closes 6 pm'},
  kayak:{n:'Mangrove kayaking', cat:'Experience', ar:'Old Goa', ll:[15.5130,73.8700], when:'Morning', dur:'2 hr', cost:6000, t:'', d:'Paddle slowly through the Chorão mangroves with a local guide. Kingfishers, crabs and hardly another boat.', how:'₹1,000 a person · from age 8 · 7 am–10 am', warn:'From age 8', open:'Closes 10 am'},
  ashvem:{n:'Ashvem beach', cat:'Beach', ar:'North Goa', ll:[15.6420,73.7170], when:'Evening', dur:'2 hr', cost:0, t:'👵🧒', d:'Wide, clean and far quieter than Calangute. The river mouth makes warm, shallow pools.', how:'Free · open all day', open:'Open all day'},
  mangeshi:{n:'Mangeshi Temple', cat:'Heritage', ar:'Ponda', ll:[15.4452,73.9677], when:'Morning', dur:'1 hr', cost:0, t:'👵🧒', d:'Goa’s best-loved temple, white and gold beside an old water tank. Go in the morning, when it is cool and quiet.', how:'Free · cover shoulders and knees · shoes off at the door', open:'Open from early morning'},
  shanta:{n:'Shanta Durga Temple', cat:'Heritage', ar:'Ponda', ll:[15.3960,73.9860], when:'Morning', dur:'45 min', cost:0, t:'👵🧒', d:'A calm temple at the foot of a green hill in Kavlem, with a lamp tower and a wide courtyard to sit in.', how:'Free · cover shoulders and knees · shoes off at the door', open:'Open from early morning'},
  braganza:{n:'Braganza House', cat:'Heritage', ar:'South Goa', ll:[15.2640,74.0460], when:'Morning', dur:'1 hr', cost:0, t:'👵', d:'A grand old Goan mansion in Chandor, with a ballroom, chandeliers and family rooms kept as they were.', how:'Donation at the door · shown around by the family', open:'Closes 5 pm'},
  figueiredo:{n:'Figueiredo Mansion', cat:'Heritage', ar:'South Goa', ll:[15.3390,73.9800], when:'Morning', dur:'1 hr', cost:0, t:'👵', d:'A quiet heritage home in Loutolim, full of old furniture and family stories.', how:'Guided visits · call before you go', open:'Closes 5 pm'},
  mog:{n:'Museum of Goa', cat:'Experience', ar:'North Goa', ll:[15.5270,73.8000], when:'Morning', dur:'1.5 hr', cost:600, t:'👵🧒', d:'Bright, playful art about Goa’s sea, boats and people. Children can walk right around it.', how:'₹100 a person · 10 am–6 pm', open:'Closes 6 pm'},
  houses:{n:'Houses of Goa Museum', cat:'Experience', ar:'North Goa', ll:[15.5420,73.8470], when:'Morning', dur:'1 hr', cost:600, t:'🧒', d:'A museum shaped like a ship, about how Goan homes are built.', how:'₹100 a person · closed Mondays', open:'Closes 7 pm'}
};
Object.entries(NEWP).forEach(([k, v]) => { PLACES[k] = v; GAL[k] = HI1.p[k]; GOA.push(k); });
Object.assign(PX, {
  dolphin:{acc:'Seated, with a hand to step on board', kid:'Spotting dolphins from the boat', todo:['Dolphins before 10 am','Fort Aguada from the sea','Life jackets for every age']},
  ferry:{acc:'Flat ramp, ten minutes across', kid:'A real ferry ride', todo:['Ride with the locals','Old houses on Divar island','Tea at the jetty']},
  pmarket:{acc:'Flat and covered, go before 11', kid:'Colours and fresh fruit', todo:['Cashews, spices and kokum','Fresh poi bread','The fish hall in the morning']},
  spice:{acc:'Shaded path with places to sit', kid:'Smell, touch and taste', todo:['Walk among the spice trees','Lunch on banana leaves','Buy spices from the farm']},
  science:{acc:'Garden benches in the shade', kid:'An outdoor play area', todo:['Hands-on garden of science','Swings and spinning discs','Miramar beach next door']},
  kayak:{acc:'You sit low, for two hours', kid:'From age 8', warn:1, todo:['Paddle through the mangroves','Kingfishers and crabs','A guide in every group']},
  ashvem:{acc:'Flat sand, few people', kid:'Warm, shallow pools', todo:['A long quiet walk','Paddle where the river meets the sea','Dinner at a beach shack']},
  mangeshi:{acc:'Level courtyard, shaded places to sit', kid:'A tall lamp tower to spot', todo:['Morning prayers','The seven-storey lamp tower','Flowers and sweets at the gate']},
  shanta:{acc:'Wide, calm courtyard to rest in', kid:'Open space to run about', todo:['The hall with chandeliers','Sit by the temple tank','Quiet lanes around Kavlem']},
  braganza:{acc:'One flight of stairs, then a slow walk', kid:'A real ballroom', todo:['The ballroom and its chandeliers','Old porcelain and carved chairs','Stories from the family']},
  figueiredo:{acc:'A few steps, then a seated tour', kid:'An old house full of stories', todo:['Carved furniture','A garden veranda','Stories from the family']},
  mog:{acc:'Indoors, with places to sit', kid:'Big, bright art to walk around', todo:['Art about the sea and boats','The garden café','Ask about the children’s workshops']},
  houses:{acc:'A narrow spiral stair inside', kid:'A museum shaped like a ship', todo:['Climb the ship-shaped house','See how Goan homes are built','Old doors and windows']}
});
const LOCALK = ['ferry','pmarket','spice','fontainhas','market','dolphin'], WATERK = ['dolphin','ferry','kayak','mandovi'], QUIETK = ['ashvem','ferry','salim','reis','morjim','kayak'];
Object.assign(FIL, {local:k => LOCALK.includes(k), water:k => WATERK.includes(k), quiet:k => QUIETK.includes(k)});
FILN.splice(0, 9, ['all','Everything'], ['kids','Good for kids'], ['elder','Easy for parents'], ['local','Local life'], ['water','Boats and water'], ['beach','Beaches'], ['culture','Churches and forts'], ['quiet','Less known']);
PKG.push(
  {k:'local', n:'Live like a local', tag:'Markets, a ferry, a spice farm and village lanes', list:['pmarket','fontainhas','ferry','bomjesus','spice','market','calangute','dona'], seen:''},
  {k:'boats', n:'Boats and dolphins', tag:'Out on the water, with easy beaches after', list:['dolphin','sinquerim','mandovi','miramar','ferry','se','ashvem','science'], seen:''},
  {k:'unwind', n:'One day to unwind', tag:'A gentle trip with one full day left free', list:['calangute','aguada','fontainhas','mandovi','sinquerim'], seen:''},
  {k:'learn', n:'Little explorers', tag:'Museums, a science park and a ferry', list:['calangute','science','naval','mog','ferry','spice','salim','sinquerim'], seen:''},
  {k:'herit', n:'Temples and palaces', tag:'Old temples, grand homes and a river cruise', list:['calangute','mangeshi','shanta','bomjesus','braganza','figueiredo','mandovi','sinquerim'], seen:''},
  {k:'quiet', n:'Quiet corners', tag:'Empty beaches, village lanes and birdsong', list:['ashvem','ferry','salim','fontainhas','figueiredo','morjim','mandovi'], seen:''});
PKG[2].list = ['calangute','aguada','mandovi','fontainhas','naval','market','mangeshi','bomjesus','sinquerim'];
