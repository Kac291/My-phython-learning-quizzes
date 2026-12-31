// Optional page-wide measurement. No OpenAI SDK request until affirmative consent.
(() => {
  const pixelId = 'S3yg6TDfwg7jpM9ZLWspnw';
  const boxes = [];
  const sent = new Set();
  let enabled = false;
  const labels = {
    en: 'Optional · Allow OpenAI ad measurement on this page, including matching hashed contact details. Declining does not affect quotes.',
    'zh-CN': '可选 · 允许本页使用 OpenAI 广告统计及哈希处理后的联系方式匹配。不勾选也可询价。',
    'zh-TW': '選填 · 允許本頁使用 OpenAI 廣告統計及雜湊處理後的聯絡資訊比對。不勾選也可詢價。'
  };
  function toggle(value) {
    enabled = value;
    boxes.forEach(box => { box.checked = value; });
    if (!window.oaiq && value) {
      const q = function () { q.q.push(arguments); };
      q.q = [];
      window.oaiq = q;
      q('consent', true);
      q('init', {pixelId});
      const sdk = document.createElement('script');
      sdk.async = true;
      sdk.src = 'https://bzrcdn.openai.com/sdk/oaiq.min.js';
      document.head.appendChild(sdk);
    } else if (window.oaiq) {
      window.oaiq('consent', value);
    }
  }
  // Home page forms always offer the choice. The inline quote form offers it only to visitors who came from a ChatGPT ad.
  let source = location.search;
  try { source += '&' + (sessionStorage.getItem('bld_src') || ''); } catch {}
  const forms = ['quickForm', 'inquiryForm'].map(id => document.getElementById(id));
  if (/utm_source=chatgpt|[?&]oppref=/.test(source)) forms.push(...document.querySelectorAll('form.qf'));
  for (const form of forms) {
    if (!form) continue;
    const label = document.createElement('label');
    label.style.cssText = 'display:flex;align-items:flex-start;gap:7px;grid-column:1/-1;line-height:1.45;font:12px/1.45 system-ui;letter-spacing:normal;text-transform:none;margin:10px 0;cursor:pointer';
    const box = document.createElement('input');
    box.type = 'checkbox';
    box.autocomplete = 'off';
    box.style.cssText = 'appearance:auto;flex:none;width:15px;height:15px;padding:0;margin:1px 0';
    const text = document.createElement('span');
    const translate = () => { text.textContent = labels[document.documentElement.lang] || labels.en; };
    translate();
    new MutationObserver(translate).observe(document.documentElement, {attributes:true, attributeFilter:['lang']});
    label.append(box, text);
    boxes.push(box);
    box.addEventListener('change', () => toggle(box.checked));
    if (form.id === 'quickForm') form.appendChild(label);
    else if (form.id === 'inquiryForm') document.getElementById('submitBtn').parentElement.before(label);
    else form.querySelector('.qf-b').before(label);
  }
  window.bldLead = id => {
    if (!enabled || !id || sent.has(id) || !window.oaiq) return;
    const key = 'bld:lead:' + id;
    try { if (localStorage.getItem(key)) return; } catch {}
    window.oaiq('measure', 'lead_created', {type:'customer_action'}, {event_id:id});
    sent.add(id);
    try { localStorage.setItem(key, '1'); } catch {}
  };
})();
