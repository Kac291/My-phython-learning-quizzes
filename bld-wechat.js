/* 微信按钮（全站通用）：点一下复制微信号，并提示怎么加好友。按钮带 data-wx="微信号"。
   落地页的按钮由 _tools/quote_form.py 生成；首页的写在 index.html 和 en/index.html（tw 由 build_tw.py 生成）。
   微信里聊的事网站看不到，所以每次点击记一个 wechat_click，用来对上是哪条广告带来的。 */
(() => {
  'use strict';
  const M = {
    tw: ['已複製微信號 ', '打開微信，點「新增朋友」，貼上後搜尋。', '請長按複製微信號：'],
    zh: ['已复制微信号 ', '打开微信，点“添加朋友”，粘贴后搜索。', '请长按复制微信号：'],
    ja: ['コピーしました：', 'WeChatの友だち追加画面に貼り付けて検索してください。', '長押しでコピーしてください：'],
    ko: ['복사했습니다: ', 'WeChat의 친구 추가 화면에 붙여 넣고 검색해 주십시오.', '길게 눌러 복사해 주십시오: '],
    en: ['Copied ', 'Open WeChat, choose Add Contacts, then paste and search.', 'Press and hold to copy: ']
  };
  const words = () => {
    const l = (document.documentElement.lang || '').toLowerCase();
    return M[/hant|tw|hk/.test(l) ? 'tw' : l.startsWith('zh') ? 'zh' : l.startsWith('ja') ? 'ja' : l.startsWith('ko') ? 'ko' : 'en'];
  };

  async function copy(text) {
    try { await navigator.clipboard.writeText(text); return true; } catch (e) {}
    const t = document.createElement('textarea');
    t.value = text; t.readOnly = true; t.style.cssText = 'position:fixed;top:0;left:-9999px';
    document.body.appendChild(t); t.select(); t.setSelectionRange(0, text.length);
    let ok = false;
    try { ok = document.execCommand('copy'); } catch (e) {}
    t.remove();
    return ok;
  }

  let bar, timer;
  function tell(head, id, body) {
    if (!bar) {
      bar = document.createElement('div');
      bar.id = 'wxTip'; bar.setAttribute('role', 'status');
      bar.style.cssText = 'position:fixed;left:50%;bottom:calc(84px + env(safe-area-inset-bottom,0px));transform:translateX(-50%);z-index:120;box-sizing:border-box;width:max-content;max-width:min(92vw,440px);padding:13px 18px;background:#191613;color:#fffdf8;border:1px solid rgba(255,253,248,.28);border-radius:3px;font-size:15px;line-height:1.65;box-shadow:0 6px 24px rgba(0,0,0,.32)';
      document.body.appendChild(bar);
    }
    const n = document.createElement('b');
    n.textContent = id; n.style.cssText = 'white-space:nowrap;user-select:all;-webkit-user-select:all';
    bar.replaceChildren(head, n, document.createElement('br'), body);
    bar.style.display = 'block';
    clearTimeout(timer); timer = setTimeout(() => { bar.style.display = 'none'; }, 9000);
  }

  document.addEventListener('click', async ev => {
    const b = ev.target.closest && ev.target.closest('[data-wx]');
    if (!b) return;
    ev.preventDefault();
    const id = b.getAttribute('data-wx'), t = words();
    try { gtag('event', 'wechat_click', { page_lang: document.documentElement.lang }); } catch (e) {}
    const ok = await copy(id);
    tell(ok ? t[0] : t[2], id, t[1]);
  });
})();
