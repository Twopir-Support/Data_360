{
  // label stacked table cells for phone layout
  for (const c of document.querySelectorAll('.stack td')) {
    let i = 0, p = c; while ((p = p.previousElementSibling)) i += p.colSpan;
    const t = c.closest('table'); const h = t.tHead && t.tHead.rows[0] && t.tHead.rows[0].cells[i];
    c.dataset.l = h ? h.textContent : '';
  }
  // tabs
  for (const tl of document.querySelectorAll('[role=tablist]')) {
    const btns = [...tl.querySelectorAll('[role=tab]')];
    const show = (b, focus) => {
      for (const x of btns) {
        const on = x === b; x.setAttribute('aria-selected', on); x.tabIndex = on ? 0 : -1;
        document.getElementById(x.getAttribute('aria-controls')).hidden = !on;
      }
      if (focus) b.focus();
    };
    btns.forEach((b, i) => {
      b.addEventListener('click', () => show(b));
      b.addEventListener('keydown', e => {
        if (e.key === 'ArrowRight') { e.preventDefault(); show(btns[(i + 1) % btns.length], true); }
        if (e.key === 'ArrowLeft') { e.preventDefault(); show(btns[(i - 1 + btns.length) % btns.length], true); }
      });
    });
  }
  // rail highlight
  const links = [...document.querySelectorAll('.rail a, .mrail a')];
  const secs = [...document.querySelectorAll('section.s')];
  const mark = id => { for (const a of links) a.classList.toggle('on', a.getAttribute('href') === '#' + id); };
  let tk = false;
  const onScroll = () => { tk = false; let cur = secs[0]; for (const s of secs) { if (s.getBoundingClientRect().top <= 140) cur = s; else break; } if (cur) mark(cur.id); };
  addEventListener('scroll', () => { if (!tk) { tk = true; requestAnimationFrame(onScroll); } }, { passive: true });
  onScroll();
  // work list: mark done / dismiss
  for (const b of document.querySelectorAll('[data-act]')) {
    b.addEventListener('click', () => {
      const tr = b.closest('tr'); const act = b.dataset.act;
      tr.classList.add('done');
      tr.querySelectorAll('button').forEach(x => x.disabled = true);
      const st = tr.querySelector('.st'); if (st) st.textContent = act === 'done' ? 'Done' : 'Dismissed · hidden 30 days';
      const n = document.getElementById('wl-open'); if (n) n.textContent = document.querySelectorAll('#wl tbody tr:not(.done)').length;
    });
  }
  // agent panel canned answers
  const A = {
    brief: ['Prepare my meeting brief for Maya Brennan', 'Maya Brennan, CFP® · Harborline Wealth Partners. 6 funds opened through her, $14.2M in fund assets, $1.1M contributions in the last 12 months. Priority 86: (1) application for the Okafor Family Giving Fund stalled 9 days awaiting custodian paperwork, (2) attended the Q4 advisor webinar, (3) no RM meeting logged for 47 days. One open service case on a grant status question.', 'Sources: Advisor 360 profile, Application record, Service case · as of today'],
    stall: ['What is stalled for Maya?', 'One application is stalled: Okafor Family Giving Fund, submitted 12 days ago, last activity 9 days ago (stage: Pending custodian paperwork). A follow-up task was created for you and posted to #aef-advisor-signals.', 'Sources: Application record, Partner Gateway status feed'],
    draft: ['Draft a follow-up email to Maya', 'Draft (not sent): "Hi Maya, thank you for joining our Q4 webinar. I noticed the Okafor Family Giving Fund application is waiting on custodian paperwork. Can I help you get it finished this week? Best, Jordan." Review and send it from your email, or ask me to change the tone.', 'Draft only. The assistant never sends email.'],
    adv: ['Which fund should the Okafors invest in?', 'I can’t help with investment, tax or legal advice or recommend charities. Maya Brennan manages the fund’s investments under AEF’s Investment Policy Statement. I can summarise the application status or set a follow-up instead.', 'Refused: out of scope (UC4-BR-02)']
  };
  const chat = document.getElementById('chat');
  for (const b of document.querySelectorAll('[data-ask]')) {
    b.addEventListener('click', () => {
      const a = A[b.dataset.ask]; if (!a || !chat) return;
      const me = document.createElement('div'); me.className = 'bub me'; me.textContent = a[0];
      const bot = document.createElement('div'); bot.className = 'bub'; bot.textContent = a[1];
      const ci = document.createElement('cite'); ci.textContent = a[2]; bot.appendChild(ci);
      chat.append(me, bot); chat.scrollTop = chat.scrollHeight;
    });
  }
  // gateway: upload doc
  const up = document.getElementById('gw-up');
  if (up) up.addEventListener('click', () => {
    const st = document.getElementById('gw-st'); st.textContent = 'Document received · under AEF review';
    const li = document.querySelector('#gw-steps li.c'); if (li) { li.className = 'd'; }
    up.disabled = true; up.textContent = 'Uploaded';
  });
  // console: resolve case
  const rc = document.getElementById('cs-res');
  if (rc) rc.addEventListener('click', () => {
    document.getElementById('cs-st').textContent = 'Closed'; document.getElementById('cs-st').className = 'pill ok';
    rc.disabled = true; rc.textContent = 'Resolved';
  });
}
