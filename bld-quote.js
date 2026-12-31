/* 落地页询价表（页面里的 HTML 由 _tools/quote_form.py 生成）。
   和首页表单走同一条送达通道，任何一步成功才算送达，才记转化：
   ① /api/inquiry（存询盘后台 + 用 sales@ 发信，同时抄一份到 Google 表格）→ ② Google 表格 + 邮件 → ③ FormSubmit
   → ④ 都不通就存进访客浏览器的待发箱（和首页共用 bld_outbox），下次打开网站自动补发。
   首页改了通道地址，这里要一起改。 */
(() => {
  'use strict';
  const forms = [...document.querySelectorAll('form.qf')];
  if (!forms.length) return;

  const API = '/api/inquiry';
  const GAS = 'https://script.google.com/macros/s/AKfycbyttsPuLx98VGRuzi0D1oENbb9bsX66J9q0MXy8WWWkVNDHeS3k5FkFFoHUBJQ5u9to/exec';
  const FS = 'https://formsubmit.co/ajax/3e1df4376c519106335da6f5a4b9415a';
  const ADS = 'AW-18467829651/o46oCI_Cw40dEJPvkuZE';
  const API_MAX = 4 * 1024 * 1024, FILE_MAX = 10 * 1024 * 1024, OUTBOX = 'bld_outbox', MAILBOX = 'sales@bilateral.top';
  const M = {
    tw: { mail: '請填寫正確的電子信箱', contact: '請留下電子信箱或電話，方便我們回覆', need: '請寫一下需要什麼零件，或附上圖面、照片',
      big: '檔案超過 10 MB，請壓縮後再傳，或直接寄到 ' + MAILBOX, sending: '傳送中…', see: '（見附件）', tel: '聯絡電話',
      ok: '已收到，工程師會在 24 小時內回覆您。編號 ', lost: '附件沒有傳成功，請把圖面寄到 ' + MAILBOX + '。', fail: '網路不通，詢價還沒有送出。內容都還在，請再按一次，或直接寄到 ' },
    zh: { mail: '请填写正确的邮箱', contact: '请留下邮箱、手机或微信，方便我们回复', need: '请写一下需要什么零件，或附上图纸、照片',
      big: '文件超过 10 MB，请压缩后再传，或直接发到 ' + MAILBOX, sending: '发送中…', see: '（见附件）', tel: '联系电话或微信',
      ok: '已收到，工程师会在 24 小时内回复您。编号 ', lost: '附件没有传成功，请把图纸发到 ' + MAILBOX + '。', fail: '网络不通，询价还没有发出。内容都还在，请再点一次，或直接发到 ' },
    en: { mail: 'Please enter a valid email address', contact: 'Please enter a valid email address', need: 'Please describe the part, or attach a drawing or photo',
      big: 'The file is over 10 MB. Please zip it, or email it to ' + MAILBOX, sending: 'Sending…', see: '(see attachment)', tel: 'Phone',
      ok: 'Received. An engineer will reply within 24 hours. Ref ', lost: 'The attachment did not upload. Please email the drawing to ' + MAILBOX + '.', fail: 'The connection failed and your request was not sent. Everything you typed is still here. Please try again, or email ' },
    ja: { mail: 'メールアドレスをご確認ください', contact: 'メールアドレスをご確認ください', need: '必要な部品をご記入いただくか、図面または写真を添付してください',
      big: 'ファイルが10MBを超えています。圧縮するか、' + MAILBOX + ' までお送りください', sending: '送信中…', see: '（添付をご覧ください）', tel: '電話番号',
      ok: '受け付けました。24時間以内にご回答いたします。受付番号 ', lost: '添付ファイルを受信できませんでした。図面を ' + MAILBOX + ' までお送りください。', fail: '通信エラーのため送信できませんでした。入力内容は残っています。もう一度お試しいただくか、次の宛先までお送りください：' }
  };

  const okMail = v => /^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(v);
  const track = (name, extra) => { try { gtag('event', name, Object.assign({ page_lang: document.documentElement.lang, form: 'inline' }, extra || {})); } catch (e) {} };
  const timeout = ms => { const c = new AbortController(); setTimeout(() => c.abort(), ms); return c.signal; };
  const newId = () => { const d = new Date(), p = n => String(n).padStart(2, '0'); return 'BLD-' + d.getFullYear() + p(d.getMonth() + 1) + p(d.getDate()) + '-' + Math.random().toString(36).slice(2, 6).toUpperCase(); };
  const toB64 = f => new Promise((ok, no) => { const r = new FileReader(); r.onload = () => ok(String(r.result).split(',')[1] || ''); r.onerror = () => no(r.error); r.readAsDataURL(f); });
  const box = () => { try { return JSON.parse(localStorage.getItem(OUTBOX) || '[]') || []; } catch (e) { return []; } };
  const saveBox = l => { try { l.length ? localStorage.setItem(OUTBOX, JSON.stringify(l.slice(-10))) : localStorage.removeItem(OUTBOX); } catch (e) {} };
  const source = () => { let s = ''; try { s = sessionStorage.getItem('bld_src') || ''; } catch (e) {} return s || 'direct'; };

  /* 手机拍的大照片先缩小，保证能走官网接口（上限 4 MB） */
  async function shrink(file) {
    if (!file || file.size <= API_MAX - 200 * 1024 || !/^image\/(jpeg|png|webp)$/.test(file.type)) return file;
    try {
      const bmp = await createImageBitmap(file), k = Math.min(1, 2600 / Math.max(bmp.width, bmp.height));
      const c = document.createElement('canvas');
      c.width = Math.round(bmp.width * k); c.height = Math.round(bmp.height * k);
      c.getContext('2d').drawImage(bmp, 0, 0, c.width, c.height);
      const b = await new Promise(r => c.toBlob(r, 'image/jpeg', .86));
      return b && b.size < file.size ? new File([b], file.name.replace(/\.\w+$/, '') + '.jpg', { type: 'image/jpeg' }) : file;
    } catch (e) { return file; }
  }

  async function sendAPI(fields, file, note, honey) {
    const fd = new FormData();
    for (const k in fields) fd.append(k, fields[k]);
    fd.append('_honey', honey || '');
    if (file) fd.append('attachment', file, file.name);
    if (note) fd.append('附件 Attachment', note);
    const r = await fetch(API, { method: 'POST', body: fd, signal: timeout(file ? 60000 : 20000) });
    const j = await r.json();
    if (!j || j.success !== true) throw new Error('api ' + r.status);
    return j;
  }
  async function sendGAS(fields, file, mail, honey) {
    const p = { fields, mail: mail !== false, _honey: honey || '' };
    if (file) p.file = { name: file.name, type: file.type, data: await toB64(file) };
    const r = await fetch(GAS, { method: 'POST', body: JSON.stringify(p), keepalive: !file, signal: timeout(file ? 60000 : 20000) });
    const j = await r.json();
    if (!j || j.success !== true) throw new Error('gas');
    return j;
  }
  async function sendFS(fields, note, honey) {
    const fd = new FormData();
    fd.append('_subject', '【官网询盘】新客户询盘 New Website Inquiry');
    fd.append('_template', 'table'); fd.append('_captcha', 'false'); fd.append('_honey', honey || '');
    for (const k in fields) fd.append(k, fields[k]);
    if (note) fd.append('附件 Attachment', note);
    const r = await fetch(FS, { method: 'POST', headers: { Accept: 'application/json' }, body: fd, signal: timeout(20000) });
    const j = await r.json().catch(() => null);
    if (!r.ok || !j || String(j.success) !== 'true') throw new Error('fs ' + r.status);
  }
  /* 返回 { ch: 送达的通道名（空 = 全都不通）, lost: 附件没送到 } */
  async function deliver(fields, file, honey) {
    const big = !!file && file.size > API_MAX;
    let a = null, lost = false;
    try { a = await sendAPI(fields, big ? null : file, big ? '附件 ' + file.name + ' 较大（' + (file.size / 1048576).toFixed(1) + ' MB），已转存 Google Drive「官网询盘附件」' : '', honey); } catch (e) {}
    if (a) {
      const needMail = !a.mailed, needFile = !!file && (big || !a.fileSaved);
      const g = sendGAS(fields, needFile ? file : null, needMail, honey);
      if (needMail || needFile) {
        let ok = false;
        try { await g; ok = true; } catch (e) {}
        if (!ok && needMail) { try { await sendFS(fields, file ? '客户上传了附件 ' + file.name + '，请在官网询盘后台查看或向客户索取' : '', honey); } catch (e) {} }
        if (!ok && needFile) lost = true;
      } else g.catch(() => {});
      return { ch: 'site', lost };
    }
    try {
      const j = await sendGAS(fields, file, true, honey);
      if (j.mailed === false) { try { await sendFS(fields, file ? '客户上传了附件 ' + file.name + '，见 Google Drive「官网询盘附件」' : '', honey); } catch (e) {} }
      return { ch: 'sheet', lost: false };
    } catch (e) {}
    try { await sendFS(fields, file ? '客户上传了附件 ' + file.name + '，但未能送达，请向客户索取图纸' : '', honey); return { ch: 'formsubmit', lost: !!file }; } catch (e) {}
    return { ch: '', lost: false };
  }
  function converted(ch, id) {
    try { if (window.bldLead) window.bldLead(id); } catch (e) {}
    try {
      gtag('event', 'generate_lead', { form: 'inquiry', page_lang: document.documentElement.lang, inquiry_channel: ch });
      gtag('event', 'conversion', { send_to: ADS, transport_type: 'beacon' });
    } catch (e) {}
  }

  forms.forEach(f => {
    const t = M[f.dataset.lang] || M.en, wrap = f.closest('.qf-box');
    const $ = c => f.querySelector('.qf-' + c);
    const need = $('need'), fileEl = $('file'), mail = $('mail'), tel = $('tel'), co = $('co'), honey = $('h'), msg = $('m'), btn = f.querySelector('button');
    const either = f.dataset.lang === 'tw' || f.dataset.lang === 'zh';   // 台湾和大陆客户：留信箱或电话都行
    const preset = need.value.trim();
    let pending = '', started = false;

    const say = (text, link) => {
      msg.textContent = text; msg.classList.add('on');
      if (link) { const a = document.createElement('a'); a.href = link; a.textContent = MAILBOX; msg.appendChild(a); }
    };
    const bad = (el, text) => { el.classList.add('bad'); say(text); el.focus(); };
    [need, fileEl, mail, tel, co].forEach(el => {
      el.addEventListener('focus', () => { if (started) return; started = true; track('quick_quote_start', { part_no: f.dataset.pn || '' }); });
      el.addEventListener('input', () => { el.classList.remove('bad'); msg.classList.remove('on'); });
    });

    f.addEventListener('submit', async ev => {
      ev.preventDefault();
      if (btn.disabled) return;
      [need, fileEl, mail, tel].forEach(el => el.classList.remove('bad'));
      msg.classList.remove('on');
      let file = fileEl.files && fileEl.files[0] || null;
      let text = need.value.trim();
      const m = mail.value.trim(), p = tel.value.trim();
      if (text.length < 2 && !file) return bad(need, t.need);
      if (m ? !okMail(m) : !(either && p.length >= 5)) return bad(mail, m ? t.mail : t.contact);
      const label = btn.textContent;
      btn.disabled = true; btn.textContent = t.sending;
      file = await shrink(file);
      if (file && file.size > FILE_MAX) { btn.disabled = false; btn.textContent = label; return bad(fileEl, t.big); }
      if (text.length < 2) text = t.see;
      if (!m) text += '\n' + t.tel + '：' + p;
      if (!pending) pending = newId();               // 同一份内容重试时沿用同一个编号，后台不会重复
      const fields = {
        '来源 Source': source(), '页面 Page': location.pathname + ' (inline)', '姓名 Name': '(网页内询价表 Inline form)',
        '公司 Company': co.value.trim(), 'email': m, '电话 Phone': p, '意向 Interest': '', '需求 Message': text, '询盘编号 ID': pending
      };
      let r = { ch: '', lost: false };
      try { r = await deliver(fields, file, honey.value); } catch (e) {}
      const rest = box().filter(it => it.fields['询盘编号 ID'] !== pending);
      if (r.ch) {
        saveBox(rest); converted(r.ch + '-inline', pending);
        say(t.ok + pending + (r.lost ? ' ' + t.lost : ''));
        wrap.classList.add('done');
        document.querySelectorAll('.qf-fab').forEach(x => x.remove());
        wrap.scrollIntoView({ block: 'center' });
        pending = '';
      } else {
        rest.push({ t: Date.now(), fields }); saveBox(rest);
        track('inquiry_failed');
        say(t.fail, 'mailto:' + MAILBOX + '?subject=' + encodeURIComponent('Inquiry ' + pending) + '&body=' + encodeURIComponent(text.slice(0, 1500)));
        btn.disabled = false; btn.textContent = label;
      }
    });
    /* 预填了件号时，点进输入框把光标放在“数量：”后面 */
    if (preset) need.addEventListener('focus', () => setTimeout(() => { const n = need.value.length; if (need.selectionStart === need.selectionEnd) need.setSelectionRange(n, n); }, 0), { once: true });
  });

  /* 右下角“询价”按钮：表单不在屏幕里时才出现 */
  const fab = document.querySelector('.qf-fab'), target = document.getElementById('quote');
  if (fab && target && 'IntersectionObserver' in window) {
    new IntersectionObserver(es => es.forEach(x => fab.classList.toggle('on', !x.isIntersecting && scrollY > 200)), { rootMargin: '-40px 0px' }).observe(target);
    let seen = false;
    addEventListener('scroll', () => { if (seen || scrollY < 200) return; seen = true; const r = target.getBoundingClientRect(); fab.classList.toggle('on', r.bottom < 40 || r.top > innerHeight - 40); }, { passive: true });
  }

  /* 上次没发出去的，3 秒后静默补发 */
  setTimeout(async () => {
    const list = box(); if (!list.length) return;
    const left = [];
    for (const it of list) {
      if (Date.now() - it.t > 30 * 864e5) continue;
      const fl = Object.assign({}, it.fields);
      fl['备注 Note'] = '访客当时提交失败，本条为 ' + new Date(it.t).toISOString().slice(0, 16).replace('T', ' ') + ' UTC 的询盘，再次打开网站时自动补发';
      let r = { ch: '' };
      try { r = await deliver(fl, null, ''); } catch (e) {}
      if (r.ch) converted('retry-' + r.ch, fl['询盘编号 ID']); else left.push(it);
    }
    saveBox(left);
  }, 3000);
})();
