<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>05 - Daily Credit | CEDARS</title><script src="https://cdn.jsdelivr.net/npm/@supabase/supabase-js@2"></script>
<style>*{box-sizing:border-box}body{margin:0;background:#0F172A;color:#E2E8F0;font-family:Inter,Arial,sans-serif}.top{background:#111827;padding:14px 18px;display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:10px}.top b{color:#FACC15;font-size:20px}.badge{padding:6px 10px;border-radius:999px;font-weight:800;font-size:12px;background:#EF4444;color:#fff}.badge.on{background:#22C55E;color:#000}.nav{background:#1E293B;padding:10px 18px;overflow-x:auto;white-space:nowrap}.nav a{color:#fff;text-decoration:none;margin-right:14px;font-size:13px}.nav a.active{color:#FACC15;font-weight:800}.main{padding:18px;max-width:1100px;margin:auto}.panel{background:#1E293B;border:1px solid #334155;border-radius:16px;padding:16px;margin-top:14px}.okBox{background:#14532D;border:1px solid #22C55E;padding:12px;border-radius:12px;font-size:13px}.warn{background:#422006;border:1px solid #F59E0B;padding:12px;border-radius:12px;font-size:13px}.grid3{display:grid;grid-template-columns:1fr 1fr 1fr;gap:12px}.kpi{background:#0F172A;border:1px solid #334155;border-radius:12px;padding:12px;text-align:center}.kpi b{font-size:22px}table{width:100%;border-collapse:collapse;font-size:13px}th{background:#0F172A;text-align:left;padding:10px;color:#94A3B8}td{padding:10px;border-bottom:1px solid #334155;vertical-align:top}input,select{width:100%;background:#0F172A;border:1px solid #334155;color:#fff;padding:10px;border-radius:10px;margin:6px 0 10px}label{font-size:12px;color:#94A3B8}.btn{background:#FACC15;border:0;padding:10px 14px;border-radius:10px;font-weight:800;cursor:pointer;margin-right:6px}.btn.g{background:#22C55E}.btn.d{background:#334155;color:#fff}.btn.b{background:#3B82F6;color:#fff}.pill{padding:4px 8px;border-radius:999px;font-size:11px;font-weight:700;background:#334155}.pill.ok{background:#14532D;color:#4ADE80}.pill.pend{background:#713F12;color:#FACC15}.log{font-size:12px;line-height:1.7;background:#0F172A;border:1px solid #334155;border-radius:12px;padding:12px;max-height:200px;overflow:auto}@media(max-width:800px){.grid3{grid-template-columns:1fr}}</style></head><body>
<div class="top"><div><b>💎 CEDARS — DAILY CREDIT</b><br><small style="color:#CBD5E1">Page 05 — One claim per user per day • Anti-double-claim</small></div><div><span id="conn" class="badge">CONNECTING...</span> <button class="btn d" onclick="loadAll()">↻ Refresh</button></div></div>
<div class="nav"><a href="01-overview.html">Overview</a><a href="02-users.html">Members</a><a href="03-money.html">Money</a><a href="04-referrals.html">Referrals</a><a class="active" href="05-daily.html">Daily Credit</a><a href="06-engines.html">Engine</a><a href="07-reports.html">Reports</a><a href="08-roles.html">Roles</a><a href="09-audit.html">Audit</a><a href="10-settings.html">Settings</a><a href="admin.html">Admin</a></div>
<div class="main">
<div class="panel"><h3>🎁 Daily Check-In — £1 Per Day</h3><div class="warn">Rule: 1 claim per user per calendar day (UTC). Second claim same day = BLOCKED. This is a bonus, not salary — Admin can turn it OFF in 10-settings if abused.</div>
<div class="grid3" style="margin-top:12px"><div><label>Your User ID *</label><input id="myId" placeholder="e.g. user-001" value="user-001"></div><div><label>Today</label><input id="todayShow" readonly></div><div><label>&nbsp;</label><button class="btn g" onclick="claimDaily()">🎁 Claim £1 Today</button></div></div><p id="claimRes"></p>
<div class="grid3"><div class="kpi"><small>My Balance</small><br><b id="myBal" style="color:#4ADE80">—</b></div><div class="kpi"><small>My Daily Claims</small><br><b id="myClaims">—</b></div><div class="kpi"><small>Claimed Today?</small><br><b id="claimedToday">—</b></div></div></div>
<div class="panel"><h3>⚡ API Benchmark</h3><table><tr><th>API</th><th>Latency</th><th>Status</th><th>Rows</th></tr><tbody id="benchBody"></tbody></table></div>
<div class="panel"><h3>📋 Recent Daily Claims</h3><table><tr><th>User</th><th>Amount</th><th>Date</th><th>Reason</th></tr><tbody id="claimBody"></tbody></table></div>
<div class="panel"><h3>📋 Log</h3><div class="log" id="logBox">Loading...</div></div>
</div>
<script>
const DEFAULT_SUPA_URL="https://ipyvewpjtpgfuqfwizlr.supabase.co"; const DEFAULT_SUPA_KEY="sb_publishable_0rAiG41KwNmToFlG91RbyQ_K8bJSBdj";
function getCfg(){ try{ return JSON.parse(localStorage.getItem('cedars_api_cfg')||'{}'); }catch(e){ return {}; } } const CFG=getCfg();
const SUPA_URL=(CFG.supaUrl||DEFAULT_SUPA_URL).replace(/\/rest\/v1\/?$/,'').replace(/\/$/,''); const SUPA_KEY=CFG.supaKey||DEFAULT_SUPA_KEY;
const sb=window.supabase.createClient(SUPA_URL,SUPA_KEY); const el=id=>document.getElementById(id); const fmt=n=>'£'+Number(n||0).toLocaleString('en-US',{minimumFractionDigits:2});
let bench=[]; function log(m){ el('logBox').innerHTML=`[${new Date().toLocaleTimeString()}] ${m}<br>`+el('logBox').innerHTML; }
async function timed(n,fn){ const t0=performance.now(); try{ const r=await fn(); bench.push({n,ms:Math.round(performance.now()-t0),ok:!r.error,rows:Array.isArray(r.data)?r.data.length:(r.data?1:0),err:r.error?r.error.message:''}); return r; }catch(e){ bench.push({n,ms:0,ok:false,rows:0,err:e.message}); return {data:null,[STRIPPED] } }
async function loadAll(){ bench=[]; el('todayShow').value=new Date().toISOString().slice(0,10); const uid=el('myId').value.trim()||'user-001'; try{
  const w=await timed('wallets',()=>sb.from('wallets').select('*').eq('user_id',uid).single());
  const c=await timed('daily_claims',()=>sb.from('daily_claims').select('*').order('created_at',{ascending:false}).limit(50));
  if(c.error) throw c.error;
  el('conn').innerText='🟢 LIVE'; el('conn').className='badge on';
  if(w.data) el('myBal').innerText=fmt(w.data.balance);
  const claims=c.data||[]; const mine=claims.filter(x=>x.user_id===uid); el('myClaims').innerText=mine.length;
  const today=new Date().toISOString().slice(0,10); const did=claims.some(x=>x.user_id===uid && (x.claim_date===today || (x.created_at||'').slice(0,10)===today));
  el('claimedToday').innerText=did?'✅ YES — Come back tomorrow':'❌ NO — Claim now';
  el('claimBody').innerHTML=claims.slice(0,20).map(x=>`<tr><td><b>${x.user_id}</b></td><td>${fmt(x.amount||1)}</td><td><small>${x.claim_date||(x.created_at||'').slice(0,10)}</small></td><td>Daily check-in</td></tr>`).join('')||'<tr><td colspan="4">No claims yet</td></tr>';
  el('benchBody').innerHTML=bench.map(b=>`<tr><td>${b.n}</td><td>${b.ms}ms</td><td>${b.ok?'✅ OK':'❌ '+b.err}</td><td>${b.rows}</td></tr>`).join('');
}catch(e){ el('conn').innerText='🔴 ERROR: '+e.message; log('❌ '+e.message+' — Run SQL in 10'); el('benchBody').innerHTML=bench.map(b=>`<tr><td>${b.n}</td><td>${b.ms}ms</td><td>${b.ok?'OK':b.err}</td><td>${b.rows}</td></tr>`).join(''); } }
async function claimDaily(){ const uid=el('myId').value.trim(); if(!uid) return el('claimRes').innerText='❌ Enter User ID'; const today=new Date().toISOString().slice(0,10);
  const chk=await sb.from('daily_claims').select('id').eq('user_id',uid).eq('claim_date',today).limit(1);
  if(chk.data&&chk.data.length) return el('claimRes').innerText='❌ Already claimed today — Come back tomorrow';
  const w=await sb.from('wallets').select('*').eq('user_id',uid).single(); if(w.error) return el('claimRes').innerText='❌ Wallet not found — Login in index.html first';
  const nb=Number(w.data.balance||0)+1, ne=Number(w.data.total_earned||0)+1;
  await sb.from('wallets').update({balance:nb,total_earned:ne}).eq('user_id',uid);
  await sb.from('daily_claims').insert([{user_id:uid,amount:1,claim_date:today}]);
  await sb.from('money_transactions').insert([{user_id:uid,type:'CREDIT',amount:1,reason:'Daily check-in '+today,status:'PAID'}]);
  el('claimRes').innerText='✅ £1 Claimed — New Balance '+fmt(nb); log('✅ Daily claim for '+uid); loadAll();
}
loadAll();
</script></body></html>
