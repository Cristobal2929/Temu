
(function(){
  const STATE = {
    cpaLink: '#',
    endTs: null,
    spots: 12
  };

  // Load config
  fetch('config.json', {cache:'no-store'}).then(r=>r.json()).then(cfg=>{
    STATE.cpaLink = cfg.cpa_link || '#';
    document.querySelectorAll('.cta-link').forEach(a=> a.href = STATE.cpaLink);
  }).catch(()=>{});

  // Year
  document.getElementById('year').textContent = new Date().getFullYear();

  // Countdown 24h, persisted
  const KEY = 'landing_deadline';
  const saved = localStorage.getItem(KEY);
  let end = saved ? new Date(parseInt(saved,10)) : new Date(Date.now() + 24*60*60*1000);
  if(!saved){ localStorage.setItem(KEY, String(end.getTime())); }
  STATE.endTs = end.getTime();

  function tick(){
    const now = Date.now();
    let diff = Math.max(STATE.endTs - now, 0);
    const h = Math.floor(diff/3600000);
    diff -= h*3600000;
    const m = Math.floor(diff/60000);
    diff -= m*60000;
    const s = Math.floor(diff/1000);
    const pad = n => (n<10?'0':'')+n;
    const el = document.getElementById('countdown');
    if(el) el.textContent = `${pad(h)}:${pad(m)}:${pad(s)}`;
    const pb = document.getElementById('progressBar');
    if(pb){
      const pct = 100 - Math.min(99, ((STATE.endTs - now)/(24*3600000))*100);
      pb.style.width = pct + '%';
    }
    if(STATE.spots>3 && Math.random()<0.002){ // slowly decrease spots
      STATE.spots--;
      const sl = document.getElementById('spotsLeft');
      if(sl) sl.textContent = STATE.spots;
    }
    requestAnimationFrame(()=>setTimeout(tick, 1000));
  }
  tick();

  // Exit intent modal (desktop)
  let shown = false;
  function showModal(){
    if(shown) return;
    shown = true;
    const m = document.getElementById('exitModal');
    if(m){ m.classList.remove('hidden'); m.setAttribute('aria-hidden','false'); }
  }
  document.addEventListener('mouseleave', (e)=>{
    if(e.clientY <= 0) showModal();
  });
  document.getElementById('closeModal')?.addEventListener('click', ()=>{
    const m = document.getElementById('exitModal');
    if(m){ m.classList.add('hidden'); m.setAttribute('aria-hidden','true'); }
  });

})();
