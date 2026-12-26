// 부수편: first suggestion, 90 cards, separate record, review, quiz, list, pop-up, record file, screen sizes
process.env.HINT = '1';
const { chromium } = require('playwright'), http = require('http'), fs = require('fs'), S = require('./out.js');
const ROOT = __dirname + '/../pwa/', pal = process.env.PAL || 'none';
const type = f => f.endsWith('json') ? 'application/json' : f.endsWith('js') ? 'text/javascript' : f.endsWith('html') ? 'text/html; charset=utf-8' : 'application/octet-stream';
const er = [], ck = (n, v, x = '') => { console.log(v ? 'ok  ' : 'FAIL', n, x); if (!v) er.push(n) };

async function main() {
  const srv = http.createServer((q, r) => {
    const f = q.url === '/' ? 'index.html' : q.url.slice(1).split('?')[0];
    try { const b = fs.readFileSync(ROOT + f); r.setHeader('content-type', type(f)); r.end(b) } catch { r.statusCode = 404; r.end() }
  }).listen(0);
  const b = await chromium.launch(), U = 'http://localhost:' + srv.address().port + '/';
  const mk = async (o = {}) => {
    const c = await b.newContext({ viewport: { width: 360, height: 740 }, reducedMotion: 'reduce', serviceWorkers: 'block', ...o }), p = await c.newPage();
    p.setDefaultTimeout(10000); p.on('pageerror', e => er.push(e.message));
    p.on('response', r => { if (r.status() > 399 && !/favicon/.test(r.url())) er.push('missing ' + r.url()) });
    return p;
  };
  const p = await mk(), tx = s => p.textContent(s), open = s => p.$eval(s, d => d.open);
  const rec = k => p.evaluate(k => JSON.parse(localStorage.getItem(k) || 'null'), k);
  const shot = async n => { await p.evaluate(() => document.fonts.ready); await p.screenshot({ path: S + 'busu-' + pal + '-' + n + '.png' }) };
  const tell = n => p.click('#tell button >> nth=' + n);
  const say = t => p.click(`#tell button:has-text("${t}")`);
  const go = h => p.evaluate(h => { location.hash = h }, h);

  await p.clock.install({ time: new Date('2027-01-05T09:00:00') });
  await p.goto(U); await p.waitForSelector('.hun');
  ck('suggested once', await open('#tell') && /부수부터/.test(await tx('#tell')));
  await tell(0); await p.waitForSelector('.pickset #bk0');
  ck('starts at the first card', /1 \/ 30/.test(await tx('#ps')));
  let seen = '';
  for (let i = 0; i < 30; i++) {
    seen += await p.$eval('#gl', x => x.getAttribute('aria-label'));
    const n = await p.evaluate(() => [document.querySelector('.hun').getBoundingClientRect().bottom < document.querySelector('.mv').getBoundingClientRect().top, document.querySelectorAll('.ex svg').length, document.querySelector('.mn').textContent.length]);
    if (!n[0] || n[1] < 2 || n[2] < 5) er.push('card ' + i + n);
    if (i === 16) await shot('card');
    await p.click(`[data-r="${i % 3}"]`);
  }
  ck('30 different', new Set(seen).size === 30, seen);
  ck('end of the set', await open('#tell') && /기초편 30개를 다 봤/.test(await tx('#tell'))); await shot('done');
  const r1 = await rec('hanja-busu-v1');
  ck('own record', Object.keys(r1.c).length === 30 && !!r1.c['부水'] && !await rec('hanja-g8-v1'));

  await say('퀴즈'); await p.waitForSelector('.op');
  const kinds = {};
  for (let k = 0; k < 12; k++) {
    for (let i = 0; i < 10; i++) {
      const o = await p.$$eval('.op button', a => a.map(x => x.textContent)), t = await tx('.q .s');
      kinds[t] = (kinds[t] || 0) + 1;
      if (o.length !== 4 || new Set(o).size !== 4) er.push('options ' + o);
      if (!await p.$('.bq svg path') && !await p.$('.ask .big')) er.push('no picture');
      if (!k && i < 3) await shot('q' + i);
      await p.click('.op button >> nth=' + (i % 4));
      const right = await p.$$eval('.op .right', a => a.length); if (right !== 1) er.push('answers ' + right);
      if (!k && i < 3) await shot('a' + i);
      await p.click('#nx');
    }
    if (!k) await shot('score');
    await p.click('#ag');
  }
  ck('three kinds of questions', Object.keys(kinds).length === 3, JSON.stringify(kinds));

  await go('list'); await p.waitForSelector('[data-v]');
  ck('all 203', await p.$$eval('.grid button', a => a.length) === 203); await shot('list');
  for (let i = 0; i < 113; i++) {
    await p.$$eval('[data-v]', (a, i) => a[i].click(), i); await p.waitForFunction(() => document.querySelector('#bs').open);
    if ((await p.$$('#bs .ex div')).length < 1) er.push('empty ' + i);
    await p.click('#bs .p');
  }
  ck('look-up opens', !await open('#bs'));
  await go('exam'); await p.waitForSelector('#go'); ck('no exam for radicals', /퀴즈로/.test(await tx('#app')));

  // the review button appears on the card as soon as one is not known, as in the grades
  {
    const q = await mk(), t = s => q.textContent(s); await q.goto(U); await q.waitForSelector('.hun'); await q.click('#tell button >> nth=0'); await q.waitForSelector('#bk0');
    const none = !await q.$('[data-set]'); await q.click('[data-r="0"]'); const one = await t('[data-set="due"]'); await q.click('[data-r="1"]'); await q.click('[data-r="2"]'); await q.click('[data-r="0"]');
    const two = await t('[data-set="due"]'); await q.screenshot({ path: S + 'busu-' + pal + '-review.png' }); await q.click('[data-set="due"]'); const r = await t('#ps'), on = await q.getAttribute('[data-set="due"]', 'aria-pressed');
    await q.click('[data-set="all"]'); const back = await t('#ps'); await q.click('[data-set="due"]'); await q.click('[data-r="0"]'); await q.click('[data-r="2"]'); const again = await t('#tell'); const at = await t('#tell .rl b');
    await q.click('#tell [data-l]'); const left = await t('#ps'); await q.click('[data-r="2"]'); await q.click('#nx2'); const end = await t('#tell'); await q.click('#tell>button'); const last = [await t('#ps'), !await q.$('[data-set]')];
    const got = [none, one, two, r, on, back, at + /몰랐어요 1개/.test(again), left, /마쳤습니다/.test(end), ...last].join();
    ck('review button on the card', got === 'true,복습 1,복습 2,1 / 2,true,5 / 30,부수 2개true,1 / 2,true,5 / 30,true', got); await q.context().close();
  }

  // stroke order on all 90 cards: every stroke is drawn, in order, and the whole character is back at the end
  const B = JSON.parse(fs.readFileSync(ROOT + 'busu-s.json')).p; let drawn = 0;
  await Promise.all([0, 1, 2].map(async s => {
    const q = await mk(); await q.goto(U); await q.waitForSelector('.hun'); await q.click('#tell button >> nth=0'); await q.waitForSelector('#bk0'); await q.click('#bk0'); await q.click(`[data-n="${s + 1}"]`);
    for (let i = 0; i < 30; i++) {
      await q.waitForSelector('#pl'); const n = B[s * 30 + i].g.length, name = B[s * 30 + i].c;
      const o = await q.evaluate(async () => {
        const real = setTimeout, seen = []; window.setTimeout = (f, t) => { if (t === 500) seen.push(document.querySelector('#sn').textContent + [...document.querySelectorAll('#gl > g:last-child path')].filter(p => p.getAttribute('opacity') === '1' && p.getBBox().width > 5).length); return real(f, t === 500 ? 0 : t) };
        document.querySelector('#pl').click(); await new Promise(r => real(r, 120)); window.setTimeout = real; return seen;
      });
      if (o.length !== n || o.some((x, k) => x !== `${k + 1} / ${n}획${k + 1}`)) er.push('strokes ' + name + ' ' + o); else drawn++;
      if (i < 29) await q.click('#nx2');
    }
    await q.context().close();
  }));
  ck('stroke order of all 90', drawn === 90, drawn);

  // the other sets, and on to 8급
  await go('study'); await p.waitForSelector('#ps'); await p.click('#bk0'); await p.waitForSelector('.bst'); await shot('home');
  ck('progress', /30 \/ 30/.test(await tx('.bst')));
  for (const n of [2, 3]) {
    await p.click(`[data-n="${n}"]`);
    for (let i = 0; i < 30; i++) await p.click('[data-r="2"]');
    ck('set ' + n, /30개를 다 봤/.test(await tx('#tell')));
    if (n === 2) {
      await say('8급'); await p.waitForFunction(() => document.querySelector('#lv').value === 'g8' && document.querySelector('#br'));
      ck('on to 8급', /1 \/ 50/.test(await tx('#ps'))); await p.selectOption('#lv', 'busu');
    } else await say('첫 화면');
    await p.waitForSelector('.bst');
  }
  ck('90 recorded', Object.keys((await rec('hanja-busu-v1')).c).length === 90);

  // next day: both in the notice
  await p.selectOption('#lv', 'g8'); await p.waitForSelector('#br'); await p.click('[data-r="1"]');
  await p.clock.setFixedTime(new Date('2027-01-06T09:00:00')); await p.reload(); await p.waitForSelector('.hun');
  const g = await tx('#tell'); ck('notice', /8급 1자아직/.test(g) && /부수 \d+개아직/.test(g), g);
  await p.click('#tell [data-l="busu"]'); await p.waitForSelector('#bk0');
  ck('review runs', /1 \/ \d+/.test(await tx('#ps')), await tx('#ps'));

  // pop-up inside a grade
  for (const lv of ['g8', 'g6', 'g2']) {
    await p.selectOption('#lv', lv); await p.waitForFunction(() => !document.querySelector('#lv').disabled && document.querySelector('#br'));
    for (let i = 0; i < 25; i++) {
      await p.click('#br'); await p.waitForFunction(() => document.querySelector('#bs').open);
      const o = await p.evaluate(() => { const d = document.querySelector('#bs'); return [d.querySelector('h2').textContent.length >= 3, d.querySelectorAll('.ex div').length > 0, d.querySelectorAll('.bh path[fill="var(--redt)"]').length, d.querySelectorAll('.bh path').length] });
      if (!o[0] || !o[1] || (o[3] && !o[2])) er.push(lv + i + o);
      if (lv === 'g6' && i === 8) await shot('sheet');
      await p.click('#bs .p'); await p.click('#nx2');
    }
  }
  ck('pop-up in grades', true);

  // record file from another phone
  const f = S + 'busu.txt', one = { b: 5, d: 99999, t: 9e15, f: 1, w: 0 };
  fs.writeFileSync(f, JSON.stringify({ app: 'hanja', v: 1, rec: { 'hanja-busu-v1': { c: { '부水': one, '水': one }, x: [] } }, pos: { 'hanja-pos-busu': '부水' } }));
  await Promise.all([p.waitForNavigation(), p.setInputFiles('#imf', f)]); await p.waitForSelector('.hun');
  const r2 = await rec('hanja-busu-v1'); ck('record file', r2.c['부水'].b === 5 && !r2.c['水'] && Object.keys(r2.c).length === 90);
  await p.context().close();

  // screen sizes
  await Promise.all([[320, 568], [412, 870], [768, 1024], [740, 360], [667, 330], [1280, 800]].map(async ([w, h]) => {
    const q = await mk({ viewport: { width: w, height: h } }); await q.goto(U); await q.waitForSelector('.hun');
    await q.click('#tell button >> nth=0'); await q.waitForSelector('#bk0');
    const bad = async n => { const k = await q.evaluate(() => [...document.querySelectorAll('body *')].filter(e => { const r = e.getBoundingClientRect(); return r.width && (r.right > innerWidth + 1 || r.left < -1) && !e.closest('[hidden]') && !e.closest('svg') && getComputedStyle(e).visibility !== 'hidden' }).length); if (k) er.push(w + ' ' + n + ' ' + k) };
    for (let i = 0; i < 29; i++) {
      await bad('card ' + i);
      if (!await q.evaluate(() => document.querySelector('.hun').getBoundingClientRect().bottom <= document.querySelector('.mv').getBoundingClientRect().top)) er.push(w + ' name covered ' + i);
      if (await q.evaluate(() => { const g = document.querySelector('#gl').getBoundingClientRect(); return ['#pl', '#sn', '.em'].some(s => { const e = document.querySelector(s); if (!e) return false; const r = e.getBoundingClientRect(); return r.right > g.left && r.left < g.right && r.bottom > g.top && r.top < g.bottom }) })) er.push(w + ' overlap ' + i);
      if (!i && (w === 740 || w === 1280 || w === 320)) await q.screenshot({ path: S + 'busu-' + pal + '-w' + w + '.png' });
      await q.click('#nx2');
    }
    await q.click('#bk0'); await bad('home'); await q.evaluate(() => { location.hash = 'list' }); await q.waitForSelector('[data-v]'); await bad('list');
    await q.click('[data-v]'); await bad('sheet'); await q.context().close();
  }));
  console.log('ERR', er.length ? er.slice(0, 20).join(' | ') : 'none');
  await b.close(); srv.close();
}
main().catch(e => { console.log('ERR', e.message, er.slice(0, 9).join(' | ')); process.exit(1) });
