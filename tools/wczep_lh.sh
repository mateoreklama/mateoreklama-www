#!/bin/sh
# Lighthouse mobile x3, mediana. sh tools/wczep_lh.sh <adres-bazowy-wzoru>
export CHROME_PATH=/usr/bin/google-chrome
for p in "/" "/kuchnie-na-wymiar-lodz"; do
  for i in 1 2 3; do
    npx -y lighthouse "$1$p" --only-categories=performance,accessibility,best-practices,seo --form-factor=mobile --chrome-flags="--headless=new --no-sandbox" --output=json --output-path=/tmp/lh-$i.json --quiet >/dev/null 2>&1
    node -e 'const r=require("/tmp/lh-'$i'.json"),a=r.audits,c=r.categories;console.log(JSON.stringify({p:Math.round(c.performance.score*100),a11y:Math.round(c.accessibility.score*100),bp:Math.round(c["best-practices"].score*100),seo:Math.round(c.seo.score*100),fcp:a["first-contentful-paint"].numericValue|0,lcp:a["largest-contentful-paint"].numericValue|0,tbt:a["total-blocking-time"].numericValue|0,cls:+a["cumulative-layout-shift"].numericValue.toFixed(3),si:a["speed-index"].numericValue|0}))' | sed "s|^|$p |"
  done
done
