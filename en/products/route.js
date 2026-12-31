(() => {
  const q = new URLSearchParams(location.search);
  const products = {"sic_carrier": "SiC Wafer Carriers", "alumina": "Custom Ceramic Carriers", "icp_pvd": "ICP & PVD SiC Carriers", "repair": "Wafer Carrier Repair", "rtp": "SiC Trays for RTP", "blade": "Ceramic Robot Blades", "fork": "Wafer End Effectors"};
  for (const a of document.querySelectorAll('a[data-route]')) {
    const u = new URL(a.href);
    for (const key of ['utm_source','utm_medium','utm_campaign','utm_term','utm_content','oppref','olref','gclid','wbraid','gbraid']) {
      if (q.get(key)) u.searchParams.set(key,q.get(key));
    }
    a.href = u.href;
  }
  const product = q.get('product');
  const page = document.getElementById('fPage');
  if (!page || !Object.hasOwn(products,product)) return;
  page.value = '/en/?product=' + product;
  for (const id of ['inquiryForm','quickForm']) {
    const form = document.getElementById(id);
    if (!form) continue;
    const line = document.createElement('p');
    line.style.cssText = 'grid-column:1/-1;margin:0 0 10px;font-size:15px;font-weight:600';
    line.textContent = 'Product inquiry · ' + products[product];
    form.prepend(line);
  }
})();