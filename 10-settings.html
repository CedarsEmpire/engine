<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>10 - Settings | CEDARS</title><script src="https://cdn.jsdelivr.net/npm/@supabase/supabase-js@2"></script>
<style>*{box-sizing:border-box}body{margin:0;background:#0F172A;color:#E2E8F0;font-family:Inter,Arial,sans-serif}.top{background:#111827;padding:14px 18px;display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:10px}.top b{color:#FACC15;font-size:20px}.badge{padding:6px 10px;border-radius:999px;font-weight:800;font-size:12px;background:#EF4444;color:#fff}.badge.on{background:#22C55E;color:#000}.nav{background:#1E293B;padding:10px 18px;overflow-x:auto;white-space:nowrap}.nav a{color:#fff;text-decoration:none;margin-right:14px;font-size:13px}.nav a.active{color:#FACC15;font-weight:800}.main{padding:18px;max-width:1100px;margin:auto}.panel{background:#1E293B;border:1px solid #334155;border-radius:16px;padding:16px;margin-top:14px}.okBox{background:#14532D;border:1px solid #22C55E;padding:12px;border-radius:12px;font-size:13px;line-height:1.6}.warn{background:#422006;border:1px solid #F59E0B;padding:12px;border-radius:12px;font-size:13px}.grid2{display:grid;grid-template-columns:1fr 1fr;gap:12px}.grid3{display:grid;grid-template-columns:1fr 1fr 1fr;gap:12px}table{width:100%;border-collapse:collapse;font-size:13px}th{background:#0F172A;text-align:left;padding:10px;color:#94A3B8}td{padding:10px;border-bottom:1px solid #334155;vertical-align:top}input,select,textarea{width:100%;background:#0F172A;border:1px solid #334155;color:#fff;padding:10px;border-radius:10px;margin:6px 0 10px;font-family:monospace}label{font-size:12px;color:#94A3B8}.btn{background:#FACC15;border:0;padding:10px 14px;border-radius:10px;font-weight:800;cursor:pointer;margin-right:6px;margin-bottom:6px}.btn.g{background:#22C55E}.btn.d{background:#334155;color:#fff}.btn.r{background:#EF4444;color:#fff}.btn.b{background:#3B82F6;color:#fff}.pill{padding:4px 8px;border-radius:999px;font-size:11px;font-weight:700;background:#334155}.pill.ok{background:#14532D;color:#4ADE80}.pill.pend{background:#713F12;color:#FACC15}.pill.no{background:#7F1D1D;color:#FECACA}.log{font-size:12px;line-height:1.7;background:#0F172A;border:1px solid #334155;border-radius:12px;padding:12px;max-height:280px;overflow:auto}pre{background:#0F172A;border:1px solid #334155;border-radius:12px;padding:12px;font-size:11px;overflow:auto;white-space:pre-wrap;word-break:break-word}@media(max-width:800px){.grid2,.grid3{grid-template-columns:1fr}}</style></head><body>
<div class="top"><div><b>💎 CEDARS — SETTINGS</b><br><small style="color:#CBD5E1">Page 10 — Supabase + Engine Settings + Full SQL + Benchmark All APIs</small></div><div><span id="conn" class="badge">CONNECTING...</span> <button class="btn d" onclick="loadAll()">↻ Refresh</button></div></div>
<div class="nav"><a href="01-overview.html">Overview</a><a href="02-users.html">Members</a><a href="03-money.html">Money</a><a href="04-referrals.html">Referrals</a><a href="05-daily.html">Daily Credit</a><a href="06-engines.html">Engine</a><a href="07-reports.html">Reports</a><a href="08-roles.html">Roles</a><a href="09-audit.html">Audit</a><a class="active" href="10-settings.html">Settings</a></div>
<div class="main">

<div class="panel"><h3>🔌 Supabase Config — Global</h3><div class="okBox">This is the SAME config used by 03, 06, 07, 08, 09. Save once here or in 06 — both write to <b>localStorage cedars_api_cfg</b>. All files also have it hardcoded as fallback.</div>
<div class="grid2"><div><label>Supabase URL * — WITHOUT /rest/v1/</label><input id="cfgSupaUrl" value="https://ipyvewpjtpgfuqfwizlr.supabase.co"></div><div><label>Supabase Publishable Key *</label><input id="cfgSupaKey" value="sb_publishable_0rAiG41KwNmToFlG91RbyQ_K8bJSBdj"></div></div>
<div class="grid2"><div><label>AI Elevator URL (Optional)</label><input id="cfgAiUrl" placeholder="Leave empty = Rule-Based"></div><div><label>AI Elevator Key (Optional)</label><input id="cfgAiKey" type="password" placeholder="Leave empty = Rule-Based"></div></div>
<button class="btn g" onclick="saveCfg()">💾 Save Global Config</button><button class="btn b" onclick="testAll()">🧪 Test + Benchmark All APIs</button><p id="cfgRes"></p><p style="font-size:12px;color:#94A3B8">Current in use: <b id="supaShow">...</b></p></div>

<div class="panel"><h3>⚙️ Engine Settings — From Supabase</h3><div class="grid3"><div><label>Engine Running</label><select id="sRunning"><option value="true">ON</option><option value="false">OFF</option></select></div><div><label>Scan Interval (seconds) — Min 60</label><input id="sInterval" type="number" value="120"></div><div><label>Min Score To Queue</label><input id="sMinScore" type="number" value="60"></div></div>
<button class="btn g" onclick="saveEngine()">💾 Save Engine Settings</button><p id="engRes"></p></div>

<div class="panel"><h3>⚡ API Benchmark — ALL Tables Needed By ALL Files</h3><p style="font-size:12px;color:#94A3B8">Benchmarks: Supabase connection + every table + external jobs APIs. If any row is ❌ MISSING TABLE, copy SQL below into Supabase SQL Editor and Run.</p>
<table><tr><th>API / Table</th><th>Used By</th><th>Latency</th><th>Status</th><th>Rows / Detail</th></tr><tbody id="benchBody"><tr><td colspan="5">Click Test + Benchmark All APIs</td></tr></tbody></table></div>

<div class="panel"><h3>🗄️ FULL SQL — Run Once In Supabase SQL Editor — Creates / Fixes ALL Tables For 03,06,07,08,09,10</h3><p style="font-size:12px;color:#94A3B8">Copy everything in the box below. Paste in Supabase → SQL Editor → New Query → Run. Must say Success.</p>
<pre id="sqlBox">-- ===== CEDARS FULL SQL — ALL FILES 03,06,07,08,09,10 =====
create table if not exists engine_sources (id bigint generated always as identity primary key, name text not null, feed_url text not null, source_type text default 'RSS', is_active boolean default true, last_run_at timestamptz, last_found int default 0, fail_count int default 0, created_at timestamptz default now());
create table if not exists engine_opportunities (id bigint generated always as identity primary key, title text, source_url text, source_type text, country text, category text, value_estimate numeric default 0, deadline date, contact_info text, status text default 'SOURCED', verification_status text default 'UNVERIFIED', verification_notes text, value_score int default 0, probability_score int default 0, speed_score int default 0, fit_score int default 0, scale_score int default 0, opportunity_score int default 0, is_paid boolean default false, paid_amount numeric default 0, paid_at timestamptz, created_at timestamptz default now(), updated_at timestamptz default now());
create table if not exists engine_settings (id bigint primary key, engine_running boolean default false, scan_interval_seconds int default 120, auto_verify boolean default true, min_score_to_queue int default 60);
create table if not exists engine_logs (id bigint generated always as identity primary key, worker_name text, action text, detail text, created_at timestamptz default now());
create table if not exists wallets (id bigint generated always as identity primary key, user_id text not null unique, user_name text, balance numeric default 0, total_earned numeric default 0, total_withdrawn numeric default 0, updated_at timestamptz default now());
create table if not exists money_transactions (id bigint generated always as identity primary key, user_id text, type text, amount numeric default 0, reason text, link text, status text default 'PAID', opportunity_id bigint, created_at timestamptz default now());
create table if not exists app_users (id bigint generated always as identity primary key, user_id text not null unique, user_name text, role text default 'VIEWER', created_at timestamptz default now());
-- Fix old tables
alter table engine_sources add column if not exists fail_count int default 0;
alter table engine_sources add column if not exists last_found int default 0;
alter table engine_opportunities add column if not exists verification_notes text;
alter table engine_opportunities add column if not exists value_score int default 0;
alter table engine_opportunities add column if not exists probability_score int default 0;
alter table engine_opportunities add column if not exists speed_score int default 0;
alter table engine_opportunities add column if not exists fit_score int default 0;
alter table engine_opportunities add column if not exists scale_score int default 0;
alter table engine_opportunities add column if not exists is_paid boolean default false;
alter table engine_opportunities add column if not exists paid_amount numeric default 0;
alter table engine_opportunities add column if not exists paid_at timestamptz;
alter table money_transactions add column if not exists opportunity_id bigint;
alter table app_users add column if not exists user_name text;
-- Defaults
insert into engine_settings (id, engine_running, scan_interval_seconds, auto_verify, min_score_to_queue) values (1,false,120,true,60) on conflict (id) do update set scan_interval_seconds=120;
insert into wallets (user_id,user_name,balance,total_earned,total_withdrawn) values ('admin-001','Admin',0,0,0) on conflict (user_id) do nothing;
insert into app_users (user_id,user_name,role) values ('admin-001','Admin','ADMIN') on conflict (user_id) do update set role='ADMIN';
-- Clean dead sources
delete from engine_sources where feed_url ilike '%jobs.un.org%' or feed_url ilike '%reliefweb.int/jobs/rss%';
insert into engine_sources (name,feed_url,source_type,is_active,fail_count) values ('RemoteOK API','https://remoteok.com/api','API',true,0),('HackerNews Jobs','https://hnrss.org/jobs','RSS',true,0),('WeWorkRemotely','https://weworkremotely.com/categories/remote-programming-jobs.rss','RSS',true,0) on conflict do nothing;
-- RLS OFF for testing
alter table engine_sources disable row level security;
alter table engine_opportunities disable row level security;
alter table engine_settings disable row level security;
alter table engine_logs disable row level security;
alter table wallets disable row level security;
alter table money_transactions disable row level security;
alter table app_users disable row level security;</pre>
<button class="btn b" onclick="copySql()">📋 Copy SQL</button><p id="copyRes"></p></div>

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
let bench=[];
function log(m){ el('logBox').innerHTML=`[${new Date().toLocaleTimeString()}] ${m}<br>`+el('logBox').innerHTML; }
async function timed(name,usedBy,fn){ const t0=performance.now(); try{ const res=await fn(); const ms=Math.round(performance.now()-t0); bench.push({name,usedBy,ms,ok:!res.error,detail:Array.isArray(res.data)?res.data.length+' rows':(res.data?'1 row':'0 rows'),err:res.error?res.error.message:''}); return res; }catch(e){ const ms=Math.round(performance.now()-t0); bench.push({name,usedBy,ms,ok:false,detail:'0',err:e.message}); return {data:null,error:{message:e.message}}; } }
function renderBench(){ el('benchBody').innerHTML=bench.map(b=>`<tr><td><b>${b.name}</b></td><td>${b.usedBy}</td><td><b style="color:${b.ms<500?'#4ADE80':b.ms<1500?'#FACC15':'#F87171'}">${b.ms}ms</b></td><td><span class="pill ${b.ok?'ok':'no'}">${b.ok?'✅ OK':'❌ FAIL'}</span><br><small>${b.err||''}</small></td><td>${b.detail}</td></tr>`).join(''); }
async function loadAll(){
  el('supaShow').innerText=SUPA_URL; el('cfgSupaUrl').value=CFG.supaUrl||SUPA_URL; el('cfgSupaKey').value=CFG.supaKey||SUPA_KEY; el('cfgAiUrl').value=CFG.aiUrl||''; el('cfgAiKey').value=CFG.aiKey||'';
  try{
    const s=await sb.from('engine_settings').select('*').eq('id',1).single();
    if(s.data){ el('sRunning').value=String(s.data.engine_running); el('sInterval').value=s.data.scan_interval_seconds; el('sMinScore').value=s.data.min_score_to_queue; }
    el('conn').innerText='🟢 LIVE'; el('conn').className='badge on'; log('✅ Settings loaded');
  }catch(e){ el('conn').innerText='🔴 ERROR: '+e.message; log('❌ '+e.message+' — Run SQL above'); }
}
function saveCfg(){ const url=el('cfgSupaUrl').value.trim().replace(/\/rest\/v1\/?$/,'').replace(/\/$/,''); localStorage.setItem('cedars_api_cfg',JSON.stringify({supaUrl:url,supaKey:el('cfgSupaKey').value.trim(),aiUrl:el('cfgAiUrl').value.trim(),aiKey:el('cfgAiKey').value.trim()})); el('cfgRes').innerText='✅ Saved — Refresh all pages'; log('✅ Global config saved: '+url); }
async function saveEngine(){ const {error}=await sb.from('engine_settings').update({engine_running:el('sRunning').value==='true',scan_interval_seconds:Number(el('sInterval').value),min_score_to_queue:Number(el('sMinScore').value)}).eq('id',1); if(error) return el('engRes').innerText='❌ '+error.message; el('engRes').innerText='✅ Engine settings saved'; }
async function testAll(){
  bench=[]; log('🧪 Benchmarking ALL APIs...');
  await timed('Supabase: wallets','03,07,09,10',()=>sb.from('wallets').select('user_id').limit(1));
  await timed('Supabase: money_transactions','03,07,09',()=>sb.from('money_transactions').select('id').limit(1));
  await timed('Supabase: engine_opportunities','06,07,09',()=>sb.from('engine_opportunities').select('id').limit(1));
  await timed('Supabase: engine_sources','06,07',()=>sb.from('engine_sources').select('id').limit(1));
  await timed('Supabase: engine_settings','06,10',()=>sb.from('engine_settings').select('id').limit(1));
  await timed('Supabase: engine_logs','06,07,08,09',()=>sb.from('engine_logs').select('id').limit(1));
  await timed('Supabase: app_users','08,10',()=>sb.from('app_users').select('user_id').limit(1));
  // External jobs APIs used by 06
  for(const u of ['https://remoteok.com/api','https://hnrss.org/jobs']){
    const t0=performance.now();
    try{ const r=await fetch(u); const txt=await r.text(); const ms=Math.round(performance.now()-t0); bench.push({name:'External: '+u,usedBy:'06 Engine Source',ms,ok:r.ok&&txt.length>200,detail:txt.length+' chars',err:''}); }
    catch(e){ const ms=Math.round(performance.now()-t0); bench.push({name:'External: '+u,usedBy:'06 Engine Source',ms,ok:false,detail:'0',err:e.message}); }
  }
  renderBench(); log('✅ Benchmark done — Green = Good, Red = Run SQL / Check Network');
}
async function copySql(){ try{ await navigator.clipboard.writeText(el('sqlBox').innerText); el('copyRes').innerText='✅ SQL copied — Paste in Supabase SQL Editor'; }catch(e){ el('copyRes').innerText='❌ Copy failed — Select text manually'; } }
loadAll();
</script></body></html>
