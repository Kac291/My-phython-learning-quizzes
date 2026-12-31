/* 七个英文产品页和英文首页共用：访客点到下一个产品页或首页时，把广告来源参数带过去。
   询价表在每个产品页上（/bld-quote.js），这里不碰。 */
(() => {
  const q = new URLSearchParams(location.search);
  const keys = ['utm_source', 'utm_medium', 'utm_campaign', 'utm_term', 'utm_content', 'oppref', 'olref', 'gclid', 'wbraid', 'gbraid'].filter(k => q.get(k));
  if (!keys.length) return;
  for (const a of document.querySelectorAll('a[data-route]')) {
    const u = new URL(a.href);
    for (const k of keys) u.searchParams.set(k, q.get(k));
    a.href = u.href;
  }
})();
