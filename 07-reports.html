<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>07 - Reports | CEDARS</title><script src="https://cdn.jsdelivr.net/npm/@supabase/supabase-js@2"></script>
<style>*{box-sizing:border-box}body{margin:0;background:#0F172A;color:#E2E8F0;font-family:Inter,Arial,sans-serif}.top{background:#111827;padding:14px 18px;display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:10px}.top b{color:#FACC15;font-size:20px}.badge{padding:6px 10px;border-radius:999px;font-weight:800;font-size:12px;background:#EF4444;color:#fff}.badge.on{background:#22C55E;color:#000}.nav{background:#1E293B;padding:10px 18px;overflow-x:auto;white-space:nowrap}.nav a{color:#fff;text-decoration:none;margin-right:14px;font-size:13px}.nav a.active{color:#FACC15;font-weight:800}.main{padding:18px;max-width:1100px;margin:auto}.panel{background:#1E293B;border:1px solid #334155;border-radius:16px;padding:16px;margin-top:14px}.okBox{background:#14532D;border:1px solid #22C55E;padding:12px;border-radius:12px;font-size:13px;line-height:1.6}.grid2{display:grid;grid-template-columns:1fr 1fr;gap:12px}.grid3{display:grid;grid-template-columns:1fr 1fr 1fr;gap:12px}.grid4{display:grid;grid-template-columns:1fr 1fr 1fr 1fr;gap:12px}.kpi{background:#0F172A;border:1px solid #334155;border-radius:12px;padding:12px;text-align:center}.kpi b{font-size:22px}table{width:100%;border-collapse:collapse;font-size:13px}th{background:#0F172A;text-align:left;padding:10px;color:#94A3B8}td{padding:10px;border-bottom:1px solid #334155;vertical-align:top}input,select{width:100%;background:#0F172A;border:1px solid #334155;color:#fff;padding:10px;border-radius:10px;margin:6px 0 10px}label{font-size:12px;color:#94A3B8}.btn{background:#FACC15;border:0;padding:10px 14px;border-radius:10px;font-weight:800;cursor:pointer;margin-right:6px;margin-bottom:6px}.btn.g{background:#22C55E}.btn.d{background:#334155;color:#fff}.btn.b{background:#3B82F6;color:#fff}.pill{padding:4px 8px;border-radius:999px;font-size:11px;font-weight:700;background:#334155}.pill.ok{background:#14532D;color:#4ADE80}.pill.pend{background:#713F12;color:#FACC15}.pill.no{background:#7F1D1D;color:#FECACA}.pill.info{background:#1E3A8A;color:#93C5FD}.log{font-size:12px;line-height:1.7;background:#0F172A;border:1px solid #334155;border-radius:12px;padding:12px;max-height:280px;overflow:auto}.bench td{font-size:12px}@media(max-width:800px){.grid2,.grid3,.grid4{grid-template-columns:1fr}}</style></head><body>
<div class="top"><div><b>💎 CEDARS — REPORTS</b><br><small style="color:#CBD5E1">Page 07 — Money + Engine + Members in one place • Supabase = Truth</small></div><div><span id="conn" class="badge">CONNECTING...</span> <button class="btn d" onclick="loadAll()">↻ Refresh</button></div></div>
<div class="nav"><a href="01-overview.html">Overview</a><a href="02-users.html">Members</a><a href="03-money.html">Money</a><a href="04-referrals.html">Referrals</a><a href="05-daily.html">Daily Credit</a><a href="06-engines.html">Engine</a><a class="active" href="07-reports.html">Reports</a><a href="08-roles.html">Roles</a><a href="09-audit.html">Audit</a><a href="10-settings.html">Settings</a></div>
<div class="main">
<div class="panel"><h3>📊 Summary — Live From Supabase</h3>
<div class="grid4"><div class="kpi"><small>Total Earned (03)</small><br><b id="kEarned" style="color:#4ADE80">—</b></div><div class="kpi"><small>Current Balance</small><br><b id="kBal">—</b></div><div class="kpi"><small>Total Withdrawn</small><br><b id="kWd">—</b></div><div class="kpi"><small>Tasks DONE + PAID</small><br><b id="kPaid">—</b></div></div>
<div class="grid4" style="margin-top:12px"><div class="kpi"><small>Total Opportunities</small><br><b id="kOpps">—</b></div><div class="kpi"><small>Verified</small><br><b id="kVer">—</b></div><div class="kpi"><small>Queued 60+</small><br><b id="kQueue">—</b></div><div class="kpi"><small>Flagged / Fake</small><br><b id="kFlag">—</b></div></div>
<p style="font-size:12px;color:#94A3B8">Supabase: <b id="supaShow">...</b> • Period: <select id="fPeriod" onchange="loadAll()" style="width:auto;display:inline-block"><option value="7">Last 7 Days</option><option value="30" selected>Last 30 Days</option><option value="90">Last 90 Days</option><option value="365">All Time</option></select></p></div>

<div class="panel"><h3>⚡ API Benchmark — Much Needed APIs For This Page</h3><p style="font-size:12px;color:#94A3B8">Each Supabase query is timed. Green &lt; 500ms = Good. Yellow 500-1500ms = Slow. Red = Failed / Missing Table. Run SQL in 10-settings if any show MISSING TABLE.</p>
<table class="bench"><tr><th>API / Table</th><th>Purpose</th><th>Latency</th><th>Status</th><th>Rows</th></tr><tbody id="benchBody"><tr><td colspan="5">Benchmarking...</td></tr></tbody></table>
<button class="btn b" onclick="runBenchmark()">⚡ Re-Run Benchmark</button></div>

<div class="panel"><h3>💰 Money Transactions</h3><table><tr><th>Date</th><th>Type</th><th>Amount</th><th>Reason</th><th>Status</th></tr><tbody id="moneyBody"></tbody></table></div>

<div class="panel"><h3>🎯 Top Opportunities By Score</h3><table><tr><th>Title</th><th>Score</th><th>Status</th><th>Paid?</th><th>Value</th></tr><tbody id="oppBody"></tbody></table></div>

<div class="panel"><h3>📋 Log</h3><div class="log" id="logBox">Loading...</div></div>
</div>
<script>
const DEFAULT_SUPA_URL="https://ipyvewpjtpgfuqfwizlr.supabase.co";
const DEFAULT_SUPA_KEY="sb_publishable_0rAiG41KwNmToFlG91RbyQ_K8bJSBdj";
function getCfg(){ try{ return JSON.parse(localStorage.getItem('cedars_api_cfg')||'{}'); }catch(e){ return {}; } }
const CFG=getCfg();
const SUPA_URL=(CFG.supaUrl||DEFAULT_SUPA_URL).replace(/\/rest\/v1\/?$/,'').replace(/\/$/,'');
const SUPA_KEY=CFG.supaKey||DEFAULT_SUPA_KEY;
const sb=window.supabase.createClient(SUPA_URL,SUPA_KEY);
const el=id=>document.getElementById(id);
const fmt=n=>'£'+Number(n||0).toLocaleString('en-US',{minimumFractionDigits:2});
let bench=[];
function log(m){ el('logBox').innerHTML=`[${new Date().toLocaleTimeString()}] ${m}<br>`+el('logBox').innerHTML; }
// Benchmark wrapper: times every Supabase call
async function timed(name, purpose, fn){
  const t0=performance.now();
  try{ const res=await fn(); const ms=Math.round(performance.now()-t0);
    const ok=!res.error; const rows=Array.isArray(res.data)?res.data.length:(res.data?1:0);
    bench.push({name,purpose,ms,ok,rows,err:res.error?res.error.message:''});
    return res;
  }catch(e){ const ms=Math.round(performance.now()-t0); bench.push({name,purpose,ms,ok:false,rows:0,err:e.message}); return {data:null,error:{message:e.message}}; }
}
function renderBench(){
  el('benchBody').innerHTML=bench.map(b=>`<tr><td><b>${b.name}</b></td><td>${b.purpose}</td><td><b style="color:${b.ms<500?'#4ADE80':b.ms<1500?'#FACC15':'#F87171'}">${b.ms}ms</b></td><td><span class="pill ${b.ok?'ok':'no'}">${b.ok?'✅ OK':'❌ FAIL'}</span><br><small>${b.err||''}</small></td><td>${b.rows}</td></tr>`).join('');
}
async function loadAll(){
  el('supaShow').innerText=SUPA_URL; bench=[];
  const days=Number(el('fPeriod').value||30); const since=new Date(Date.now()-days*86400000).toISOString();
  try{
    const w=await timed('wallets','Admin wallet balance',()=>sb.from('wallets').select('*').eq('user_id','admin-001').single());
    if(w.error) throw w.error;
    el('kBal').innerText=fmt(w.data.balance); el('kEarned').innerText=fmt(w.data.total_earned); el('kWd').innerText=fmt(w.data.total_withdrawn);
    const tx=await timed('money_transactions','All credits + withdraws',()=>sb.from('money_transactions').select('*').order('created_at',{ascending:false}).limit(50));
    const opps=await timed('engine_opportunities','All tasks + scores',()=>sb.from('engine_opportunities').select('*').order('opportunity_score',{ascending:false}).limit(100));
    const logs=await timed('engine_logs','Audit / engine logs',()=>sb.from('engine_logs').select('*').order('created_at',{ascending:false}).limit(5));
    const src=await timed('engine_sources','Auto-sources health',()=>sb.from('engine_sources').select('*').limit(20));
    const set=await timed('engine_settings','Engine on/off + interval',()=>sb.from('engine_settings').select('*').eq('id',1).single());
    el('conn').innerText='🟢 LIVE'; el('conn').className='badge on';
    const txns=tx.data||[]; const oList=opps.data||[];
    el('kPaid').innerText=oList.filter(o=>o.is_paid).length;
    el('kOpps').innerText=oList.length; el('kVer').innerText=oList.filter(o=>o.verification_status==='VERIFIED').length;
    el('kQueue').innerText=oList.filter(o=>o.opportunity_score>=60&&o.verification_status==='VERIFIED').length;
    el('kFlag').innerText=oList.filter(o=>o.status==='FLAGGED').length;
    el('moneyBody').innerHTML=txns.map(x=>`<tr><td><small>${x.created_at?new Date(x.created_at).toLocaleString():''}</small></td><td><b>${x.type}</b></td><td>${fmt(x.amount)}</td><td><small>${x.reason||''}</small></td><td><span class="pill ${x.status==='PAID'||x.status==='APPROVED'?'ok':x.status==='PENDING'?'pend':'no'}">${x.status}</span></td></tr>`).join('')||'<tr><td colspan="5">No transactions</td></tr>';
    el('oppBody').innerHTML=oList.slice(0,20).map(o=>`<tr><td><b>${o.title||''}</b><br><small>${o.source_url||''}</small></td><td><b>${o.opportunity_score}/100</b></td><td><span class="pill ${o.status==='QUEUED'?'info':o.status==='DONE'?'ok':'pend'}">${o.status}</span></td><td>${o.is_paid?'✅ £'+o.paid_amount:'—'}</td><td>${fmt(o.value_estimate)}</td></tr>`).join('')||'<tr><td colspan="5">No opportunities</td></tr>';
    renderBench(); log(`✅ Reports loaded — ${txns.length} txns, ${oList.length} opps`);
  }catch(e){ el('conn').innerText='🔴 ERROR: '+e.message; log('❌ '+e.message); renderBench(); }
}
async function runBenchmark(){ bench=[]; await loadAll(); }
loadAll(); setInterval(loadAll,30000);
</script></body></html>
