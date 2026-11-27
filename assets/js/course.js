/* Small-Scale Landlord Academy: progress tracking, navigation, quizzes, and calculators.
   Plain JavaScript, no libraries. Progress is saved in this browser only (localStorage). */
(function () {
  'use strict';

  var meta = document.querySelector('meta[name="course-base"]');
  var BASE = meta ? meta.getAttribute('content') : '/';
  if (BASE.charAt(BASE.length - 1) !== '/') BASE += '/';

  /* ---------- Course map ---------- */
  var PHASES = ['', 'Phase 1: Getting ready', 'Phase 2: Becoming a property owner', 'Phase 3: Becoming a housing provider', 'Phase 4: Sustaining ownership'];
  var WEEKS = [
    { n: 1, slug: 'week-01-missing-middle', t: 'Housing and the responsible landlord', h: 3, p: 1 },
    { n: 2, slug: 'week-02-financial-readiness', t: 'Household financial readiness', h: 4, p: 1 },
    { n: 3, slug: 'week-03-finding-property', t: 'Finding and evaluating a property', h: 4, p: 2 },
    { n: 4, slug: 'week-04-building-safety-rehab', t: 'Building safety, repairs, and contractors', h: 4, p: 2 },
    { n: 5, slug: 'week-05-financing-pro-forma', t: 'Financing and the pro forma', h: 5, p: 2 },
    { n: 6, slug: 'week-06-operating-numbers', t: 'Operating costs, reserves, taxes, insurance', h: 4, p: 2 },
    { n: 7, slug: 'week-07-nc-law-fair-housing', t: 'NC law and fair housing', h: 4, p: 3 },
    { n: 8, slug: 'week-08-rent-screening-subsidies', t: 'Rent setting, screening, and subsidies', h: 4, p: 3 },
    { n: 9, slug: 'week-09-leases-technology', t: 'Leases, move-in, and technology', h: 3, p: 3 },
    { n: 10, slug: 'week-10-systems-operations', t: 'Property operations', h: 4, p: 3 },
    { n: 11, slug: 'week-11-housing-stability', t: 'Housing stability and eviction', h: 4, p: 3 },
    { n: 12, slug: 'week-12-stewardship-capstone', t: 'Long-term stewardship and capstone', h: 5, p: 4 }
  ];
  var PASS = 0.8;

  /* ---------- Storage (falls back to memory if the browser blocks it) ---------- */
  var mem = {};
  function load() { try { return JSON.parse(window.localStorage.getItem('sla-progress')) || {}; } catch (e) { return mem; } }
  function save(o) { mem = o; try { window.localStorage.setItem('sla-progress', JSON.stringify(o)); } catch (e) { /* in-memory only */ } }
  function setKey(k, v) { var o = load(); o[k] = v; save(o); }

  /* ---------- Helpers ---------- */
  function el(tag, cls, html) { var e = document.createElement(tag); if (cls) e.className = cls; if (html != null) e.innerHTML = html; return e; }
  function money(x) { var n = Math.round(x); return (n < 0 ? '-$' : '$') + Math.abs(n).toLocaleString('en-US'); }
  function pct(x, d) { return (x * 100).toFixed(d == null ? 1 : d) + '%'; }
  function pad(n) { return (n < 10 ? '0' : '') + n; }
  function weekUrl(w) { return BASE + 'modules/' + w.slug + '.html'; }
  function quizId(n) { return 'week' + pad(n); }
  function pmt(loan, annualRate, years) { var r = annualRate / 12, n = years * 12; if (r === 0) return loan / n; return loan * r / (1 - Math.pow(1 + r, -n)); }
  function weekDone(o, n) { return !!o['done' + n]; }
  function bestScore(o, id) { return o['quiz_' + id]; }

  /* ---------- Module header strip and previous/next navigation ---------- */
  function initModuleNav() {
    var box = document.querySelector('.module-nav');
    if (!box) return;
    var n = parseInt(box.getAttribute('data-week'), 10), w = WEEKS[n - 1];
    if (!w) return;
    var o = load();
    var top = el('div', 'module-top', '<b>Week ' + n + ' of ' + WEEKS.length + '</b> &nbsp;|&nbsp; ' + PHASES[w.p] + ' &nbsp;|&nbsp; about ' + w.h + ' hours' +
      '<div class="bar"><span style="width:' + Math.round(n / WEEKS.length * 100) + '%"></span></div>');
    var h1 = document.querySelector('.main-content h1');
    if (h1 && h1.parentNode) h1.parentNode.insertBefore(top, h1);

    var wrap = el('div', 'module-nav-box');
    var row = el('label', 'complete-row');
    var cb = el('input'); cb.type = 'checkbox'; cb.checked = weekDone(o, n);
    cb.addEventListener('change', function () { setKey('done' + n, cb.checked); });
    row.appendChild(cb); row.appendChild(document.createTextNode('I have finished this week’s lesson, exercises, and assessment'));
    wrap.appendChild(row);
    var pn = el('div', 'pn');
    if (n > 1) { var p = WEEKS[n - 2]; pn.appendChild(el('a', 'prev', '<small>Previous</small>Week ' + p.n + ': ' + p.t)).href = weekUrl(p); }
    else { pn.appendChild(el('a', 'prev', '<small>Back to</small>Course home')).href = BASE; }
    if (n < WEEKS.length) { var x = WEEKS[n]; pn.appendChild(el('a', 'next', '<small>Next</small>Week ' + x.n + ': ' + x.t)).href = weekUrl(x); }
    else { pn.appendChild(el('a', 'next', '<small>Next</small>Final exam and certificate')).href = BASE + 'assessments/final-exam.html'; }
    wrap.appendChild(pn);
    box.appendChild(wrap);
  }

  /* ---------- Home dashboard ---------- */
  function initDashboard() {
    var d = document.getElementById('dashboard');
    if (!d) return;
    var o = load(), done = 0, next = null;
    WEEKS.forEach(function (w) { if (weekDone(o, w.n)) done++; else if (!next) next = w; });
    var prog = el('div', 'dash-progress');
    prog.innerHTML = '<b>Your progress:</b> ' + done + ' of ' + WEEKS.length + ' weeks complete' +
      '<div class="bar green"><span style="width:' + Math.round(done / WEEKS.length * 100) + '%"></span></div>' +
      (next ? '<a href="' + weekUrl(next) + '">' + (done ? 'Continue with' : 'Start with') + ' Week ' + next.n + ': ' + next.t + '</a>'
            : '<a href="' + BASE + 'assessments/final-exam.html">All weeks complete. Take the final exam.</a>') +
      '<div style="font-size:12px;color:#595959;margin-top:6px">Progress is saved in this browser on this device. It is not sent anywhere.</div>';
    d.appendChild(prog);
    for (var p = 1; p <= 4; p++) {
      d.appendChild(el('div', 'phase-title', PHASES[p]));
      var grid = el('div', 'cards');
      WEEKS.forEach(function (w) {
        if (w.p !== p) return;
        var isDone = weekDone(o, w.n), sc = bestScore(o, quizId(w.n));
        var a = el('a', 'card' + (isDone ? ' done' : ''));
        a.href = weekUrl(w);
        a.innerHTML = '<span class="status' + (isDone ? '' : ' pending') + '">' + (isDone ? 'Complete' : '') + '</span>' +
          '<div class="meta">Week ' + w.n + ' | ' + w.h + ' hours</div><div class="name">' + w.t + '</div>' +
          '<div class="desc">' + (sc != null ? 'Assessment best score: ' + Math.round(sc * 100) + '%' : 'Assessment not yet taken') + '</div>';
        grid.appendChild(a);
      });
      d.appendChild(grid);
    }
  }

  /* ---------- Quizzes ---------- */
  function initQuizzes() {
    var data = window.SLA_QUIZZES || {};
    Array.prototype.forEach.call(document.querySelectorAll('.quiz'), function (host) {
      var id = host.getAttribute('data-quiz'), quiz = data[id];
      if (!quiz) { host.textContent = 'Assessment not found.'; return; }
      renderQuiz(host, id, quiz);
    });
  }
  function renderQuiz(host, id, quiz) {
    host.innerHTML = '';
    var exam = quiz.mode === 'exam', graded = quiz.pass !== false;
    var box = el('div', 'quiz-box');
    box.appendChild(el('h4', null, quiz.title));
    var status = el('div', 'quiz-status');
    box.appendChild(status);
    var answers = [], qEls = [];
    function answered() { return answers.filter(function (a) { return a != null; }).length; }
    function updateStatus() {
      var prev = bestScore(load(), id);
      status.textContent = answered() + ' of ' + quiz.questions.length + ' questions answered' + (prev != null ? ' | Best score so far: ' + Math.round(prev * 100) + '%' : '');
    }
    function reveal(i) {
      var q = quiz.questions[i], qe = qEls[i], labels = qe.querySelectorAll('label');
      Array.prototype.forEach.call(labels, function (lab) {
        var k = parseInt(lab.getAttribute('data-k'), 10);
        lab.querySelector('input').disabled = true;
        if (k === q[2]) lab.classList.add('right'); else if (k === answers[i]) lab.classList.add('wrong');
      });
      var ok = answers[i] === q[2];
      qe.appendChild(el('div', 'why', '<b class="' + (ok ? 'ok' : 'no') + '">' + (ok ? 'Correct.' : 'Not quite.') + '</b> ' + q[3]));
    }
    function shuffled(n) { var a = [], i, j, t; for (i = 0; i < n; i++) a.push(i); for (i = n - 1; i > 0; i--) { j = Math.floor(Math.random() * (i + 1)); t = a[i]; a[i] = a[j]; a[j] = t; } return a; }
    quiz.questions.forEach(function (q, i) {
      var qe = el('div', 'q');
      qe.appendChild(el('div', 'stem', (i + 1) + '. ' + q[0]));
      shuffled(q[1].length).forEach(function (k) {
        var opt = q[1][k], lab = el('label'), inp = el('input');
        lab.setAttribute('data-k', k);
        inp.type = 'radio'; inp.name = id + '_' + i; inp.value = k;
        inp.addEventListener('change', function () {
          answers[i] = k; updateStatus();
          if (!exam) { reveal(i); if (answered() === quiz.questions.length) finish(); }
        });
        lab.appendChild(inp); lab.appendChild(document.createTextNode(opt));
        qe.appendChild(lab);
      });
      answers.push(null); qEls.push(qe); box.appendChild(qe);
    });
    var scoreEl = el('div', 'quiz-score'); scoreEl.style.display = 'none'; box.appendChild(scoreEl);
    var actions = el('div', 'quiz-actions');
    if (exam) {
      var submit = el('button', null, 'Submit exam');
      submit.addEventListener('click', function () {
        if (answered() < quiz.questions.length) { scoreEl.style.display = 'block'; scoreEl.className = 'quiz-score fail'; scoreEl.textContent = 'Please answer every question before submitting. ' + (quiz.questions.length - answered()) + ' remaining.'; return; }
        quiz.questions.forEach(function (q, i) { reveal(i); }); submit.disabled = true; finish();
      });
      actions.appendChild(submit);
    }
    var retry = el('button', 'secondary', 'Start over');
    retry.addEventListener('click', function () { renderQuiz(host, id, quiz); });
    actions.appendChild(retry); box.appendChild(actions);
    function finish() {
      var right = 0; quiz.questions.forEach(function (q, i) { if (answers[i] === q[2]) right++; });
      var s = right / quiz.questions.length, o = load(), prev = o['quiz_' + id];
      if (prev == null || s > prev) o['quiz_' + id] = s;
      o['last_' + id] = s; save(o);
      scoreEl.style.display = 'block';
      var msg = 'Score: ' + right + ' of ' + quiz.questions.length + ' (' + Math.round(s * 100) + '%). ';
      if (!graded) { scoreEl.className = 'quiz-score'; msg += 'This baseline is not graded. Your result is saved so you can compare it with your final exam.'; }
      else if (s >= PASS) { scoreEl.className = 'quiz-score pass'; msg += 'You met the 80% standard.'; }
      else { scoreEl.className = 'quiz-score fail'; msg += 'The standard is 80%. Review the explanations and the lesson, then choose Start over.'; }
      scoreEl.textContent = msg; updateStatus();
    }
    updateStatus();
    host.appendChild(box);
  }

  /* ---------- Calculators ---------- */
  // Field: [id, label, min, max, step, default, type('$'|'%'|'n'), hint]
  var TOOLS = {
    affordability: {
      title: 'Can I afford to become an owner-occupant landlord?',
      sub: 'A first look at household affordability. Move the sliders or load a case study.',
      fields: [
        ['piti', 'Mortgage payment: principal, interest, taxes, insurance, mortgage insurance', 500, 6000, 25, 2035, '$'],
        ['rent', 'Monthly rent you expect to collect from the other unit or units', 0, 6000, 25, 1050, '$'],
        ['opex', 'Other monthly operating costs (repairs, utilities you pay, lawn, pest)', 0, 1500, 10, 290, '$'],
        ['res', 'Monthly deposit to your capital reserve', 0, 1500, 10, 350, '$'],
        ['now', 'What you pay for housing now', 0, 4000, 25, 1275, '$'],
        ['vac', 'Vacancy and collection loss', 0, 0.2, 0.01, 0.06, '%']
      ],
      presets: { 'Case A: Tasha': { piti: 2035, rent: 1050, opex: 290, res: 350, now: 1275, vac: 0.06 }, 'Case B: Whitfields (ADU only)': { piti: 900, rent: 1150, opex: 100, res: 90, now: 0, vac: 0.05 }, 'Case C: Okafors': { piti: 4140, rent: 2400, opex: 610, res: 700, now: 1900, vac: 0.07 } },
      calc: function (v) {
        var net = v.piti + v.opex + v.res - v.rent * (1 - v.vac), diff = v.now - net, empty = v.piti + v.opex + v.res;
        return { results: [['Net monthly housing cost to you', money(net)], [diff >= 0 ? 'Monthly savings compared with now' : 'Added monthly cost compared with now', money(Math.abs(diff)), diff >= 0 ? 'good' : 'bad'], ['Cost in a month with no rent at all', money(empty)]],
          bars: [['What you pay now', v.now, 'grey'], ['Projected net housing cost', Math.max(net, 0), '']],
          note: 'If the rental produced no income for a month, your housing and operating costs would be <b>' + money(empty) + '</b>. Could your household carry that for three months? This first look leaves out closing costs, repairs at purchase, and taxes. The full pro forma spreadsheet covers them.' };
      }
    },
    cashtoclose: {
      title: 'Loan payment and cash to close',
      sub: 'Estimates your payment, the cash you need at closing, and what is left afterward. Confirm every figure with a Loan Estimate.',
      fields: [
        ['price', 'Purchase price', 80000, 800000, 1000, 245000, '$'],
        ['down', 'Down payment', 0, 0.25, 0.005, 0.035, '%1', 'FHA minimum 3.5%; conventional owner-occupied 2 to 4 units minimum 5% (2026)'],
        ['rate', 'Interest rate', 0.03, 0.10, 0.00125, 0.0675, '%3'],
        ['ufmi', 'Upfront mortgage insurance added to loan', 0, 0.02, 0.0025, 0.0175, '%2', 'FHA 1.75%; enter 0 for conventional'],
        ['mi', 'Annual mortgage insurance rate', 0, 0.015, 0.0005, 0.0055, '%2'],
        ['tax', 'Property tax per year', 0, 12000, 50, 2650, '$'],
        ['ins', 'Insurance per year', 0, 8000, 50, 1750, '$'],
        ['close', 'Closing costs and prepaid items (share of price)', 0, 0.06, 0.0025, 0.03, '%2'],
        ['fix', 'Repairs and move-in costs right after closing', 0, 100000, 250, 3500, '$'],
        ['credit', 'Seller credits and down payment assistance', 0, 30000, 250, 3000, '$'],
        ['sav', 'Your total savings today', 0, 150000, 500, 27000, '$']
      ],
      presets: { 'Case A: Tasha (FHA)': { price: 245000, down: 0.035, rate: 0.0675, ufmi: 0.0175, mi: 0.0055, tax: 2650, ins: 1750, close: 0.03, fix: 3500, credit: 3000, sav: 27000 }, 'Case C: Okafors (conventional renovation loan)': { price: 505000, down: 0.05, rate: 0.07, ufmi: 0, mi: 0.007, tax: 4600, ins: 3400, close: 0.025, fix: 0, credit: 0, sav: 62000 } },
      calc: function (v) {
        var dp = v.price * v.down, base = v.price - dp, loan = base * (1 + v.ufmi), pi = pmt(loan, v.rate, 30), mi = base * v.mi / 12, piti = pi + mi + v.tax / 12 + v.ins / 12;
        var cash = dp + v.price * v.close + v.fix - v.credit, left = v.sav - cash, months = left / piti;
        return { results: [['Loan amount', money(loan)], ['Principal and interest', money(pi)], ['Total monthly payment (PITI + MI)', money(piti)], ['Cash needed to close and move in', money(cash)], ['Savings left afterward', money(left), left >= 0 ? '' : 'bad'], ['Months of payments in reserve', left > 0 ? months.toFixed(1) : '0', months >= 3 ? 'good' : 'bad']],
          note: 'Cash to close = down payment ' + money(dp) + ' + closing costs ' + money(v.price * v.close) + ' + repairs ' + money(v.fix) + ' - credits ' + money(v.credit) + '. This course recommends at least <b>three months</b> of the full payment left in savings after closing, in addition to a starting capital reserve.' };
      }
    },
    twotests: {
      title: 'The lender’s test and your household’s test',
      sub: 'A lender asks whether you qualify. Your household has to ask whether the purchase is affordable. The answers can differ.',
      fields: [
        ['inc', 'Gross monthly household income', 1500, 20000, 50, 5333, '$'],
        ['debts', 'Monthly debt payments (car, student loans, cards)', 0, 4000, 10, 520, '$'],
        ['piti', 'Total monthly mortgage payment (PITI + MI)', 500, 6000, 25, 2035, '$'],
        ['rent', 'Rent from the other unit or units', 0, 6000, 25, 1050, '$'],
        ['credit', 'Share of rent the lender counts', 0, 1, 0.05, 0.75, '%0'],
        ['opres', 'Operating costs plus reserve deposit you will actually pay', 0, 2500, 10, 640, '$'],
        ['vac', 'Vacancy and collection loss', 0, 0.2, 0.01, 0.06, '%']
      ],
      presets: { 'Case A: Tasha': { inc: 5333, debts: 520, piti: 2035, rent: 1050, credit: 0.75, opres: 640, vac: 0.06 }, 'Case C: Okafors': { inc: 9333, debts: 900, piti: 4140, rent: 2400, credit: 0.75, opres: 1310, vac: 0.07 } },
      calc: function (v) {
        var q = v.inc + v.rent * v.credit, front = v.piti / q, back = (v.piti + v.debts) / q;
        var net = v.piti + v.opres - v.rent * (1 - v.vac), share = net / v.inc, worst = (v.piti + v.opres) / v.inc;
        return { groups: [['Lender view (qualification)', [['Qualifying income with rent credit', money(q)], ['Housing ratio', pct(front, 0)], ['Total debt-to-income ratio', pct(back, 0), back <= 0.45 ? '' : 'bad']]],
          ['Household view (affordability)', [['Net monthly housing cost', money(net)], ['Share of your own gross income', pct(share, 0), share <= 0.33 ? 'good' : 'bad'], ['Share if the rental sits empty', pct(worst, 0), worst <= 0.5 ? '' : 'bad']]]],
          note: 'Lenders set their own ratio limits by program and credit profile, and approval at a high ratio is common. The lender’s calculation ignores your repair costs and reserves. The household view includes them. If the two views disagree, trust the household view.' };
      }
    },
    threemeasures: {
      title: 'Three measures of the same property',
      sub: 'Household affordability, actual rental cash flow, and stabilized investment performance answer different questions.',
      fields: [
        ['price', 'Purchase price (or total cost including rehab)', 80000, 800000, 1000, 245000, '$'],
        ['units', 'Number of units', 2, 4, 1, 2, 'n'],
        ['mkt', 'Market rent per unit, per month', 400, 2500, 25, 1250, '$'],
        ['act', 'Rent you will actually collect in total, per month', 0, 7500, 25, 1050, '$'],
        ['debt', 'Monthly principal, interest, and mortgage insurance', 300, 5500, 10, 1668.64, '$'],
        ['tax', 'Property tax per year', 0, 12000, 50, 2650, '$'],
        ['ins', 'Insurance per year', 0, 8000, 50, 1750, '$'],
        ['rep', 'Repairs and maintenance (share of market rent)', 0, 0.15, 0.01, 0.06, '%0'],
        ['oth', 'Other operating costs per month (utilities, lawn, pest, fees)', 0, 800, 5, 140, '$'],
        ['res', 'Capital reserve deposit per month', 0, 1500, 10, 350, '$'],
        ['vac', 'Vacancy and collection loss', 0, 0.2, 0.01, 0.06, '%']
      ],
      presets: { "Case A: Tasha's duplex": { price: 245000, units: 2, mkt: 1250, act: 1050, debt: 1668.64, tax: 2650, ins: 1750, rep: 0.06, oth: 140, res: 350, vac: 0.06 }, 'Case C: Okafor fourplex': { price: 505000, units: 4, mkt: 1150, act: 2400, debt: 3471.64, tax: 4600, ins: 3400, rep: 0.07, oth: 290, res: 700, vac: 0.07 } },
      calc: function (v) {
        var gprS = v.mkt * v.units * 12, opex = v.tax + v.ins + gprS * v.rep + v.oth * 12, ds = v.debt * 12;
        var noiS = gprS * (1 - v.vac) - opex, noiA = v.act * 12 * (1 - v.vac) - opex;
        var net = -(noiA - v.res * 12 - ds) / 12, piti = v.debt + v.tax / 12 + v.ins / 12;
        var groups = [['1. Household affordability (you live in one unit)', [['Net monthly housing cost to you', money(net)]]],
          ['2. Actual rental cash flow (first year)', [['Rent collected after vacancy', money(v.act * 12 * (1 - v.vac)) + ' / yr'], ['Operating expenses, whole building', money(opex) + ' / yr'], ['Cash flow after reserves and debt', money(noiA - v.res * 12 - ds) + ' / yr', (noiA - v.res * 12 - ds) >= 0 ? 'good' : 'bad']]],
          ['3. Stabilized investment performance (all units at market rent)', [['Net operating income, before reserves', money(noiS) + ' / yr'], ['Capitalization rate', pct(noiS / v.price, 1)], ['Debt service coverage ratio', (noiS / ds).toFixed(2) + 'x', noiS / ds >= 1.2 ? 'good' : (noiS / ds < 1 ? 'bad' : '')], ['Cash flow after reserves and debt', money(noiS - v.res * 12 - ds) + ' / yr']]]];
        var note = 'Net operating income (NOI) here follows the conventional definition: income after vacancy and operating expenses, <b>before</b> capital reserves and before the mortgage. Cap rate and DSCR use that figure. Reserves are subtracted afterward.';
        if (v.units >= 3) { var ok = v.mkt * v.units * 0.75 >= piti; note += ' FHA self-sufficiency check for 3 and 4 units: 75% of market rent from all units is ' + money(v.mkt * v.units * 0.75) + ' against a payment of ' + money(piti) + ': <b>' + (ok ? 'passes' : 'does not pass') + '</b> (simplified).'; }
        return { groups: groups, note: note };
      }
    },
    reserve: {
      title: 'Capital reserve builder',
      sub: 'How much to set aside each month so that replacements are paid from savings. Costs are placeholders: enter local quotes.',
      fields: [
        ['roofc', 'Roof: replacement cost', 0, 40000, 250, 11000, '$'], ['roofy', 'Roof: years of life remaining', 1, 30, 1, 9, 'n'],
        ['hvacc', 'Heating and cooling, all units: replacement cost', 0, 40000, 250, 14000, '$'], ['hvacy', 'Heating and cooling: years remaining', 1, 25, 1, 6, 'n'],
        ['whc', 'Water heaters, all units: replacement cost', 0, 8000, 50, 3200, '$'], ['why', 'Water heaters: years remaining', 1, 15, 1, 3, 'n'],
        ['appc', 'Appliances, all units: replacement cost', 0, 15000, 100, 4200, '$'], ['appy', 'Appliances: years remaining', 1, 15, 1, 7, 'n'],
        ['extc', 'Exterior paint, siding, gutters: cost', 0, 30000, 250, 6500, '$'], ['exty', 'Exterior: years remaining', 1, 20, 1, 5, 'n'],
        ['intc', 'Flooring and other interior replacements: cost', 0, 30000, 250, 6000, '$'], ['inty', 'Interior: years remaining', 1, 20, 1, 8, 'n'],
        ['bal', 'Reserve balance you have today', 0, 50000, 250, 3000, '$']
      ],
      presets: {},
      calc: function (v) {
        var items = [[v.roofc, v.roofy], [v.hvacc, v.hvacy], [v.whc, v.why], [v.appc, v.appy], [v.extc, v.exty], [v.intc, v.inty]];
        var yr = 0, soon = 0; items.forEach(function (i) { yr += i[0] / i[1]; if (i[1] <= 3) soon += i[0]; });
        var gap = Math.max(soon - v.bal, 0);
        return { results: [['Monthly reserve deposit needed', money(yr / 12)], ['Annual reserve deposit needed', money(yr)], ['Replacements due within 3 years', money(soon)], ['Shortfall against today’s balance', money(gap), gap > 0 ? 'bad' : 'good']],
          note: 'Each line divides today’s replacement cost by the years remaining. The spreadsheet version adds inflation and more components. A shortfall on items due within three years is a reason to negotiate price, finance the repair at purchase, or save faster.' };
      }
    },
    rentsetting: {
      title: 'Rent setting: market, cost, affordability, and turnover',
      sub: 'Compare a proposed rent with what a household must earn to afford it, and weigh a rent increase against the cost of turnover.',
      fields: [
        ['rent', 'Proposed monthly rent', 400, 3000, 25, 1250, '$'],
        ['util', 'Tenant-paid utilities (estimate)', 0, 500, 10, 160, '$'],
        ['cur', 'Current rent (for an existing tenant)', 400, 3000, 25, 1050, '$'],
        ['turn', 'Turnover cost: cleaning, repairs, advertising, screening', 0, 6000, 50, 1400, '$'],
        ['weeks', 'Weeks vacant during turnover', 0, 16, 1, 4, 'n'],
        ['chance', 'Chance the tenant leaves because of the increase', 0, 1, 0.05, 0.4, '%0']
      ],
      presets: { "Case A: Mr. Alvarez's unit": { rent: 1250, util: 160, cur: 1050, turn: 1400, weeks: 4, chance: 0.4 }, 'Case C: phased increase': { rent: 950, util: 150, cur: 800, turn: 1800, weeks: 5, chance: 0.2 } },
      calc: function (v) {
        var need = (v.rent + v.util) / 0.30 * 12, wage = need / 2080, gain = (v.rent - v.cur) * 12;
        var lossIfLeave = v.turn + v.rent * 12 / 52 * v.weeks, expected = gain - v.chance * lossIfLeave, breakeven = (v.rent - v.cur) > 0 ? lossIfLeave / (v.rent - v.cur) : 0;
        return { groups: [['Affordability', [['Household income needed (rent and utilities at 30% of income)', money(need) + ' / yr'], ['Equivalent full-time hourly wage', '$' + wage.toFixed(2)]]],
          ['Increase versus turnover', [['Added rent in a year if the tenant stays', money(gain)], ['Cost if the tenant leaves', money(lossIfLeave)], ['Months of higher rent needed to recover a turnover', breakeven ? breakeven.toFixed(1) : 'n/a'], ['Expected first-year result of the increase', money(expected), expected >= 0 ? 'good' : 'bad']]]],
          note: 'The 30% standard is a common affordability benchmark, not a law. Compare the income needed with what jobs in your neighborhood pay. The turnover comparison is a rough expected-value estimate: your judgment about the tenant and the market matters more than the formula.' };
      }
    },
    evictioncost: {
      title: 'Filing for eviction versus a repayment agreement',
      sub: 'Compares the likely financial result of two responses to unpaid rent. It cannot measure the cost to the tenant’s household.',
      fields: [
        ['rent', 'Monthly rent', 400, 3000, 25, 1050, '$'],
        ['owed', 'Rent owed today', 0, 12000, 50, 1575, '$'],
        ['fees', 'Court filing and service fees (confirm with your clerk)', 0, 500, 5, 130, '$'],
        ['weeks', 'Weeks from filing to regaining the unit', 2, 16, 1, 5, 'n'],
        ['collect', 'Chance of collecting a money judgment', 0, 1, 0.05, 0.15, '%0'],
        ['turn', 'Turnover cost after the tenant leaves', 0, 6000, 50, 1600, '$'],
        ['vac', 'Weeks vacant before a new tenant pays', 0, 16, 1, 4, 'n'],
        ['plan', 'Chance the tenant completes a repayment plan', 0, 1, 0.05, 0.7, '%0'],
        ['aid', 'Rental assistance expected toward the balance', 0, 6000, 50, 500, '$']
      ],
      presets: { 'Case A: Mr. Alvarez, month 14': { rent: 1050, owed: 1575, fees: 130, weeks: 5, collect: 0.15, turn: 1600, vac: 4, plan: 0.7, aid: 500 } },
      calc: function (v) {
        var wk = v.rent * 12 / 52, lostDuring = wk * v.weeks, evTotal = v.owed + lostDuring + v.fees, evLoss = evTotal * (1 - v.collect) + v.turn + wk * v.vac;
        var remaining = Math.max(v.owed - v.aid, 0), planLoss = (1 - v.plan) * (remaining + evLoss);
        return { results: [['Expected loss if you file now', money(evLoss), 'bad'], ['Expected loss with a repayment plan', money(planLoss), planLoss < evLoss ? 'good' : 'bad'], ['Difference in favor of ' + (planLoss < evLoss ? 'the repayment plan' : 'filing'), money(Math.abs(evLoss - planLoss))]],
          note: 'Filing path: rent owed, rent lost while the case proceeds, and fees, reduced by the chance of collecting, plus turnover and vacancy. Repayment path: nothing lost if the plan succeeds; if it fails, the remaining balance plus the cost of filing later. The comparison leaves out what an eviction record costs the tenant and what a stable tenancy is worth to the building.' };
      }
    }
  };

  function fmtField(v, type) {
    if (type === '$') return money(v);
    if (type === 'n') return String(v);
    var d = type.length > 1 ? parseInt(type.charAt(1), 10) : 0;
    return pct(v, d);
  }
  function initTools() {
    Array.prototype.forEach.call(document.querySelectorAll('.tool'), function (host) {
      var key = host.getAttribute('data-tool'), def = TOOLS[key];
      if (!def) return;
      var box = el('div', 'tool-box'), vals = {}, inputs = {}, outs = {};
      box.appendChild(el('h4', null, def.title)); box.appendChild(el('p', 'sub', def.sub));
      var pre = el('div', 'tool-presets');
      Object.keys(def.presets).forEach(function (name) {
        var b = el('button', null, 'Load ' + name); b.type = 'button';
        b.addEventListener('click', function () { apply(def.presets[name]); });
        pre.appendChild(b);
      });
      var reset = el('button', 'tool-reset', 'Reset'); reset.type = 'button';
      reset.addEventListener('click', function () { var o = {}; def.fields.forEach(function (f) { o[f[0]] = f[5]; }); apply(o); });
      pre.appendChild(reset); box.appendChild(pre);
      def.fields.forEach(function (f) {
        vals[f[0]] = f[5];
        var wrap = el('div', 'field'), row = el('div', 'row'), lab = el('label', null, f[1]), out = el('span', 'val');
        var inp = el('input'); inp.type = 'range'; inp.min = f[2]; inp.max = f[3]; inp.step = f[4]; inp.value = f[5];
        inp.id = 'tool_' + key + '_' + f[0]; lab.setAttribute('for', inp.id);
        inp.addEventListener('input', function () { vals[f[0]] = parseFloat(inp.value); out.textContent = fmtField(vals[f[0]], f[6]); update(); });
        row.appendChild(lab); row.appendChild(out); wrap.appendChild(row); wrap.appendChild(inp);
        if (f[7]) wrap.appendChild(el('div', 'hint', f[7]));
        inputs[f[0]] = inp; outs[f[0]] = [out, f[6]]; box.appendChild(wrap);
      });
      var res = el('div'), note = el('div', 'tool-note');
      box.appendChild(res); box.appendChild(note);
      function tiles(list) { var g = el('div', 'results'); list.forEach(function (r) { g.appendChild(el('div', 'result' + (r[2] ? ' ' + r[2] : ''), '<div class="rl">' + r[0] + '</div><div class="rv">' + r[1] + '</div>')); }); return g; }
      function update() {
        var r = def.calc(vals); res.innerHTML = '';
        if (r.groups) r.groups.forEach(function (g) { res.appendChild(el('div', 'group-title', g[0])); var t = tiles(g[1]); t.style.borderTop = '0'; t.style.marginTop = '0'; t.style.paddingTop = '0'; res.appendChild(t); });
        if (r.results) res.appendChild(tiles(r.results));
        if (r.bars) { var max = 1; r.bars.forEach(function (b) { if (b[1] > max) max = b[1]; }); r.bars.forEach(function (b) { res.appendChild(el('div', 'hint', b[0] + ': ' + money(b[1]))); res.appendChild(el('div', 'bar ' + b[2], '<span style="width:' + Math.round(b[1] / max * 100) + '%"></span>')); }); }
        note.innerHTML = r.note || '';
      }
      function apply(o) { Object.keys(o).forEach(function (k) { if (inputs[k]) { vals[k] = o[k]; inputs[k].value = o[k]; } }); def.fields.forEach(function (f) { outs[f[0]][0].textContent = fmtField(vals[f[0]], f[6]); }); update(); }
      apply({});
      var preset = host.getAttribute('data-preset');
      if (preset && def.presets[preset]) apply(def.presets[preset]);
      host.appendChild(box);
    });
  }

  /* ---------- Binder checklist ---------- */
  function initBinder() {
    var host = document.getElementById('binder');
    if (!host) return;
    var items = Array.prototype.slice.call(host.querySelectorAll('li')), o = load(), box = el('div', 'checklist');
    items.forEach(function (li, i) {
      var lab = el('label'), cb = el('input'); cb.type = 'checkbox'; cb.checked = !!o['binder' + i];
      cb.addEventListener('change', function () { setKey('binder' + i, cb.checked); });
      lab.appendChild(cb); lab.appendChild(document.createTextNode(li.textContent)); box.appendChild(lab);
    });
    host.innerHTML = ''; host.appendChild(box);
    host.setAttribute('data-count', items.length);
  }

  /* ---------- Progress report and certificate ---------- */
  function initCertificate() {
    var host = document.getElementById('certificate');
    if (!host) return;
    var o = load(), quizzes = window.SLA_QUIZZES || {}, rows = '', allPass = true;
    WEEKS.forEach(function (w) {
      var s = bestScore(o, quizId(w.n)), ok = s != null && s >= PASS; if (!ok) allPass = false;
      rows += '<tr><td>Week ' + w.n + ': ' + w.t + '</td><td>' + (s == null ? 'Not taken' : Math.round(s * 100) + '%') + '</td><td>' + (ok ? 'Met' : 'Not yet') + '</td></tr>';
    });
    var f = bestScore(o, 'final'), fOk = f != null && f >= PASS, b = bestScore(o, 'baseline');
    var binderCount = parseInt(host.getAttribute('data-binder-items'), 10) || 12, binderDone = 0;
    for (var i = 0; i < binderCount; i++) if (o['binder' + i]) binderDone++;
    var binderOk = binderDone >= binderCount;
    var html = '<table class="scoretable"><tr><th>Assessment</th><th>Best score</th><th>80% standard</th></tr>' + rows +
      '<tr><td><b>Final comprehensive exam</b></td><td>' + (f == null ? 'Not taken' : Math.round(f * 100) + '%') + '</td><td>' + (fOk ? 'Met' : 'Not yet') + '</td></tr>' +
      '<tr><td>Landlord binder checklist</td><td>' + binderDone + ' of ' + binderCount + ' items</td><td>' + (binderOk ? 'Met' : 'Not yet') + '</td></tr></table>';
    if (b != null && f != null) html += '<p><b>Knowledge gain:</b> baseline ' + Math.round(b * 100) + '%, final exam ' + Math.round(f * 100) + '%.</p>';
    host.innerHTML = html;
    var ready = allPass && fOk && binderOk;
    if (!ready) { host.appendChild(el('p', null, 'Your certificate becomes available here when every weekly assessment and the final exam are at 80% or higher and the binder checklist is complete.')); return; }
    var form = el('div', 'cert-form no-print', '<p><b>All requirements are met.</b> Enter your name as it should appear, then print or save as PDF.</p>');
    var name = el('input'); name.type = 'text'; name.placeholder = 'Your full name'; name.value = o.certName || '';
    var btn = el('button', 'btn-plain', 'Print certificate'); btn.type = 'button';
    var cert = el('div', 'cert');
    function draw() {
      var d = new Date();
      cert.innerHTML = '<div class="org">Twin City Housing Collective</div><h2>Certificate of Completion</h2><div>This certifies that</div>' +
        '<div class="who">' + (name.value ? name.value.replace(/[<>&]/g, '') : 'Your name') + '</div>' +
        '<div>has completed the twelve-week <b>Small-Scale Landlord Academy</b>,<br>met the knowledge standard on all assessments, and assembled a landlord readiness binder.</div>' +
        '<div style="margin-top:16px">' + d.toLocaleDateString('en-US', { year: 'numeric', month: 'long', day: 'numeric' }) + '</div>' +
        '<div class="fine">Developed and maintained by Innovative Research Insights for Twin City Housing Collective. This certificate recognizes completion of an educational program. It is not a license, professional certification, or credential, and it does not authorize the holder to manage property for others. Self-reported completion; cohort participants receive a facilitator-verified certificate after binder review.</div>';
    }
    name.addEventListener('input', function () { setKey('certName', name.value); draw(); });
    btn.addEventListener('click', function () { window.print(); });
    form.appendChild(name); form.appendChild(document.createTextNode(' ')); form.appendChild(btn);
    host.appendChild(form); draw(); host.appendChild(cert);
  }

  function init() { initModuleNav(); initDashboard(); initQuizzes(); initTools(); initBinder(); initCertificate(); }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init); else init();

  // Exposed for automated tests.
  window.SLA = { TOOLS: TOOLS, WEEKS: WEEKS, pmt: pmt };
})();
