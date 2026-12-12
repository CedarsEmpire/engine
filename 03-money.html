<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>03 - Money LIVE 2s | Real Wallet</title><script src="https://cdn.jsdelivr.net/npm/@supabase/supabase-js@2"></script>
<style>*{box-sizing:border-box}body{margin:0;background:#0F172A;color:#E2E8F0;font-family:Inter,Arial,sans-serif}.top{background:#111827;padding:14px 18px;display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:10px}.top b{color:#FACC15;font-size:20px}.badge{padding:6px 10px;border-radius:999px;font-weight:800;font-size:12px;background:#EF4444;color:#fff}.badge.on{background:#22C55E;color:#000}.badge.live{background:#FACC15;color:#000;animation:pulse 1s infinite}@keyframes pulse{0%{opacity:1}50%{opacity:.6}100%{opacity:1}}.nav{background:#1E293B;padding:10px 18px;overflow-x:auto;white-space:nowrap}.nav a{color:#fff;text-decoration:none;margin-right:14px;font-size:13px}.nav a.active{color:#FACC15;font-weight:800}.main{padding:18px;max-width:1100px;margin:auto}.panel{background:#1E293B;border:1px solid #334155;border-radius:16px;padding:16px;margin-top:14px}.okBox{background:#14532D;border:1px solid #22C55E;padding:12px;border-radius:12px;font-size:13px}.grid3{display:grid;grid-template-columns:1fr 1fr 1fr;gap:12px}.grid4{display:grid;grid-template-columns:1fr 1fr 1fr 1fr;gap:12px}.kpi{background:#0F172A;border:1px solid #334155;border-radius:12px;padding:12px;text-align:center}.kpi b{font-size:22px}table{width:100%;border-collapse:collapse;font-size:13px}th{background:#0F172A;text-align:left;padding:10px;color:#94A3B8}td{padding:10px;border-bottom:1px solid #334155;vertical-align:top}input,select{width:100%;background:#0F172A;border:1px solid #334155;color:#fff;padding:10px;border-radius:10px;margin:6px 0 10px}label{font-size:12px;color:#94A3B8}.btn{background:#FACC15;border:0;padding:10px 14px;border-radius:10px;font-weight:800;cursor:pointer;margin-right:6px}.btn.g{background:#22C55E}.btn.d{background:#334155;color:#fff}.btn.r{background:#EF4444;color:#fff}.pill{padding:4px 8px;border-radius:999px;font-size:11px;font-weight:700;background:#334155}.pill.ok{background:#14532D;color:#4ADE80}.pill.pend{background:#713F12;color:#FACC15}.log{font-size:12px;line-height:1.7;background:#0F172A;border:1px solid #334155;border-radius:12px;padding:12px;max-height:250px;overflow:auto}.bigBal{font-size:32px;color:#4ADE80;font-weight:900}@media(max-width:800px){.grid3,.grid4{grid-template-columns:1fr}}</style></head><body>
<div class="top"><div><b>💎 CEDARS — MONEY LIVE</b><br><small style="color:#CBD5E1">Balance updates every 2s • Accumulating • No Reset</small></div><div><span id="conn" class="badge">CONNECTING...</span> <span class="badge live">● LIVE 2s</span> <button class="btn d" onclick="loadAll()">↻ Refresh</button></div></div>
<div class="nav"><a href="01-overview.html">Overview</a><a href="02-users.html">Members</a><a class="active" href="03-money.html">Money</a><a href="04-referrals.html">Referrals</a><a href="05-daily.html">Daily Credit</a><a href="06-engines.html">Engine</a><a href="07-reports.html">Reports</a><a href="08-roles.html">Roles</a><a href="09-audit.html">Audit</a><a href="10-settings.html">Settings</a><a href="admin.html">Admin</a></div>
<div class="main">
<div class="panel"><h3>💰 Real Wallet — LIVE Every 2 Seconds</h3><div class="grid4"><div class="kpi"><small>Balance — LIVE</small><br><span class="bigBal" id="realBalance">Loading...</span><br><small id="balChange">—</small></div><div class="kpi"><small>Total Earned</small><br><b id="realEarned">—</b></div><div class="kpi"><small>Total Withdrawn</small><br><b id="realWithdrawn">—</b></div><div class="kpi"><small>Pending Withdraws</small><br><b id="pendingW">0</b></div></div><p style="font-size:12px;color:#94A3B8">Wallet: <b>admin-001</b> • Last Sync: <b id="lastSync">Never</b> • Next Sync: <b>2s</b> • Source: Supabase wallets table — NOT localStorage, so refresh does NOT reset.</p><div class="okBox">Balance grows when Engine auto-credits DONE tasks every 2s (if Auto-Accumulate ON in 06). Each task credits ONCE — double-credit blocked by opportunity_id check.</div></div>
<div class="panel"><h3>➕ Manual Credit — Still Works</h3><div class="grid3"><div><label>Amount £</label><input id="creditAmount" type="number" placeholder="e.g. 100"></div><div><label>Reason</label><input id="creditReason" placeholder="e.g. Client paid"></div><div><label>Link</label><input id="creditLink" placeholder="https://..."></div></div><button class="btn g" onclick="creditRealBalance()">✅ Credit Now</button><p id="creditRes"></p></div>
<div class="panel"><h3>⏳ DONE Tasks — Auto-Crediting Every 2s</h3><table><tr><th>Task</th><th>Est.</th><th>Will Credit</th><th>Status</th></tr><tbody id="pendingBody"></tbody></table></div>
<div class="panel"><h3>📜 Money History — Live</h3><table><tr><th>Type</th><th>Amount</th><th>Reason</th><th>Status</th><th>Date</th></tr><tbody id="moneyBody"></tbody></table></div>
<div class="panel"><h3>📋 Log</h3><div class="log" id="logBox">Loading...</div></div>
</div>
<script>
const DEFAULT_SUPA_URL="https://ipyvewpjtpgfuqfwizlr.supabase.co"; const DEFAULT_SUPA_KEY="sb_publishable_0rAiG41KwNmToFlG91RbyQ_K8bJSBdj";
function getCfg(){ try{ return JSON.parse(localStorage.getItem('cedars_api_cfg')||'{}'); }catch(e){ return {}; } } const CFG=getCfg();
const SUPA_URL=(CFG.supaUrl||DEFAULT_SUPA_URL).replace(/\/rest\/v1\/?$/,'').replace(/\/$/,''); const SUPA_KEY=CFG.supaKey||DEFAULT_SUPA_KEY;
const sb=window.supabase.createClient(SUPA_URL,SUPA_KEY); const el=id=>document.getElementById(id);
const fmt=n=>'£'+Number(n||0).toLocaleString('en-US',{minimumFractionDigits:2});
let wallet=null, lastBal=null, sessionStart=null;
function log(m){ el('logBox').innerHTML=`[${new Date().toLocaleTimeString()}] ${m}<br>`+el('logBox').innerHTML; }
// 2 SECOND BALANCE SYNC - THE CORE YOU ASKED FOR
async function syncBalance2s(){
  try{
    const w=await sb.from('wallets').select('*').eq('user_id','admin-001').single();
    if(w.error) throw w.error; wallet=w.data;
    if(sessionStart===null){ sessionStart=Number(wallet.balance||0); lastBal=sessionStart; }
    const cur=Number(wallet.balance||0);
    if(cur!==lastBal){ const diff=cur-lastBal; log(`💰 BALANCE ${diff>0?'+':''}${fmt(diff)} → ${fmt(cur)} — Auto-accumulated`); lastBal=cur; }
    el('conn').innerText='🟢 LIVE 2s'; el('conn').className='badge on';
    el('realBalance').innerText=fmt(cur); el('realEarned').innerText=fmt(wallet.total_earned); el('realWithdrawn').innerText=fmt(wallet.total_withdrawn);
    el('balChange').innerText=`+${fmt(cur-sessionStart)} this session | Never resets`;
    el('lastSync').innerText=new Date().toLocaleTimeString();
  }catch(e){ el('conn').innerText='🔴 ERROR: '+e.message; }
}
async function loadAll(){
  await syncBalance2s();
  try{
    const t=await sb.from('money_transactions').select('*').order('created_at',{ascending:false}).limit(50);
    const txns=t.data||[]; el('pendingW').innerText=txns.filter(x=>x.type==='WITHDRAW'&&x.status==='PENDING').length;
    el('moneyBody').innerHTML=txns.map(x=>`<tr><td><b>${x.type}</b></td><td>${fmt(x.amount)}</td><td><small>${x.reason||''}</small></td><td><span class="pill ${x.status==='PAID'?'ok':'pend'}">${x.status}</span></td><td><small>${x.created_at?new Date(x.created_at).toLocaleString():''}</small></td></tr>`).join('')||'<tr><td colspan="5">No transactions yet — Start Engine in 06</td></tr>';
    const p=await sb.from('engine_opportunities').select('*').eq('status','DONE').eq('is_paid',false).order('updated_at',{ascending:false}).limit(10);
    el('pendingBody').innerHTML=(p.data||[]).map(o=>`<tr><td><b>${o.title||''}</b></td><td>${fmt(o.value_estimate)}</td><td><b style="color:#4ADE80">+${fmt(o.value_estimate)} in ≤2s</b></td><td><span class="pill pend">Auto-crediting</span></td></tr>`).join('')||'<tr><td colspan="4">No DONE tasks waiting — Engine is sourcing every 1s</td></tr>';
  }catch(e){ log('❌ '+e.message); }
}
async function creditRealBalance(){ const amt=Number(el('creditAmount').value), reason=el('creditReason').value.trim(), link=el('creditLink').value.trim(); if(!amt||amt<=0) return el('creditRes').innerText='❌ Amount >0'; if(!reason) return el('creditRes').innerText='❌ Reason required'; const nb=Number(wallet.balance||0)+amt, ne=Number(wallet.total_earned||0)+amt; await sb.from('wallets').update({balance:nb,total_earned:ne}).eq('user_id','admin-001'); await sb.from('money_transactions').insert([{user_id:'admin-001',type:'CREDIT',amount:amt,reason,link,status:'PAID'}]); el('creditRes').innerText=`✅ Credited ${fmt(amt)} — New ${fmt(nb)}`; loadAll(); }
loadAll();
setInterval(syncBalance2s,2000); // <-- BALANCE EVERY 2 SECONDS
setInterval(loadAll,10000); // Full history every 10s
</script></body></html>
