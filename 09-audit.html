<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>09 - Audit | CEDARS</title><script src="https://cdn.jsdelivr.net/npm/@supabase/supabase-js@2"></script>
<style>*{box-sizing:border-box}body{margin:0;background:#0F172A;color:#E2E8F0;font-family:Inter,Arial,sans-serif}.top{background:#111827;padding:14px 18px;display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:10px}.top b{color:#FACC15;font-size:20px}.badge{padding:6px 10px;border-radius:999px;font-weight:800;font-size:12px;background:#EF4444;color:#fff}.badge.on{background:#22C55E;color:#000}.nav{background:#1E293B;padding:10px 18px;overflow-x:auto;white-space:nowrap}.nav a{color:#fff;text-decoration:none;margin-right:14px;font-size:13px}.nav a.active{color:#FACC15;font-weight:800}.main{padding:18px;max-width:1100px;margin:auto}.panel{background:#1E293B;border:1px solid #334155;border-radius:16px;padding:16px;margin-top:14px}.okBox{background:#14532D;border:1px solid #22C55E;padding:12px;border-radius:12px;font-size:13px;line-height:1.6}.grid2{display:grid;grid-template-columns:1fr 1fr;gap:12px}.grid3{display:grid;grid-template-columns:1fr 1fr 1fr;gap:12px}.grid4{display:grid;grid-template-columns:1fr 1fr 1fr 1fr;gap:12px}.kpi{background:#0F172A;border:1px solid #334155;border-radius:12px;padding:12px;text-align:center}.kpi b{font-size:22px}table{width:100%;border-collapse:collapse;font-size:13px}th{background:#0F172A;text-align:left;padding:10px;color:#94A3B8}td{padding:10px;border-bottom:1px solid #334155;vertical-align:top}input,select{width:100%;background:#0F172A;border:1px solid #334155;color:#fff;padding:10px;border-radius:10px;margin:6px 0 10px}label{font-size:12px;color:#94A3B8}.btn{background:#FACC15;border:0;padding:10px 14px;border-radius:10px;font-weight:800;cursor:pointer;margin-right:6px;margin-bottom:6px}.btn.g{background:#22C55E}.btn.d{background:#334155;color:#fff}.btn.r{background:#EF4444;color:#fff}.btn.b{background:#3B82F6;color:#fff}.pill{padding:4px 8px;border-radius:999px;font-size:11px;font-weight:700;background:#334155}.pill.ok{background:#14532D;color:#4ADE80}.pill.pend{background:#713F12;color:#FACC15}.pill.no{background:#7F1D1D;color:#FECACA}.pill.info{background:#1E3A8A;color:#93C5FD}.log{font-size:12px;line-height:1.7;background:#0F172A;border:1px solid #334155;border-radius:12px;padding:12px;max-height:280px;overflow:auto}@media(max-width:800px){.grid2,.grid3,.grid4{grid-template-columns:1fr}}</style></head><body>
<div class="top"><div><b>💎 CEDARS — AUDIT</b><br><small style="color:#CBD5E1">Page 09 — Every action logged • Who did what, when</small></div><div><span id="conn" class="badge">CONNECTING...</span> <button class="btn d" onclick="loadAll()">↻ Refresh</button></div></div>
<div class="nav"><a href="01-overview.html">Overview</a><a href="02-users.html">Members</a><a href="03-money.html">Money</a><a href="04-referrals.html">Referrals</a><a href="05-daily.html">Daily Credit</a><a href="06-engines.html">Engine</a><a href="07-reports.html">Reports</a><a href="08-roles.html">Roles</a><a class="active" href="09-audit.html">Audit</a><a href="10-settings.html">Settings</a></div>
<div class="main">
<div class="panel"><h3>🔍 Audit Trail</h3><div class="okBox">Sources: <b>engine_logs</b> (Engine + Money + Roles actions) + <b>money_transactions</b> (Money moves). Nothing can be deleted from here except by Admin clearing old logs.</div>
<div class="grid4" style="margin-top:12px"><div class="kpi"><small>Total Logs</small><br><b id="kTotal">—</b></div><div class="kpi"><small>Money Credits</small><br><b id="kCredit">—</b></div><div class="kpi"><small>Engine Cycles</small><br><b id="kEngine">—</b></div><div class="kpi"><small>Withdraws</small><br><b id="kWd">—</b></div></div>
<div class="grid3" style="margin-top:12px"><div><label>Search</label><input id="q" placeholder="Search action / detail..." oninput="renderLogs()"></div><div><label>Worker</label><select id="fWorker" onchange="renderLogs()"><option value="">All Workers</option><option>Engine v6</option><option>Money</option><option>Roles</option></select></div><div><label>Limit</label><select id="fLimit" onchange="loadAll()"><option value="50">Last 50</option><option value="100" selected>Last 100</option><option value="500">Last 500</option></select></div></div>
<button class="btn b" onclick="loadAll()">↻ Reload</button><button class="btn r" onclick="clearOld()">🗑️ Clear Logs Older Than 90 Days</button></div>

<div class="panel"><h3>⚡ API Benchmark</h3><table><tr><th>API / Table</th><th>Purpose</th><th>Latency</th><th>Status</th><th>Rows</th></tr><tbody id="benchBody"><tr><td colspan="5">Benchmarking...</td></tr></tbody></table><button class="btn b" onclick="loadAll()">⚡ Re-Run Benchmark</button></div>

<div class="panel"><h3>📜 Engine Logs</h3><table><tr><th>Date</th><th>Worker</th><th>Action</th><th>Detail</th></tr><tbody id="logBody"></tbody></table></div>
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
let bench=[], logs=[];
function log(m){ el('logBox').innerHTML=`[${new Date().toLocaleTimeString()}] ${m}<br>`+el('logBox').innerHTML; }
async function timed(name,purpose,fn){ const t0=performance.now(); try{ const res=await fn(); const ms=Math.round(performance.now()-t0); bench.push({name,purpose,ms,ok:!res.error,rows:Array.isArray(res.data)?res.data.length:(res.data?1:0),err:res.error?res.error.message:''}); return res; }catch(e){ const ms=Math.round(performance.now()-t0); bench.push({name,purpose,ms,ok:false,rows:0,err:e.message}); return {data:null,error:{message:e.message}}; } }
function renderBench(){ el('benchBody').innerHTML=bench.map(b=>`<tr><td><b>${b.name}</b></td><td>${b.purpose}</td><td><b style="color:${b.ms<500?'#4ADE80':b.ms<1500?'#FACC15':'#F87171'}">${b.ms}ms</b></td><td><span class="pill ${b.ok?'ok':'no'}">${b.ok?'✅ OK':'❌ FAIL'}</span><br><small>${b.err||''}</small></td><td>${b.rows}</td></tr>`).join(''); }
function renderLogs(){
  const q=(el('q').value||'').toLowerCase(), fw=el('fWorker').value;
  const list=logs.filter(l=>{ if(fw&&l.worker_name!==fw) return false; if(q&&!((l.action||'').toLowerCase().includes(q)||(l.detail||'').toLowerCase().includes(q))) return false; return true; });
  el('logBody').innerHTML=list.map(l=>`<tr><td><small>${l.created_at?new Date(l.created_at).toLocaleString():''}</small></td><td><span class="pill ${l.worker_name==='Money'?'ok':l.worker_name==='Roles'?'info':'pend'}">${l.worker_name||''}</span></td><td><b>${l.action||''}</b></td><td><small>${l.detail||''}</small></td></tr>`).join('')||'<tr><td colspan="4">No logs</td></tr>';
}
async function loadAll(){
  bench=[];
  try{
    const lim=Number(el('fLimit').value||100);
    const r=await timed('engine_logs','All audit logs',()=>sb.from('engine_logs').select('*').order('created_at',{ascending:false}).limit(lim));
    const tx=await timed('money_transactions','Money moves for audit',()=>sb.from('money_transactions').select('*').order('created_at',{ascending:false}).limit(20));
    const w=await timed('wallets','Wallet check',()=>sb.from('wallets').select('user_id').limit(1));
    if(r.error) throw r.error;
    logs=r.data||[]; el('conn').innerText='🟢 LIVE'; el('conn').className='badge on';
    el('kTotal').innerText=logs.length; el('kCredit').innerText=logs.filter(l=>(l.action||'').includes('CREDIT')).length;
    el('kEngine').innerText=logs.filter(l=>(l.worker_name||'').includes('Engine')).length; el('kWd').innerText=(tx.data||[]).filter(t=>t.type==='WITHDRAW').length;
    renderLogs(); renderBench(); log(`✅ Audit loaded — ${logs.length} logs`);
  }catch(e){ el('conn').innerText='🔴 ERROR: '+e.message; log('❌ '+e.message); renderBench(); }
}
async function clearOld(){ if(!confirm('Delete logs older than 90 days?')) return; const cutoff=new Date(Date.now()-90*86400000).toISOString(); const {error}=await sb.from('engine_logs').delete().lt('created_at',cutoff); if(error) return alert('❌ '+error.message); alert('✅ Old logs cleared'); loadAll(); }
loadAll(); setInterval(loadAll,30000);
</script></body></html>
