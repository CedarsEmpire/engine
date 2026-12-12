<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>08 - Roles | CEDARS</title><script src="https://cdn.jsdelivr.net/npm/@supabase/supabase-js@2"></script>
<style>*{box-sizing:border-box}body{margin:0;background:#0F172A;color:#E2E8F0;font-family:Inter,Arial,sans-serif}.top{background:#111827;padding:14px 18px;display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:10px}.top b{color:#FACC15;font-size:20px}.badge{padding:6px 10px;border-radius:999px;font-weight:800;font-size:12px;background:#EF4444;color:#fff}.badge.on{background:#22C55E;color:#000}.nav{background:#1E293B;padding:10px 18px;overflow-x:auto;white-space:nowrap}.nav a{color:#fff;text-decoration:none;margin-right:14px;font-size:13px}.nav a.active{color:#FACC15;font-weight:800}.main{padding:18px;max-width:1100px;margin:auto}.panel{background:#1E293B;border:1px solid #334155;border-radius:16px;padding:16px;margin-top:14px}.okBox{background:#14532D;border:1px solid #22C55E;padding:12px;border-radius:12px;font-size:13px;line-height:1.6}.warn{background:#422006;border:1px solid #F59E0B;padding:12px;border-radius:12px;font-size:13px}.grid2{display:grid;grid-template-columns:1fr 1fr;gap:12px}.grid3{display:grid;grid-template-columns:1fr 1fr 1fr;gap:12px}.kpi{background:#0F172A;border:1px solid #334155;border-radius:12px;padding:12px;text-align:center}.kpi b{font-size:22px}table{width:100%;border-collapse:collapse;font-size:13px}th{background:#0F172A;text-align:left;padding:10px;color:#94A3B8}td{padding:10px;border-bottom:1px solid #334155;vertical-align:top}input,select{width:100%;background:#0F172A;border:1px solid #334155;color:#fff;padding:10px;border-radius:10px;margin:6px 0 10px}label{font-size:12px;color:#94A3B8}.btn{background:#FACC15;border:0;padding:10px 14px;border-radius:10px;font-weight:800;cursor:pointer;margin-right:6px;margin-bottom:6px}.btn.g{background:#22C55E}.btn.d{background:#334155;color:#fff}.btn.r{background:#EF4444;color:#fff}.btn.b{background:#3B82F6;color:#fff}.pill{padding:4px 8px;border-radius:999px;font-size:11px;font-weight:700;background:#334155}.pill.ok{background:#14532D;color:#4ADE80}.pill.pend{background:#713F12;color:#FACC15}.pill.no{background:#7F1D1D;color:#FECACA}.pill.info{background:#1E3A8A;color:#93C5FD}.log{font-size:12px;line-height:1.7;background:#0F172A;border:1px solid #334155;border-radius:12px;padding:12px;max-height:280px;overflow:auto}@media(max-width:800px){.grid2,.grid3{grid-template-columns:1fr}}</style></head><body>
<div class="top"><div><b>💎 CEDARS — ROLES</b><br><small style="color:#CBD5E1">Page 08 — Who can do what • Admin / Editor / Viewer</small></div><div><span id="conn" class="badge">CONNECTING...</span> <button class="btn d" onclick="loadAll()">↻ Refresh</button></div></div>
<div class="nav"><a href="01-overview.html">Overview</a><a href="02-users.html">Members</a><a href="03-money.html">Money</a><a href="04-referrals.html">Referrals</a><a href="05-daily.html">Daily Credit</a><a href="06-engines.html">Engine</a><a href="07-reports.html">Reports</a><a class="active" href="08-roles.html">Roles</a><a href="09-audit.html">Audit</a><a href="10-settings.html">Settings</a></div>
<div class="main">
<div class="panel"><h3>🛡️ Role Matrix — What Each Role Can Do</h3><div class="okBox"><b>ADMIN:</b> Everything — Money, Engine, Roles, Settings.<br><b>EDITOR:</b> Can mark DONE, verify tasks, add sources. CANNOT credit money or change roles.<br><b>VIEWER:</b> Read-only — can see reports, cannot change anything.</div>
<div class="grid3" style="margin-top:12px"><div class="kpi"><small>Admins</small><br><b id="kAdmin">—</b></div><div class="kpi"><small>Editors</small><br><b id="kEditor">—</b></div><div class="kpi"><small>Viewers</small><br><b id="kViewer">—</b></div></div></div>

<div class="panel"><h3>➕ Add / Update Member Role</h3><p style="font-size:12px;color:#94A3B8">Uses table <b>app_users</b> — NOT a fake `roles` table. If you see MISSING TABLE in benchmark, run SQL in 10.</p>
<div class="grid3"><div><label>User ID *</label><input id="uId" placeholder="e.g. admin-001"></div><div><label>Name</label><input id="uName" placeholder="e.g. John"></div><div><label>Role</label><select id="uRole"><option>ADMIN</option><option>EDITOR</option><option>VIEWER</option></select></div></div>
<button class="btn g" onclick="saveUser()">💾 Save Role</button><p id="saveRes"></p></div>

<div class="panel"><h3>⚡ API Benchmark</h3><table><tr><th>API / Table</th><th>Purpose</th><th>Latency</th><th>Status</th><th>Rows</th></tr><tbody id="benchBody"><tr><td colspan="5">Benchmarking...</td></tr></tbody></table><button class="btn b" onclick="loadAll()">⚡ Re-Run Benchmark</button></div>

<div class="panel"><h3>👥 Members + Roles</h3><table><tr><th>User ID</th><th>Name</th><th>Role</th><th>Created</th><th>Action</th></tr><tbody id="userBody"></tbody></table></div>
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
let bench=[], users=[];
function log(m){ el('logBox').innerHTML=`[${new Date().toLocaleTimeString()}] ${m}<br>`+el('logBox').innerHTML; }
async function timed(name,purpose,fn){ const t0=performance.now(); try{ const res=await fn(); const ms=Math.round(performance.now()-t0); const ok=!res.error; bench.push({name,purpose,ms,ok,rows:Array.isArray(res.data)?res.data.length:(res.data?1:0),err:res.error?res.error.message:''}); return res; }catch(e){ const ms=Math.round(performance.now()-t0); bench.push({name,purpose,ms,ok:false,rows:0,err:e.message}); return {data:null,error:{message:e.message}}; } }
function renderBench(){ el('benchBody').innerHTML=bench.map(b=>`<tr><td><b>${b.name}</b></td><td>${b.purpose}</td><td><b style="color:${b.ms<500?'#4ADE80':b.ms<1500?'#FACC15':'#F87171'}">${b.ms}ms</b></td><td><span class="pill ${b.ok?'ok':'no'}">${b.ok?'✅ OK':'❌ FAIL'}</span><br><small>${b.err||''}</small></td><td>${b.rows}</td></tr>`).join(''); }
async function loadAll(){
  bench=[];
  try{
    const r=await timed('app_users','Members + roles list',()=>sb.from('app_users').select('*').order('created_at',{ascending:false}).limit(100));
    await timed('wallets','Check wallet exists for admin',()=>sb.from('wallets').select('user_id').eq('user_id','admin-001').limit(1));
    await timed('engine_logs','Audit log write test (read)',()=>sb.from('engine_logs').select('id').limit(1));
    if(r.error) throw r.error;
    users=r.data||[]; el('conn').innerText='🟢 LIVE'; el('conn').className='badge on';
    el('kAdmin').innerText=users.filter(u=>u.role==='ADMIN').length; el('kEditor').innerText=users.filter(u=>u.role==='EDITOR').length; el('kViewer').innerText=users.filter(u=>u.role==='VIEWER').length;
    el('userBody').innerHTML=users.map(u=>`<tr><td><b>${u.user_id}</b></td><td>${u.user_name||u.name||''}</td><td><span class="pill ${u.role==='ADMIN'?'ok':u.role==='EDITOR'?'info':'pend'}">${u.role}</span></td><td><small>${u.created_at?new Date(u.created_at).toLocaleString():''}</small></td><td><button class="btn b" onclick="setRole('${u.user_id}','ADMIN')">Make Admin</button> <button class="btn d" onclick="setRole('${u.user_id}','EDITOR')">Editor</button> <button class="btn r" onclick="delUser('${u.user_id}')">Delete</button></td></tr>`).join('')||'<tr><td colspan="5">No users yet — Add admin-001 below</td></tr>';
    renderBench(); log(`✅ Roles loaded — ${users.length} users`);
  }catch(e){ el('conn').innerText='🔴 ERROR: '+e.message; log('❌ '+e.message+' — Run SQL in 10-settings to create app_users'); renderBench(); }
}
async function saveUser(){
  const id=el('uId').value.trim(), name=el('uName').value.trim(), role=el('uRole').value;
  if(!id) return el('saveRes').innerText='❌ User ID required';
  const {error}=await sb.from('app_users').upsert([{user_id:id,user_name:name||id,role}],{onConflict:'user_id'});
  if(error) return el('saveRes').innerText='❌ '+error.message;
  el('saveRes').innerText='✅ Saved '+id+' as '+role; await sb.from('engine_logs').insert([{worker_name:'Roles',action:'ROLE SET '+role,detail:id+' -> '+role}]); loadAll();
}
async function setRole(id,role){ await sb.from('app_users').update({role}).eq('user_id',id); loadAll(); }
async function delUser(id){ if(!confirm('Delete '+id+'?')) return; await sb.from('app_users').delete().eq('user_id',id); loadAll(); }
loadAll();
</script></body></html>
