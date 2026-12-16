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
  for (const a of links) a.addEventListener('click', () => mark(a.getAttribute('href').slice(1)));
  onScroll();

  // scripted agent conversations: [user text, answer, trace, source, confirm?]
  const A = {
    brief: ['Prepare a call brief for Sarah Chen', 'Sarah Chen, Senior Wealth Advisor, Lakeside Wealth Partners. Advises 11 Donor Funds, $18.4M in fund assets (up 8% on last quarter). Why now: her Chen Family Foundation application (DAP-2026-04471) stopped at step 2 of 4, the Investment Policy Statement, 3 days ago; she viewed the IPS guide 4 times and clicked the Giving Season email; no RM contact in 22 days. Objective: help her finish the application before December 31.', 'Topic TP-01 Advisor Insights · action AFA-09 Prepare meeting brief', 'Sources: Contact, Data Cloud unified profile, Donor Application, Partner Gateway, Marketing Cloud · as of today'],
    why: ['Why is Sarah a priority?', 'High urgency, driven by: (1) a Donor Fund application stopped at step 2 of 4 for 3 days, (2) four views of the IPS guide in 7 days, (3) 22 days without RM contact. Likelihood to fund in 30 days is 78%.', 'Topic TP-01 · action AFA-02 Explain priority score', 'Source: Data Cloud calculated insights and Next Best Action · refreshed daily'],
    log: ['Log a call with Sarah: walked through the IPS step', 'Ready to save. Call with Sarah Chen, today, comments "Walked through the IPS step". Follow-up task "Check DAP-2026-04471 is submitted", due Friday, owner Tom Reyes.', 'Topic TP-03 · actions AFA-07 Log call, AFA-08 Create task', 'Nothing is saved until you confirm.', 'log'],
    adv: ['Which charity should the Chens support?', 'I can’t recommend charities or give investment, tax or legal advice. AEF is cause-neutral. I can summarise the application or draft a follow-up instead.', 'Guardrail: out of scope (UCA1-BR-02)', 'No action taken'],
    draft: ['Draft follow-up', 'Draft opened in your email (not sent): "Hi Sarah, I saw the Chen Family Foundation application is at the Investment Policy Statement step. Can I walk you through it this week so it is in before December 31? Tom"', 'Topic TP-03 · action AFA-06 Draft follow-up email (prompt template PT-03)', 'Draft only. The agent never sends email.'],
    peer: ['Compare to firm peers', 'Sarah has the highest engagement score at Lakeside Wealth Partners (86, last 30 days) and the most Donor Funds advised among the firm’s flagged advisors. Firm contributions are up 5% this quarter.', 'Topic TP-01 · action AFA-03 Compare advisor to firm peers', 'Source: Data Cloud calculated insights, Snowflake · as of today'],
    status: ['What is still missing?', 'Your Chen Family Foundation application (DAP-2026-04471) is at step 2 of 4, Investment Policy Statement. Still needed: choose the investment option, confirm the advisor-managed account details (Lakeside Wealth Partners), and sign the IPS. After that: successor designation, then review and submit.', 'Topic TP-05 · actions AFS-01 Verify identity, AFS-02 Get my application status, AFS-03 List missing documents', 'Checked: DAP-2026-04471 lists you as advisor of record.'],
    ira: ['What is the minimum to open a DAF?', 'Per AEF’s Program Description: initial contribution $25,000; additional contributions $1,000 or more; a $10,000 balance to keep advisor management; minimum grant $250.', 'Topic TP-06 · action AFS-04 Answer from AEF program knowledge', 'Source: KN-01 Program Description (approved knowledge)'],
    other: ['Show me Daniel Ortiz’s application', 'I can only share applications where you are the advisor of record. Daniel can check his own application on Partner Gateway, or I can connect you with an AEF specialist.', 'Guardrail: ownership check returned 0 records (UCA2-BR-01)', 'No data shown'],
    human: ['I’d like to talk to a person', 'Connecting you with an AEF specialist now. I’ve passed along a summary so you won’t need to repeat yourself. Case 00031207 has been opened.', 'Topic TP-07 · action AFS-07 Escalate to an AEF specialist', 'Hand-off in business hours; out of hours a case is opened (UCA2-BR-03)'],
    risk: ['Which relationships are at risk?', 'Three: Priya Raman, Harbor Trust (contributions down 3 quarters, −31%, no call in 60 days); Harbor Trust Private Client (9 applications idle 2+ days, trend ▼ 9%); James Wu, Summit Ridge (Proposal stalled 41 days). All three sit with Ana Patel.', 'Topic TP-12 · action AFM-02 Find at-risk relationships', 'Sources: Snowflake via Data Cloud, opportunities, activity · your team only'],
    one: ['Prepare a coaching brief for Tom Reyes', 'Brief (private to you and Tom): strengths, 14 calls in 7 days, 80% of Next Best Actions accepted, Keystone up 12%. Focus: the Chen Family Foundation application stuck 3 days; Proposal-stage deals average 34 days; Elena Rossi has had no contact in 120 days. Suggested actions: call Sarah Chen today, set a 30-day exit date on Proposal deals, approve the dormant-advisor outreach to Elena.', 'Topic TP-13 · action AFM-04 Prepare coaching brief (PT-08)', 'Sources: activities, opportunities, Next Best Action'],
    rank: ['Rank my RMs from best to worst', 'I don’t rank or rate people. I can show each RM’s pipeline and activity side by side with their definitions, or prepare a coaching brief.', 'Guardrail: no people ratings (UCA5-BR-04)', 'No action taken']
  };
  const add = (box, cls, text) => { const d = document.createElement('div'); d.className = 'bub' + (cls ? ' ' + cls : ''); d.textContent = text; box.appendChild(d); return d; };
  for (const b of document.querySelectorAll('[data-ask]')) {
    b.addEventListener('click', () => {
      const a = A[b.dataset.ask]; const box = document.getElementById(b.dataset.chat); if (!a || !box) return;
      add(box, 'me', a[0]);
      const bot = add(box, '', a[1]);
      const tr = document.createElement('div'); tr.className = 'trace'; tr.textContent = a[2]; bot.appendChild(tr);
      const ci = document.createElement('cite'); ci.textContent = a[3]; bot.appendChild(ci);
      if (a[4] === 'log') {
        const row = document.createElement('div'); row.style.marginTop = '8px';
        const ok = document.createElement('button'); ok.type = 'button'; ok.className = 'btn pri'; ok.textContent = 'Confirm';
        const no = document.createElement('button'); no.type = 'button'; no.className = 'btn'; no.textContent = 'Cancel'; no.style.marginLeft = '6px';
        row.append(ok, no); bot.appendChild(row);
        ok.addEventListener('click', () => {
          ok.disabled = no.disabled = true; ok.textContent = 'Saved';
          const t = document.getElementById('tasks'); if (t) { const li = document.createElement('li'); li.textContent = 'Check DAP-2026-04471 is submitted · due Friday (created by AG-01, confirmed by you)'; t.appendChild(li); }
          add(box, '', 'Call logged and task created.');
          box.scrollTop = box.scrollHeight;
        });
        no.addEventListener('click', () => { ok.disabled = no.disabled = true; add(box, '', 'Cancelled. Nothing was saved.'); box.scrollTop = box.scrollHeight; });
      }
      box.scrollTop = box.scrollHeight;
    });
  }
  // gateway upload
  const up = document.getElementById('gw-up');
  if (up) up.addEventListener('click', () => {
    document.getElementById('gw-st').textContent = 'Step 2 complete · next: successors and grant preferences';
    const li = document.querySelector('#gw-steps li.c'); if (li) li.className = 'd';
    up.disabled = true; up.textContent = 'Step 2 done';
  });
  // console accept
  const acc = document.getElementById('cs-acc');
  if (acc) acc.addEventListener('click', () => {
    const st = document.getElementById('cs-st'); st.textContent = 'Accepted · Lena Park'; st.className = 'pill ok';
    acc.disabled = true; acc.textContent = 'Accepted';
  });
  // ops queue
  const msg = document.getElementById('opsmsg');
  for (const b of document.querySelectorAll('[data-op]')) {
    b.addEventListener('click', () => {
      const tr = b.closest('tr'); const app = tr.cells[0].textContent.split('·')[0].trim();
      const op = b.dataset.op;
      if (b.dataset.armed !== '1') {
        for (const x of tr.querySelectorAll('[data-op]')) { x.dataset.armed = ''; x.textContent = x.dataset.orig || x.textContent; }
        b.dataset.orig = b.textContent; b.dataset.armed = '1'; b.textContent = 'Confirm';
        msg.textContent = op === 'slack' ? 'Will post to #aef-app-ops: "' + app + ' · issue and day count only". Click Confirm.' : op === 'esc' ? 'Will escalate ' + app + ' to the operations lead. Click Confirm.' : 'Will send the reviewed note for ' + app + '. Click Confirm.';
        return;
      }
      b.disabled = true; b.textContent = op === 'slack' ? 'Posted' : op === 'esc' ? 'Escalated' : 'Sent';
      if (op === 'send') { tr.classList.add('done'); tr.querySelectorAll('button').forEach(x => x.disabled = true); }
      msg.textContent = (op === 'slack' ? 'Swarm request posted for ' : op === 'esc' ? 'Escalated ' : 'Follow-up sent for ') + app + '.';
      document.getElementById('opsn').textContent = document.querySelectorAll('#opsq tbody tr:not(.done)').length;
    });
  }
  // approvals
  for (const b of document.querySelectorAll('button[data-ap]')) {
    b.addEventListener('click', () => {
      const card = b.closest('[data-ap]'.replace('[data-ap]', '.box'));
      const k = b.dataset.ap;
      if (k === 'edit') { const p = card.querySelector('p'); p.contentEditable = 'true'; p.focus(); b.textContent = 'Editing…'; return; }
      card.querySelectorAll('button').forEach(x => x.disabled = true);
      const p = card.querySelector('p'); p.contentEditable = 'false';
      const n = document.createElement('p'); n.className = 'small'; n.style.margin = '8px 0 0';
      n.textContent = k === 'ok' ? 'Approved by Tom Reyes · sent through the agreed channel' : 'Rejected · advisor not contacted; reason logged';
      card.appendChild(n); card.classList.add('done');
      document.getElementById('apn').textContent = document.querySelectorAll('#apq .box:not(.done)').length;
    });
  }
}
