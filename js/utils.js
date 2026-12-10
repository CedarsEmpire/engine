// utils.js - shared helpers, no business logic
function fmt(n){
  return '£'+Number(n).toLocaleString('en-GB',{minimumFractionDigits:2,maximumFractionDigits:2});
}
function fmtP(p,v){
  return p.includes('JPY') ? '£'+v.toFixed(2) :
         p.includes('USDT') || p.includes('XAU') ? '£'+v.toFixed(2) :
         '£'+v.toFixed(4);
}
function calcRSI(closes){
  let gains=0, losses=0;
  for(let i=1;i<15 && i<closes.length;i++){
    let d = closes[closes.length-i] - closes[closes.length-i-1];
    if(d>0) gains+=d; else losses+=-d;
  }
  let avgG=gains/14, avgL=losses/14 || 0.0001;
  let rs=avgG/avgL;
  return 100-(100/(1+rs));
}
function calcMA(closes,n){
  let s=closes.slice(-n);
  return s.reduce((a,b)=>a+b,0)/s.length;
}
function calcMACD(closes){
  return calcMA(closes,12)-calcMA(closes,26);
}
