// virtual clock: real time until __freeze(), then the page only moves when __step(ms) is called
(() => {
  const rNow = performance.now.bind(performance), rDate = Date.now, rRAF = window.requestAnimationFrame.bind(window);
  const rST = window.setTimeout.bind(window), rSI = window.setInterval.bind(window), rCT = window.clearTimeout.bind(window), rCI = window.clearInterval.bind(window);
  // timers created by the network library (lines >= window.__vtRealFrom of index.html) stay on the real clock
  const isLib = () => {
    const from = window.__vtRealFrom; if (!from) return false;
    const ln = (new Error().stack || '').split('\n').slice(2).find(l => l.includes('index.html'));
    const m = ln && ln.match(/index\.html:(\d+):/); return !!(m && +m[1] >= from);
  };
  let frozen = false, vt = 0, d0 = 0, p0 = 0, raf = [], timers = new Map(), tid = 1e6;
  performance.now = () => frozen ? vt : rNow();
  Date.now = () => frozen ? d0 + (vt - p0) : rDate();
  window.requestAnimationFrame = cb => { if (!frozen) return rRAF(cb); raf.push(cb); return 0; };
  window.setTimeout = (f, ms = 0, ...a) => { if (!frozen || isLib()) return rST(f, ms, ...a); const id = ++tid; timers.set(id, { at: vt + ms, f, a }); return id; };
  window.setInterval = (f, ms = 0, ...a) => { if (!frozen || isLib()) return rSI(f, ms, ...a); const id = ++tid; timers.set(id, { at: vt + ms, f, a, every: Math.max(1, ms) }); return id; };
  window.clearTimeout = id => { if (timers.has(id)) timers.delete(id); else rCT(id); };
  window.clearInterval = id => { if (timers.has(id)) timers.delete(id); else rCI(id); };
  window.__freeze = () => { if (frozen) return; p0 = vt = rNow(); d0 = rDate(); frozen = true; rRAF(t => raf.push(() => {})); };
  window.__step = ms => {
    const end = vt + ms;
    for (;;) {
      let best = null, bid = 0;
      for (const [id, t] of timers) if (t.at <= end && (!best || t.at < best.at)) { best = t; bid = id; }
      if (!best) break;
      vt = Math.max(vt, best.at);
      if (best.every) best.at += best.every; else timers.delete(bid);
      try { typeof best.f === 'function' ? best.f(...best.a) : 0; } catch (e) { console.error(e); }
    }
    vt = end;
    // CSS animations + transitions follow the virtual clock too (a new one starts at 0 when first seen)
    if (document.getAnimations) for (const an of document.getAnimations()) {
      if (!an.__vt) { an.__vt = 1; an.__t = 0; try { an.pause(); } catch (e) {} }
      else an.__t += ms;
      try { an.currentTime = an.__t; } catch (e) {}
    }
    const q = raf; raf = [];
    for (const cb of q) try { cb(vt); } catch (e) { console.error(e); }
  };
})();
