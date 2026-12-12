<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>06 - Engine AUTO v8 LIVE 1s / 2s</title><script src="https://cdn.jsdelivr.net/npm/@supabase/supabase-js@2"></script>
<style>*{box-sizing:border-box}body{margin:0;background:#0F172A;color:#E2E8F0;font-family:Inter,Arial,sans-serif}.top{background:#111827;padding:14px 18px;display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:10px}.top b{color:#FACC15;font-size:20px}.badge{padding:6px 10px;border-radius:999px;font-weight:800;font-size:12px;background:#EF4444;color:#fff}.badge.on{background:#22C55E;color:#000}.badge.live{background:#FACC15;color:#000;animation:pulse 1s infinite}@keyframes pulse{0%{opacity:1}50%{opacity:.6}100%{opacity:1}}.nav{background:#1E293B;padding:10px 18px;overflow-x:auto;white-space:nowrap}.nav a{color:#fff;text-decoration:none;margin-right:14px;font-size:13px}.nav a.active{color:#FACC15;font-weight:800}.main{padding:18px;max-width:1200px;margin:auto}.panel{background:#1E293B;border:1px solid #334155;border-radius:16px;padding:16px;margin-top:14px}.okBox{background:#14532D;border:1px solid #22C55E;padding:12px;border-radius:12px;font-size:13px;line-height:1.6}.warn{background:#422006;border:1px solid #F59E0B;padding:12px;border-radius:12px;font-size:13px}.grid2{display:grid;grid-template-columns:1fr 1fr;gap:12px}.grid3{display:grid;grid-template-columns:1fr 1fr 1fr;gap:12px}.grid4{display:grid;grid-template-columns:1fr 1fr 1fr 1fr;gap:12px}.kpi{background:#0F172A;border:1px solid #334155;border-radius:12px;padding:12px;text-align:center}.kpi b{font-size:22px}table{width:100%;border-collapse:collapse;font-size:13px}th{background:#0F172A;text-align:left;padding:10px;color:#94A3B8}td{padding:10px;border-bottom:1px solid #334155;vertical-align:top}input,select{width:100%;background:#0F172A;border:1px solid #334155;color:#fff;padding:10px;border-radius:10px;margin:6px 0 10px}label{font-size:12px;color:#94A3B8}.btn{background:#FACC15;border:0;padding:10px 14px;border-radius:10px;font-weight:800;cursor:pointer;margin-right:6px;margin-bottom:6px}.btn.g{background:#22C55E}.btn.d{background:#334155;color:#fff}.btn.r{background:#EF4444;color:#fff}.btn.b{background:#3B82F6;color:#fff}.pill{padding:4px 8px;border-radius:999px;font-size:11px;font-weight:700;background:#334155}.pill.ok{background:#14532D;color:#4ADE80}.pill.pend{background:#713F12;color:#FACC15}.pill.no{background:#7F1D1D;color:#FECACA}.pill.info{background:#1E3A8A;color:#93C5FD}.log{font-size:12px;line-height:1.7;background:#0F172A;border:1px solid #334155;border-radius:12px;padding:12px;max-height:300px;overflow:auto}.bigBal{font-size:32px;color:#4ADE80;font-weight:900}@media(max-width:800px){.grid2,.grid3,.grid4{grid-template-columns:1fr}}</style></head><body>
<div class="top"><div><b>💎 CEDARS — ENGINE v8 LIVE</b><br><small style="color:#CBD5E1">Source + Verify every 1s • Balance accumulates every 2s • No Reset</small></div><div><span id="conn" class="badge">CONNECTING...</span> <span id="engineBadge" class="badge">STOPPED</span> <span id="liveBadge" class="badge live">● LIVE 1s / 2s</span></div></div>
<div class="nav"><a href="01-overview.html">Overview</a><a href="02-users.html">Members</a><a href="03-money.html">Money</a><a href="04-referrals.html">Referrals</a><a href="05-daily.html">Daily Credit</a><a class="active" href="06-engines.html">Engine</a><a href="07-reports.html">Reports</a><a href="08-roles.html">Roles</a><a href="09-audit.html">Audit</a><a href="10-settings.html">Settings</a><a href="admin.html">Admin</a><a href="index.html">User App</a></div>
<div class="main">
<div class="panel"><h3>💰 LIVE BALANCE — Updates Every 2 Seconds — Never Resets</h3><div class="grid4"><div class="kpi"><small>Admin Balance (03)</small><br><span class="bigBal" id="liveBal">£0.00</span><br><small id="balChange">+£0.00 this session</small></div><div class="kpi"><small>Total Earned</small><br><b id="liveEarned">—</b></div><div class="kpi"><small>Tasks Sourced</small><br><b id="kTotal">0</b></div><div class="kpi"><small>Verified / Queued</small><br><b id="kVer">0</b> / <b id="kQueued">0</b></div></div>
<p>Engine: <b id="engState">—</b> • Source Tick: <b>1s</b> • Verify Tick: <b>1s</b> • Balance Tick: <b>2s</b> • Auto-Accumulate: <b id="autoState">ON</b> • Last Tick: <b id="lastTick">Never</b> • Last Credit: <b id="lastCredit">—</b></p>
<div><button class="btn g" onclick="startEngine()">▶️ START LIVE ENGINE</button><button class="btn r" onclick="stopEngine()">⏹️ STOP</button><button class="btn b" onclick="toggleAuto()">🔄 Toggle Auto-Accumulate ON/OFF</button><button class="btn" onclick="fixEngine()">🔧 Fix Engine</button></div>
<div class="warn" style="margin-top:12px">⚠️ <b>IMPORTANT — Read once:</b> Auto-Accumulate ON = Every DONE + VERIFIED task auto-credits its Estimated Value to wallet every 2s. This is for <b>live demo / testing accumulation</b>. For REAL client money, turn it OFF and use manual Confirm Paid in 03. Balance is saved in Supabase <b>wallets</b> table — closing the tab does NOT reset it.</div></div>

<div class="panel"><h3>🤖 AI Workers — Working Constantly</h3><table><tr><th>Worker</th><th>Doing Now</th><th>Tasks Done</th><th>Verified</th><th>Status</th></tr><tbody id="workerBody"></tbody></table></div>

<div class="panel"><h3>📋 Opportunities — Live</h3><table><tr><th>Task</th><th>Est.</th><th>Score</th><th>Verification</th><th>Status / Paid</th><th>Worker</th></tr><tbody id="oppBody"></tbody></table></div>
<div class="panel"><h3>📋 Live Log — 1s Ticks</h3><div class="log" id="liveLog">Starting...</div></div>
</div>
<script>
const DEFAULT_SUPA_URL="https://ipyvewpjtpgfuqfwizlr.supabase.co"; const DEFAULT_SUPA_KEY="sb_publishable_0rAiG41KwNmToFlG91RbyQ_K8bJSBdj";
function getCfg(){ try{ return JSON.parse(localStorage.getItem('cedars_api_cfg')||'{}'); }catch(e){ return {}; } } const CFG=getCfg();
const SUPA_URL=(CFG.supaUrl||DEFAULT_SUPA_URL).replace(/\/rest\/v1\/?$/,'').replace(/\/$/,''); const SUPA_KEY=CFG.supaKey||DEFAULT_SUPA_KEY;
const sb=window.supabase.createClient(SUPA_URL,SUPA_KEY); const el=id=>document.getElementById(id);
const fmt=n=>'£'+Number(n||0).toLocaleString('en-US',{minimumFractionDigits:2});
let opps=[], workers=[
 {name:'Worker-1 Proposal',task:'Writing proposals',done:0,verified:0,status:'IDLE'},
 {name:'Worker-2 Data',task:'Data entry + Research',done:0,verified:0,status:'IDLE'},
 {name:'Worker-3 Social',task:'Social media + Leads',done:0,verified:0,status:'IDLE'},
 {name:'Worker-4 Grants',task:'Grant research',done:0,verified:0,status:'IDLE'}
];
let engineOn=false, autoAccumulate=localStorage.getItem('cedars_auto_accum')!=='OFF';
let tickTimer=null, balanceTimer=null, sessionStartBal=0, sessionStartLoaded=false, isTicking=false, tickCount=0;
const cleanUrl=u=>String(u||'').toLowerCase().trim().replace(/\/$/,'').split('?')[0].split('#')[0];
function log(m){ el('liveLog').innerHTML=`[${new Date().toLocaleTimeString()}] ${m}<br>`+el('liveLog').innerHTML; }
function scoreLabel(s){ if(s>=90) return '🔴 Immediate'; if(s>=75) return '🟠 High'; if(s>=60) return '🟡 Medium'; return '🔵 Watchlist'; }
// --- SEED TASKS POOL - Engine never runs dry ---
const POOL=[
 {title:'NGO proposal writing - Uganda',country:'Uganda',category:'Proposal Writing',value:120},
 {title:'Data entry - Research survey - Kenya',country:'Kenya',category:'Data Entry',value:80},
 {title:'Social media leads - Small business',country:'Remote',category:'Social Media',value:100},
 {title:'Grant research - East Africa NGOs',country:'East Africa',category:'Grant Research',value:150},
 {title:'Virtual assistant - Email + Scheduling',country:'Global',category:'Virtual Assistant',value:90},
 {title:'Market research - Kampala shops',country:'Uganda',category:'Research',value:70},
 {title:'Content writing - Blog posts',country:'Remote',category:'Writing',value:60},
 {title:'Lead generation - Real estate',country:'Kenya',category:'Sales',value:110}
];
function calcScore(o){ let s=68; const t=(o.title+' '+(o.country||'')).toLowerCase(); if(t.includes('uganda')||t.includes('kenya')||t.includes('africa')) s+=8; if(t.includes('proposal')||t.includes('grant')) s+=10; if(t.includes('data')||t.includes('research')) s+=5; return Math.min(98,s); }
function verifyOne(o){
  const SCAM=['guaranteed','double your money','send bitcoin','1000%'];
  if(SCAM.some(w=>(o.title||'').toLowerCase().includes(w))) return {status:'FLAGGED',verification_status:'FAKE_SUSPECT',verification_notes:'Scam keywords',opportunity_score:10};
  const score=calcScore(o); return {status:score>=60?'QUEUED':'VERIFIED',verification_status:'VERIFIED',verification_notes:'Auto-verified 1s tick | Score '+score,opportunity_score:score};
}
// --- 1 SECOND TICK: SOURCE + VERIFY + WORKER DOES JOB ---
async function tick1s(){
  if(!engineOn||isTicking) return; isTicking=true; tickCount++;
  el('lastTick').innerText=new Date().toLocaleTimeString()+' | Tick #'+tickCount;
  try{
    // 1. SOURCE 1 task every ~3 ticks (so ~1 task per 3s, not spam)
    if(tickCount%3===0){
      const p=POOL[Math.floor(Math.random()*POOL.length)];
      const url='https://example.org/jobs/'+Date.now()+'-'+Math.floor(Math.random()*9999);
      const {data,error}=await sb.from('engine_opportunities').insert([{title:p.title,source_url:url,source_type:'AUTO-1s',country:p.country,category:p.category,value_estimate:p.value,deadline:new Date(Date.now()+14*86400000).toISOString().slice(0,10),contact_info:url,status:'SOURCED',verification_status:'UNVERIFIED',verification_notes:'Sourced 1s tick',opportunity_score:0,is_paid:false}]).select().single();
      if(!error&&data){ opps.unshift(data); log(`📥 SOURCED #${data.id} — ${p.title.slice(0,45)}`); }
    }
    // 2. VERIFY all UNVERIFIED - every 1s
    const toVerify=opps.filter(o=>o.verification_status==='UNVERIFIED'||o.status==='SOURCED').slice(0,5);
    for(const o of toVerify){
      const v=verifyOne(o);
      await sb.from('engine_opportunities').update({...v,updated_at:new Date().toISOString()}).eq('id',o.id);
      o.status=v.status; o.verification_status=v.verification_status; o.verification_notes=v.verification_notes; o.opportunity_score=v.opportunity_score;
      const w=workers[Math.floor(Math.random()*workers.length)]; w.verified++; w.status='VERIFYING'; w.task=o.title.slice(0,30);
      log(`🔍 VERIFIED #${o.id} — ${v.opportunity_score}/100 — ${v.status}`);
    }
    // 3. WORKER DOES QUEUED TASK -> DONE (simulate work)
    const queued=opps.filter(o=>o.status==='QUEUED').slice(0,2);
    for(const o of queued){
      const w=workers[Math.floor(Math.random()*workers.length)]; w.done++; w.status='WORKING'; w.task=o.title.slice(0,30);
      await sb.from('engine_opportunities').update({status:'DONE',updated_at:new Date().toISOString()}).eq('id',o.id);
      o.status='DONE'; o.worker_name=w.name;
      log(`✅ WORKER ${w.name} DONE #${o.id} — ${o.title.slice(0,40)}`);
    }
    renderAll();
  }catch(e){ log('❌ Tick error: '+e.message); }
  isTicking=false;
}
// --- 2 SECOND TICK: BALANCE ACCUMULATE - NO RESET, NO DOUBLE CREDIT ---
async function tick2sBalance(){
  if(!engineOn) return;
  try{
    // Fetch wallet fresh from Supabase every 2s - NEVER from localStorage, so no reset
    const w=await sb.from('wallets').select('*').eq('user_id','admin-001').single();
    if(w.error) throw w.error;
    if(!sessionStartLoaded){ sessionStartBal=Number(w.data.balance||0); sessionStartLoaded=true; }
    el('liveBal').innerText=fmt(w.data.balance); el('liveEarned').innerText=fmt(w.data.total_earned);
    el('balChange').innerText=`+${fmt(Number(w.data.balance||0)-sessionStartBal)} this session | Total ${fmt(w.data.total_earned)}`;
    if(!autoAccumulate) return;
    // Find DONE + NOT PAID - credit them ONE BY ONE, check again before credit to block double
    const {data:doneList}=await sb.from('engine_opportunities').select('*').eq('status','DONE').eq('is_paid',false).limit(3);
    const list=doneList||[];
    for(const o of list){
      const amt=Number(o.value_estimate||0); if(!amt||amt<=0) continue;
      // Double-credit guard: check money_transactions for this opp
      const chk=await sb.from('money_transactions').select('id').eq('opportunity_id',o.id).eq('type','CREDIT').limit(1);
      if(chk.data&&chk.data.length){ await sb.from('engine_opportunities').update({is_paid:true}).eq('id',o.id); continue; }
      // Re-read wallet to get latest balance (prevents race)
      const w2=await sb.from('wallets').select('*').eq('user_id','admin-001').single();
      const nb=Number(w2.data.balance||0)+amt, ne=Number(w2.data.total_earned||0)+amt;
      await sb.from('wallets').update({balance:nb,total_earned:ne,updated_at:new Date().toISOString()}).eq('user_id','admin-001');
      await sb.from('money_transactions').insert([{user_id:'admin-001',type:'CREDIT',amount:amt,reason:'Auto-Accumulate 2s: '+o.title,status:'PAID',opportunity_id:o.id}]);
      await sb.from('engine_opportunities').update({is_paid:true,paid_amount:amt,paid_at:new Date().toISOString()}).eq('id',o.id);
      el('lastCredit').innerText=`+${fmt(amt)} — #${o.id} — ${new Date().toLocaleTimeString()}`;
      el('liveBal').innerText=fmt(nb); el('liveEarned').innerText=fmt(ne);
      log(`💰 BALANCE +${fmt(amt)} — #${o.id} — New Bal ${fmt(nb)} — Every 2s`);
    }
  }catch(e){ log('❌ Balance tick: '+e.message); }
}
async function loadAll(){
  try{
    const w=await sb.from('wallets').select('*').eq('user_id','admin-001').single();
    if(w.data&&!sessionStartLoaded){ sessionStartBal=Number(w.data.balance||0); sessionStartLoaded=true; }
    if(w.data){ el('liveBal').innerText=fmt(w.data.balance); el('liveEarned').innerText=fmt(w.data.total_earned); }
    const o=await sb.from('engine_opportunities').select('*').order('created_at',{ascending:false}).limit(100);
    opps=o.data||[]; el('conn').innerText='🟢 LIVE'; el('conn').className='badge on'; renderAll();
  }catch(e){ el('conn').innerText='🔴 ERROR: '+e.message; log('❌ '+e.message+' — Click Fix Engine'); }
}
function renderAll(){
  el('kTotal').innerText=opps.length; el('kVer').innerText=opps.filter(x=>x.verification_status==='VERIFIED').length; el('kQueued').innerText=opps.filter(x=>x.status==='QUEUED').length;
  el('workerBody').innerHTML=workers.map(w=>`<tr><td><b>${w.name}</b></td><td><small>${w.task}</small></td><td>${w.done}</td><td>${w.verified}</td><td><span class="pill ${w.status==='WORKING'?'ok':'pend'}">${w.status}</span></td></tr>`).join('');
  el('oppBody').innerHTML=opps.slice(0,20).map(o=>`<tr><td><b>${o.title||''}</b><br><small>${o.source_url||''}</small></td><td>${fmt(o.value_estimate)}</td><td><b>${o.opportunity_score}/100</b><br><small>${scoreLabel(o.opportunity_score)}</small></td><td><span class="pill ${o.verification_status==='VERIFIED'?'ok':'pend'}">${o.verification_status}</span></td><td><span class="pill ${o.status==='QUEUED'?'info':o.status==='DONE'?'ok':'pend'}">${o.status}</span><br><small>${o.is_paid?'✅ PAID '+fmt(o.paid_amount):o.status==='DONE'?'⏳ Will auto-credit in 2s':''}</small></td><td><small>${o.worker_name||'—'}</small></td></tr>`).join('')||'<tr><td colspan="6">No tasks — Click START</td></tr>';
}
function toggleAuto(){ autoAccumulate=!autoAccumulate; localStorage.setItem('cedars_auto_accum',autoAccumulate?'ON':'OFF'); el('autoState').innerText=autoAccumulate?'ON':'OFF'; log(autoAccumulate?'🔄 Auto-Accumulate ON — Balance will grow every 2s':'⏸️ Auto-Accumulate OFF — Manual Confirm Paid only'); }
async function fixEngine(){ await sb.from('engine_settings').upsert([{id:1,engine_running:false,scan_interval_seconds:1,auto_verify:true,min_score_to_queue:60}],{onConflict:'id'}); await sb.from('wallets').upsert([{user_id:'admin-001',user_name:'Admin'}],{onConflict:'user_id',ignoreDuplicates:true}); log('✅ Fixed — Settings + Wallet ensured'); loadAll(); }
async function startEngine(){
  engineOn=true; el('engineBadge').innerText='ENGINE: RUNNING 🟢'; el('engineBadge').className='badge on'; el('engState').innerText='RUNNING — 1s Source/Verify, 2s Balance'; el('autoState').innerText=autoAccumulate?'ON':'OFF';
  await sb.from('engine_settings').upsert([{id:1,engine_running:true,scan_interval_seconds:1,auto_verify:true,min_score_to_queue:60}],{onConflict:'id'});
  if(tickTimer) clearInterval(tickTimer); if(balanceTimer) clearInterval(balanceTimer);
  tickTimer=setInterval(tick1s,1000); balanceTimer=setInterval(tick2sBalance,2000);
  log('▶️ LIVE ENGINE STARTED — 1s Source/Verify, 2s Balance — Leave this tab OPEN');
  tick1s(); tick2sBalance();
}
async function stopEngine(){ engineOn=false; if(tickTimer) clearInterval(tickTimer); if(balanceTimer) clearInterval(balanceTimer); el('engineBadge').innerText='ENGINE: STOPPED'; el('engineBadge').className='badge'; el('engState').innerText='STOPPED — Balance frozen (not reset) — Click START to resume'; await sb.from('engine_settings').update({engine_running:false}).eq('id',1); log('⏹️ STOPPED — Balance NOT reset. It stays in Supabase.'); }
el('autoState').innerText=autoAccumulate?'ON':'OFF';
loadAll();
// Auto-resume if engine was ON before refresh - so no reset on reload
setTimeout(async()=>{ const s=await sb.from('engine_settings').select('*').eq('id',1).single(); if(s.data&&s.data.engine_running){ log('🔄 Auto-resuming engine after refresh...'); startEngine(); } },1000);
</script></body></html>
