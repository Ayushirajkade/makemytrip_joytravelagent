/* text lying on other text inside one element: LAP(element) lists the pairs */
window.LAP = root => {
  const t = [], w = document.createTreeWalker(root, 4), out = new Set();
  while (w.nextNode()){
    const n = w.currentNode, p = n.parentElement;
    if (!n.nodeValue.trim() || p.closest('svg,[aria-hidden=true],.smap')) continue;
    const cs = getComputedStyle(p);
    if (cs.visibility === 'hidden' || +cs.opacity < .1) continue;
    const r = document.createRange(); r.selectNodeContents(n);
    [...r.getClientRects()].forEach(b => { if (b.width > 2) t.push([n.nodeValue.trim().slice(0, 26), b]); });
  }
  t.forEach(([a, x], i) => t.slice(i + 1).forEach(([b, y]) => {
    const ow = Math.min(x.right, y.right) - Math.max(x.left, y.left), oh = Math.min(x.bottom, y.bottom) - Math.max(x.top, y.top);
    if (ow > 4 && oh > 6 && a !== b) out.add(a + ' / ' + b);
  }));
  return [...out];
};
