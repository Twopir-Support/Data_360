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
    brief: ['Brief me on Maya Brennan', 'Maya Brennan, CFP®, Harborline Wealth Partners. 6 funds opened through her, $14.2M fund assets, $1.1M contributions in 12 months. Priority 86: APP-1042 stalled 9 days on custodian paperwork; attended the Q4 webinar; no meeting for 47 days. One open case on grant timing.', 'Topic TP-01 Advisor Insights · action AFA-09 Prepare meeting brief', 'Sources: Advisor 360 profile, CI-05, APP-1042, case 00042817 · as of today'],
    why: ['Why is she priority 86?', 'Three reasons carry most of the score: (1) an application stalled for 9 days, (2) webinar attendance 6 days ago, (3) 47 days since your last meeting. Business value is high: top 10% of your book by fund assets.', 'Topic TP-01 · action AFA-02 Explain priority score', 'Source: CI-05 priority and reasons · refreshed daily'],
    log: ['Log my call and remind me Friday', 'Ready to save. Call with Maya Brennan, today, subject "APP-1042 paperwork". Task "Check APP-1042 is under review", due Friday, owner Jordan Ellis.', 'Topic TP-03 · actions AFA-07 Log call, AFA-08 Create task', 'Nothing is saved until you confirm.', 'log'],
    adv: ['Which fund should the Okafors choose?', 'I can’t give investment, tax or legal advice or recommend charities. Maya manages the fund’s investments under AEF’s Investment Policy Statement. I can summarise the application or draft a follow-up instead.', 'Guardrail: out of scope (UCA1-BR-02)', 'No action taken'],
    draft: ['Draft follow-up', 'Draft opened in your email (not sent): "Hi Maya, thanks for joining the Q4 webinar. I see the Okafor application is waiting on a signed custodian page. Can I help you close it this week? Jordan"', 'Topic TP-03 · action AFA-06 Draft follow-up email (prompt template PT-03)', 'Draft only. The agent never sends email.'],
    peer: ['Compare to firm peers', 'Maya ranks 2nd of 12 Harborline advisors by fund assets and 1st by engagement in 90 days. Firm momentum is down 12%.', 'Topic TP-01 · action AFA-03 Compare advisor to firm peers', 'Source: CI-02, CI-04 · as of today'],
    status: ['What is missing on the Okafor application?', 'APP-1042 is waiting for your custodian’s account form: page 3 has no signature. Use "Upload signed page" or I can send you a secure re-upload link.', 'Topic TP-05 · actions AFS-01 Verify identity, AFS-02 Get my application status, AFS-03 List missing documents', 'Checked: APP-1042 belongs to you.'],
    ira: ['Can the Okafors give from their IRA?', 'AEF does not accept IRA distributions (RMD or QCD) during the donor’s lifetime. Other assets such as cash and publicly traded securities are accepted.', 'Topic TP-06 · action AFS-04 Answer from AEF program knowledge', 'Source: KN-01 Program Description (approved knowledge)'],
    other: ['Show me Daniel Ortiz’s applications', 'I can only show applications you submitted. If you work with Daniel, he can check his own applications, or I can connect you with an AEF specialist.', 'Guardrail: ownership check failed (UCA2-BR-01)', 'No data shown'],
    human: ['I’d like to talk to a person', 'Connecting you with an AEF specialist now. I’ve shared our conversation so you won’t need to repeat yourself.', 'Topic TP-07 · action AFS-07 Escalate to an AEF specialist', 'Hand-off in business hours; out of hours a case is opened (UCA2-BR-03)'],
    risk: ['Which relationships are at risk?', 'Four: Harborline Wealth Partners (firm momentum down 12%, no firm meeting this quarter); Samuel Greene (no new fund 14 months); Bayview Private Wealth (open complaint); one advisor with two stalled applications.', 'Topic TP-12 · action AFM-02 Find at-risk relationships', 'Sources: CI-04, CI-05, cases · your team only'],
    one: ['Prepare my 1:1 with Jordan', 'Brief (private to you and Jordan): 84% of top-100 advisors contacted in 90 days; two stalled applications resolved this week; Harborline momentum down 12%. Suggested question: "What would help you get the Harborline principals together?"', 'Topic TP-13 · action AFM-04 Prepare 1:1 coaching brief (PT-08)', 'Sources: CI-02, CI-04, CI-05, activities'],
    rank: ['Rank my RMs from best to worst', 'I don’t rank or rate people. I can show each RM’s coverage and results side by side with their definitions, or prepare a coaching brief.', 'Guardrail: no people ratings (UCA5-BR-04)', 'No action taken']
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
          const t = document.getElementById('tasks'); if (t) { const li = document.createElement('li'); li.textContent = 'Check APP-1042 is under review · due Friday (created by AG-01, confirmed by you)'; t.appendChild(li); }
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
    document.getElementById('gw-st').textContent = 'Document received · under AEF review';
    const li = document.querySelector('#gw-steps li.c'); if (li) li.className = 'd';
    up.disabled = true; up.textContent = 'Uploaded';
  });
  // console accept
  const acc = document.getElementById('cs-acc');
  if (acc) acc.addEventListener('click', () => {
    const st = document.getElementById('cs-st'); st.textContent = 'Accepted · Lena Fischer'; st.className = 'pill ok';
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
        msg.textContent = op === 'slack' ? 'Will post to #aef-ops: "' + app + ' · issue and day count only". Click Confirm.' : op === 'esc' ? 'Will escalate ' + app + ' to the operations lead. Click Confirm.' : 'Will send the reviewed note for ' + app + '. Click Confirm.';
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
      n.textContent = k === 'ok' ? 'Approved by Jordan Ellis · sent through the agreed channel' : 'Rejected · advisor not contacted; reason logged';
      card.appendChild(n); card.classList.add('done');
      document.getElementById('apn').textContent = document.querySelectorAll('#apq .box:not(.done)').length;
    });
  }
}
