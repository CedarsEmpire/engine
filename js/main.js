// main.js - config, state, feed, audit, init
// DO NOT PUT REAL KEYS HERE. Use placeholders.
const CONFIG = {
  SUPABASE_URL: " https://ipyvewpjtpgfuqfwizlr.supabase.co",
  SUPABASE_ANON_KEY: "sb_publishable_0rAiG41KwNmToFlG91RbyQ_K8bJSBdj",
  SUPABASE_SERVICE_ROLE_KEY: "",
  BRAVO_API_KEY: "",
  BRAVO_SECRET_KEY: "",
  BRAVO_MERCHANT_ID: "",
  BRAVO_ENV: "test",
  BRAVO_WEBHOOK_SECRET: "",
  BRAVO_API_URL: "https://api.bravo.com/v1",
};

let treasury = 590000000000;
let totals = {Trading:0,Tasks:0,Staking:0,Mining:0,ExchangeFee:0,WithdrawFee:0,Referral:0};
let automation = true;
let audit = [];
let feedItems = [];
let copyOn = true;
let currentPair = 'EUR/USD';
let currentTF = '15m';
let tpPrice = 1.1520, slPrice = 1.1420;

// <!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Cedars Empire — Admin Final</title>
<style>
*{box-sizing:border-box}body{margin:0;font-family:Inter,system-ui,sans-serif;background:#F6F7F9;color:#111827}
.top{display:flex;justify-content:space-between;align-items:center;background:#111827;color:#fff;padding:12px 20px;position:sticky;top:0;z-index:20}
.top b{color:#FACC15;font-size:18px}.top small{color:#9CA3AF;display:block;font-size:11px}
.ticker{background:#fff;border-bottom:1px solid #E5E7EB;padding:8px 20px;font-size:13px;white-space:nowrap;overflow:hidden}.ticker span{margin-right:22px}.up{color:#16A34A}.down{color:#DC2626}
.layout{display:flex}.side{width:250px;background:#fff;border-right:1px solid #E5E7EB;padding:16px;position:sticky;top:53px;height:fit-content;min-height:calc(100vh - 53px)}
.side h4{font-size:11px;color:#6B7280;text-transform:uppercase;letter-spacing:.07em;margin:16px 0 8px}
.side button{display:flex;gap:10px;width:100%;text-align:left;background:transparent;border:0;padding:10px 12px;border-radius:10px;cursor:pointer;font-size:13.5px}.side button.active{background:#111827;color:#fff}.side button:hover{background:#F3F4F6}
.main{flex:1;padding:20px;max-width:1200px}
.cards{display:grid;grid-template-columns:repeat(4,1fr);gap:12px}.card{background:#fff;border:1px solid #E5E7EB;border-radius:14px;padding:16px}.card small{color:#6B7280}.card b{font-size:19px;display:block;margin:4px 0}.card.dark{background:#111827;color:#fff}.card.dark small{color:#9CA3AF}.card.dark b{color:#FACC15}
.icons{display:grid;grid-template-columns:repeat(6,1fr);gap:10px;margin-top:14px}.icon{background:#fff;border:1px solid #E5E7EB;border-radius:14px;padding:13px 6px;text-align:center;cursor:pointer}.icon:hover{border-color:#111827;transform:translateY(-2px)}.icon div{font-size:24px}.icon b{font-size:12px;display:block;margin-top:5px}.icon small{font-size:11px;color:#6B7280}
.panel{background:#fff;border:1px solid #E5E7EB;border-radius:14px;padding:16px;margin-top:14px}.panel h3{margin:0 0 12px;font-size:16px}.grid2{display:grid;grid-template-columns:1fr 1fr;gap:14px}.grid3{display:grid;grid-template-columns:1fr 1fr 1fr;gap:14px}
table{width:100%;border-collapse:collapse;font-size:13px}th{background:#F9FAFB;text-align:left;padding:10px;color:#6B7280;border-bottom:1px solid #E5E7EB}td{padding:10px;border-bottom:1px solid #F3F4F6;vertical-align:top}
input,select,textarea{width:100%;padding:10px;border:1px solid #D1D5DB;border-radius:10px;margin:5px 0;font-size:13px}label{font-size:12px;font-weight:600;color:#6B7280}
.btn{background:#111827;color:#fff;border:0;padding:8px 13px;border-radius:10px;cursor:pointer;font-weight:600;font-size:13px}.btn.y{background:#FACC15;color:#000}.btn.g{background:#16A34A}.btn.r{background:#DC2626}.btn.b{background:#2563EB}.btn.grey{background:#E5E7EB;color:#111827}
.badge{padding:4px 8px;border-radius:20px;font-size:11px;font-weight:700}.ok{background:#DCFCE7;color:#166534}.warn{background:#FEF9C3;color:#854D0E}.bad{background:#FEE2E2;color:#991B1B}.info{background:#DBEAFE;color:#1E40AF}.purple{background:#EDE9FE;color:#5B21B6}
.switch{width:44px;height:24px;background:#16A34A;border-radius:20px;display:inline-block;position:relative;cursor:pointer;vertical-align:middle}.switch:after{content:'';width:20px;height:20px;background:#fff;border-radius:50%;position:absolute;top:2px;left:22px}.switch.off{background:#D1D5DB}.switch.off:after{left:2px}
.modal{position:fixed;inset:0;background:rgba(0,0,0,.5);display:none;align-items:center;justify-content:center;z-index:99}.modal>div{background:#fff;border-radius:16px;padding:20px;width:92%;max-width:560px;max-height:90vh;overflow:auto}
.kpi{font-size:12px;color:#6B7280}.kpi b{font-size:18px;color:#111827;display:block}
.feed-table{width:100%;border-collapse:separate;border-spacing:0 10px}.feed-table td{background:#fff;border:1px solid #E5E7EB;padding:14px 12px;vertical-align:middle}.feed-table td:first-child{border-radius:14px 0 0 14px;border-right:0;width:110px}.feed-table td:last-child{border-radius:0 14px 14px 0;border-left:0;text-align:right}
.dot{width:14px;height:14px;border-radius:50%;display:inline-block;animation:pulse 1.5s infinite}.dot.green{background:#16A34A}.dot.blue{background:#2563EB}.dot.purple{background:#9333EA}.dot.orange{background:#F97316}.dot.gold{background:#EAB308}.dot.red{background:#DC2626}.dot.teal{background:#0D9488}
@keyframes pulse{0%{box-shadow:0 0 0 0 rgba(22,163,74,.35)}100%{box-shadow:0 0 0 8px rgba(22,163,74,0)}}
.feed-amt{font-size:18px;font-weight:800;color:#16A34A}.feed-bal{font-size:12px;color:#6B7280}.feed-src{font-size:12px;font-weight:700}.feed-time{font-size:13px;font-weight:700}.feed-time small{display:block;font-size:11px;color:#6B7280;font-weight:400}
canvas{width:100%;height:300px;background:#0F172A;border-radius:12px}
.ind-box{display:grid;grid-template-columns:repeat(4,1fr);gap:10px;margin-top:10px}.ind{background:#F9FAFB;border:1px solid #E5E7EB;border-radius:12px;padding:12px;text-align:center}.ind small{color:#6B7280;display:block}.ind b{font-size:18px}
.tf.active{background:#111827!important;color:#fff!important}
/* === NEW: AR AI COUNCIL TABULATED === */
.ai-head{background:#111827;color:#fff;border-radius:12px;padding:14px;margin-bottom:10px}.ai-head b{color:#FACC15;font-size:16px}.ai-head small{color:#9CA3AF;display:block;margin-top:4px}
.ai-table{width:100%;border-collapse:separate;border-spacing:0 8px}.ai-table td{background:#F9FAFB;border:1px solid #E5E7EB;padding:11px 10px;vertical-align:middle}.ai-table td:first-child{border-radius:12px 0 0 12px;border-right:0;width:38px}.ai-table td:last-child{border-radius:0 12px 12px 0;border-left:0;text-align:right}
.ai-dot{width:14px;height:14px;border-radius:50%;display:inline-block;animation:blink 1s infinite}.ai-dot.yes{background:#16A34A;box-shadow:0 0 0 4px #DCFCE7}.ai-dot.no{background:#DC2626;box-shadow:0 0 0 4px #FEE2E2}
@keyframes blink{0%,100%{opacity:1;transform:scale(1)}50%{opacity:.45;transform:scale(.82)}}
.ai-bar{height:8px;background:#E5E7EB;border-radius:20px;overflow:hidden;width:110px}.ai-bar div{height:100%;border-radius:20px}
.ai-verdict{border-radius:12px;padding:12px;text-align:center;font-weight:800;margin-top:10px}.ai-verdict.approved{background:#DCFCE7;color:#166534;border:1px solid #86EFAC}.ai-verdict.rejected{background:#FEE2E2;color:#991B1B;border:1px solid #FCA5A5}
.ai-vote-count{display:flex;gap:8px;margin-top:10px}.ai-vote-count div{flex:1;text-align:center;padding:8px;border-radius:10px;font-weight:700;font-size:13px}
@media(max-width:900px){.side{display:none}.cards{grid-template-columns:1fr 1fr}.icons{grid-template-columns:repeat(3,1fr)}.grid2,.grid3,.ind-box{grid-template-columns:1fr 1fr}}
</style>
</head>
<body>
<div class="top"><div><b>🌲 CEDARS EMPIRE</b><small>Admin Final • Real Forex • £ Earnings • 2% Exchange • 20% Withdraw • Referral 15%</small></div><div style="display:flex;gap:10px;align-items:center"><span id="connBadge" style="font-size:12px">🟡 Demo Mode</span><span style="font-size:12px">👤 Super Admin</span><span style="color:#4ADE80;font-size:12px">● LIVE</span><button class="btn y" onclick="refreshAll()">Refresh</button></div></div>
<div class="ticker" id="ticker">Loading...</div>
<div class="layout">
<div class="side">
<h4>Main</h4>
<button class="active" id="m-overview" onclick="show('overview')">📊 Overview</button>
<button id="m-users" onclick="show('users')">👥 Users</button>
<button id="m-money" onclick="show('money')">💰 Money</button>
<button id="m-trading" onclick="show('trading')">📈 Trading & AI</button>
<button id="m-tasks" onclick="show('tasks')">🌍 Tasks & Grids</button>
<button id="m-earn" onclick="show('earn')">💎 Earn</button>
<button id="m-support" onclick="show('support')">🎫 Support <span class="badge warn" id="ticketCount">14</span></button>
<h4>Manage</h4>
<button id="m-settings" onclick="show('settings')">🎛️ Settings</button>
<button id="m-roles" onclick="show('roles')">🛡️ Roles & Staff</button>
<button id="m-reports" onclick="show('reports')">📊 Reports</button>
<button id="m-audit" onclick="show('audit')">🧾 Audit Log</button>
<button id="m-security" onclick="show('security')">🔐 Security</button>
<button id="m-rates" onclick="show('rates')">💱 Exchange Rates</button>
<button id="m-integrations" onclick="show('integrations')">🔌 Integrations</button>
<h4>Automation</h4><span class="switch" id="autoSwitch" onclick="toggleAuto()"></span> <span style="font-size:13px" id="autoState">ON</span>
<h4>System</h4><div style="font-size:12px;line-height:1.8">🟢 API: Online<br>🟢 AI Council: Online<br>🟢 Copy Engine: Online<br><span id="sysSupabase">🟡 Supabase: Not Connected</span><br><span id="sysBravo">🟡 Bravo: Not Connected</span><br><button class="btn grey" onclick="doBackup()" style="margin-top:8px">🗄️ Backup Now</button></div>
</div>
<div class="main">

<!-- OVERVIEW -->
<div id="view-overview">
<div class="cards">
<div class="card"><small>Total Users</small><b>1,284</b><span style="font-size:12px;color:#16A34A">+12 today • 38 online</span></div>
<div class="card"><small>Open Trades</small><b>47</b><span style="font-size:12px;color:#16A34A">AI managing • 1% risk</span></div>
<div class="card"><small>Pending Withdrawals</small><b>6</b><span style="font-size:12px;color:#B45309">20% fee kept</span></div>
<div class="card dark"><small>Treasury — Live Accumulating</small><b id="cTreasury">£590,000,000,000.00</b><span style="font-size:12px;color:#4ADE80" id="lastEarn">+£0.00 in last 3s • Every 3s</span></div>
</div>
<div class="icons">
<div class="icon" onclick="show('users')">👥<b>Users</b><small>KYC • 360°</small></div>
<div class="icon" onclick="show('money')">💰<b>Money</b><small>Deposit • Withdraw</small></div>
<div class="icon" onclick="show('trading')">📈<b>Trading</b><small>AI • Forex • Copy</small></div>
<div class="icon" onclick="show('tasks')">🌍<b>Tasks</b><small>4 Grids</small></div>
<div class="icon" onclick="show('earn')">💎<b>Earn</b><small>Stake • Mine</small></div>
<div class="icon" onclick="show('support')">🎫<b>Support</b><small>14 Tickets</small></div>
<div class="icon" onclick="show('settings')">🎛️<b>Settings</b><small>Fees • App</small></div>
<div class="icon" onclick="show('roles')">🛡️<b>Roles</b><small>Staff</small></div>
<div class="icon" onclick="show('reports')">📊<b>Reports</b><small>Export</small></div>
<div class="icon" onclick="show('audit')">🧾<b>Audit</b><small>Logs</small></div>
<div class="icon" onclick="show('security')">🔐<b>Security</b><small>Block • 2FA</small></div>
<div class="icon" onclick="show('integrations')">🔌<b>Integrations</b><small>Supabase • Bravo</small></div>
</div>
<div class="panel"><h3>💰 How Balance Grows — Every 3 Seconds</h3><table><tr><th>Source</th><th>Last Credit £</th><th>Total Today £</th></tr><tbody id="earnBreak"></tbody></table></div>
<div class="grid2">
<!-- NEW TABULATED AI COUNCIL -->
<div class="panel"><h3>🧠 AR AI Council — Live <span class="badge ok" id="aiLiveBadge">● LIVE</span></h3><div id="aiBox"></div><button class="btn" onclick="forceAI()" style="margin-top:10px;width:100%">↻ Run New AI Vote</button><p style="font-size:11px;color:#6B7280;margin:8px 0 0">Rule: Need 4/5 YES to approve. Max risk 1% per trade. Capital protected if rejected.</p></div>
<div class="panel"><h3>📣 Announcement</h3><label>Title</label><input id="annTitle" placeholder="Title"><label>Message</label><input id="annMsg" placeholder="Message"><button class="btn y" onclick="sendAnn()">Send to All Users</button><p id="annRes" style="font-size:13px;color:#16A34A"></p></div>
</div>
<div class="panel"><h3>⚡ Live Activity Feed — Latest 5 Only</h3><div style="display:flex;gap:8px;flex-wrap:wrap;margin-bottom:10px"><span class="badge ok">🟢 Trading</span><span class="badge info">🔵 Tasks</span><span class="badge purple">🟣 Staking</span><span class="badge warn">🟠 Mining</span><span class="badge" style="background:#FEF3C7;color:#92400E">🟡 Fees</span><span class="badge" style="background:#CCFBF1;color:#0F766E">🩵 Referral</span><span class="badge bad">🔴 System</span></div><table class="feed-table"><tbody id="feed"></tbody></table><p style="font-size:12px;color:#6B7280;margin:0">Showing latest 5. Full history in <b>Audit Log</b>.</p></div>
</div>

<!-- USERS -->
<div id="view-users" style="display:none">
<div class="panel"><h3>👥 Users</h3><input id="userSearch" placeholder="Search by name or email..." oninput="renderUsers()"><table><tr><th>User</th><th>KYC</th><th>Status</th><th>Balance £</th><th>Actions</th></tr><tbody id="usersBody"></tbody></table></div>
<div class="panel"><h3>👤 User 360° View</h3><label>User ID</label><input id="viewUserId" placeholder="e.g. u1"><button class="btn" onclick="view360()">View 360°</button><div id="user360" style="margin-top:12px;font-size:13px"></div></div>
<div class="panel"><h3>🪪 KYC Queue</h3><table><tr><th>User</th><th>Document</th><th>Submitted</th><th>Action</th></tr><tbody id="kycBody"></tbody></table></div>
</div>

<!-- MONEY -->
<div id="view-money" style="display:none">
<div class="panel"><h3>💰 Deposits & Withdrawals</h3><table><tr><th>Type</th><th>User</th><th>Amount £</th><th>Fee £</th><th>Receive £</th><th>Status</th><th>Action</th></tr><tbody id="moneyBody"></tbody></table></div>
<div class="panel"><h3>⚖️ Manual Wallet Adjust</h3><div class="grid2"><div><label>User ID</label><input id="adjUser" placeholder="User ID"><label>Amount £</label><input id="adjAmt" type="number" placeholder="100"></div><div><label>Type</label><select id="adjType"><option>Credit (+)</option><option>Debit (-)</option></select><label>Reason</label><input id="adjReason" placeholder="Reason"></div></div><button class="btn" onclick="adjustWallet()">Apply Adjustment</button><p id="adjRes" style="font-size:13px;color:#16A34A"></p></div>
<div class="panel"><h3>🔒 Wallet Lock</h3><label>User ID</label><input id="lockUser" placeholder="User ID"><button class="btn r" onclick="lockWallet(true)">Lock</button> <button class="btn g" onclick="lockWallet(false)">Unlock</button><p id="lockRes" style="font-size:13px"></p></div>
<div class="panel"><h3>📋 Money Rules</h3><table><tr><th>Rule</th><th>Value</th><th>Example</th></tr><tr><td>Earning</td><td><b>£ GBP</b></td><td>All earnings in £</td></tr><tr><td>Exchange</td><td><b id="ruleEx">2%</b></td><td>£100 → Fee £2 → £98</td></tr><tr><td>Withdraw</td><td><b id="ruleWd">20%</b></td><td>£100 → Fee £20 → £80</td></tr><tr><td>Referral</td><td><b>15%</b></td><td>7% + 5% + 3%</td></tr></table></div>
</div>

<!-- TRADING -->
<div id="view-trading" style="display:none">
<div class="panel"><h3>📊 Real Forex Market — Live Table</h3><p style="font-size:12px;color:#6B7280;margin-top:-6px">Live prices • OHLC • Change • Spread • Click a pair to load its chart</p><table><tr><th>Pair</th><th>Live Price £</th><th>Open</th><th>High</th><th>Low</th><th>Change %</th><th>Spread</th><th>Signal</th><th>Chart</th></tr><tbody id="forexBody"></tbody></table></div>
<div class="panel"><h3>🕯️ <span id="chartTitle">EUR/USD</span> — Candlestick + TP / SL Lines</h3>
<div style="display:flex;gap:8px;flex-wrap:wrap;margin-bottom:10px"><button class="btn grey" onclick="setPair('EUR/USD')">EUR/USD</button><button class="btn grey" onclick="setPair('GBP/USD')">GBP/USD</button><button class="btn grey" onclick="setPair('USD/JPY')">USD/JPY</button><button class="btn grey" onclick="setPair('BTC/USDT')">BTC/USDT</button><button class="btn grey" onclick="setPair('ETH/USDT')">ETH/USDT</button><button class="btn grey" onclick="setPair('XAU/USD')">XAU/USD</button><span class="badge ok" id="chartSignal">Signal: BUY</span></div>
<div style="display:flex;gap:8px;flex-wrap:wrap;margin-bottom:10px"><span style="font-size:12px;font-weight:700">Timeframe:</span><button class="btn grey tf" data-tf="1m" onclick="setTF('1m')">1m</button><button class="btn grey tf" data-tf="5m" onclick="setTF('5m')">5m</button><button class="btn grey tf active" data-tf="15m" onclick="setTF('15m')">15m</button><button class="btn grey tf" data-tf="1H" onclick="setTF('1H')">1H</button><button class="btn grey tf" data-tf="1D" onclick="setTF('1D')">1D</button><span style="font-size:12px;color:#6B7280">• Green dashed = TP • Red dashed = SL • Yellow = MA20</span></div>
<canvas id="candleChart" width="1000" height="300"></canvas>
<div class="ind-box"><div class="ind"><small>RSI (14)</small><b id="indRSI">54.2</b><span id="indRSILabel" style="font-size:11px;color:#16A34A">Neutral</span></div><div class="ind"><small>MACD</small><b id="indMACD">+0.0012</b><span style="font-size:11px">Bullish</span></div><div class="ind"><small>MA 20 / MA 50</small><b id="indMA">1.1442 / 1.1420</b><span style="font-size:11px">Price above MA</span></div><div class="ind"><small>Bollinger</small><b id="indBB">1.1380 — 1.1520</b><span style="font-size:11px">Inside Bands</span></div></div>
<div class="grid2" style="margin-top:12px"><div><label>Take Profit (TP)</label><input id="tpInput" type="number" step="0.0001" value="1.1520" oninput="updateTPSL()"></div><div><label>Stop Loss (SL)</label><input id="slInput" type="number" step="0.0001" value="1.1420" oninput="updateTPSL()"></div></div>
<div class="grid2"><div><label>Trade Amount £</label><input id="tradeAmt" type="number" value="100"></div><div><label>Lot / Leverage</label><select id="tradeLot"><option>0.01 Lot — 1:100</option><option>0.05 Lot — 1:100</option><option>0.10 Lot — 1:100</option><option>1.00 Lot — 1:100</option></select></div></div>
<div style="display:flex;gap:10px;margin-top:10px;flex-wrap:wrap"><button class="btn g" onclick="placeTrade('BUY')">▲ BUY <span id="buyPrice">1.1450</span></button><button class="btn r" onclick="placeTrade('SELL')">▼ SELL <span id="sellPrice">1.1448</span></button><button class="btn y" onclick="executeTrade()">+ Execute AI Trade</button><button class="btn r" onclick="closeAllTrades()">Close All Trades</button></div>
<p style="font-size:12px;color:#6B7280">Risk: AI uses 1% risk only. TP/SL auto from chart.</p></div>
<div class="panel"><h3>📈 Live Trading — Forex & Crypto</h3><table><tr><th>Pair</th><th>Side</th><th>User</th><th>Entry</th><th>Live P/L £</th><th>AI Status</th><th>Action</th></tr><tbody id="tradesBody"></tbody></table></div>
<div class="panel"><h3>📡 Live Signals</h3><div id="signalsBox" style="font-size:13px;line-height:1.7"></div></div>
<div class="panel"><h3>👥 Copy Trade Engine</h3><div style="display:flex;gap:10px;flex-wrap:wrap;margin-bottom:12px"><label style="display:flex;gap:8px;align-items:center">Copy Engine <span class="switch" id="copySwitch" onclick="toggleCopy()"></span> <span id="copyState">ON</span></label><label>Default Copy Lot</label><select id="copyLot" style="width:160px"><option>0.01 Lot</option><option>0.05 Lot</option><option>0.10 Lot</option></select><label>Max Copy £ / Trade</label><input id="copyMax" type="number" value="500" style="width:140px"></div><table><tr><th>Master Trader</th><th>Win Rate</th><th>Profit £ (30d)</th><th>Followers</th><th>Copy Lot</th><th>Status</th><th>Action</th></tr><tbody id="copyBody"></tbody></table><div style="margin-top:12px"><h4 style="margin:0 0 8px">📋 Copy History</h4><table><tr><th>Time</th><th>Master</th><th>Pair / Side</th><th>Follower</th><th>Copy P/L £</th></tr><tbody id="copyHist"></tbody></table></div></div>
<div class="panel"><h3>🏆 Leaderboard</h3><table><tr><th>Rank</th><th>User</th><th>Profit £</th></tr><tr><td>1</td><td>John Kamau</td><td>£1,240.00</td></tr><tr><td>2</td><td>Amina Ali</td><td>£980.00</td></tr><tr><td>3</td><td>David Osei</td><td>£720.00</td></tr></table></div>
</div>

<!-- TASKS -->
<div id="view-tasks" style="display:none">
<div class="panel"><h3>🌍 Live Task Sourcing — 4 Grids</h3><button class="btn g" onclick="sourceTask()">+ Source New Task</button> <button class="btn" onclick="verifyAll()">✅ Verify All Pending</button><table style="margin-top:12px"><tr><th>Task</th><th>Grid</th><th>Reward £</th><th>Status</th><th>Action</th></tr><tbody id="tasksBody"></tbody></table></div>
<div class="panel"><h3>✅ Verification Queue</h3><table><tr><th>Task ID</th><th>Checks</th><th>Result</th></tr><tbody id="verifyBody"></tbody></table></div>
</div>

<!-- EARN -->
<div id="view-earn" style="display:none">
<div class="grid2"><div class="panel"><h3>🥩 Staking</h3><table><tr><th>Plan</th><th>APY</th><th>Duration</th></tr><tr><td>Basic</td><td>8%</td><td>30 days</td></tr><tr><td>Standard</td><td>12%</td><td>90 days</td></tr><tr><td>Premium</td><td>18%</td><td>180 days</td></tr><tr><td>Whale</td><td>25%</td><td>365 days</td></tr></table></div><div class="panel"><h3>⛏️ Mining</h3><table><tr><th>Plan</th><th>Price £</th><th>Hashrate</th></tr><tr><td>Basic</td><td>£100</td><td>10 TH/s</td></tr><tr><td>Pro</td><td>£500</td><td>60 TH/s</td></tr><tr><td>Whale</td><td>£2,000</td><td>300 TH/s</td></tr></table></div></div>
<div class="panel"><h3>🔗 Referral — 3 Generations, 15%</h3><label>User ID</label><input id="refUser" placeholder="User ID"><button class="btn" onclick="loadReferral()">Check Earnings</button><div id="refList" style="margin-top:10px;font-size:13px"></div><table style="margin-top:12px"><tr><th>Gen</th><th>Rate</th><th>On £100</th></tr><tr><td>Gen 1 Direct</td><td>7%</td><td>£7.00</td></tr><tr><td>Gen 2</td><td>5%</td><td>£5.00</td></tr><tr><td>Gen 3</td><td>3%</td><td>£3.00</td></tr></table></div>
</div>

<!-- SUPPORT -->
<div id="view-support" style="display:none">
<div class="panel"><h3>🎫 Support Tickets</h3><div style="display:flex;gap:8px;flex-wrap:wrap"><button class="btn grey" onclick="filterTickets('All')">All (14)</button><button class="btn grey" onclick="filterTickets('Wallet')">💼 Wallet</button><button class="btn grey" onclick="filterTickets('Account')">🔐 Account</button><button class="btn grey" onclick="filterTickets('KYC')">🪪 KYC</button><button class="btn grey" onclick="filterTickets('Money')">💰 Money</button><button class="btn grey" onclick="filterTickets('Open')">Open Only</button></div><table style="margin-top:12px"><tr><th>Ticket</th><th>User</th><th>Category</th><th>Priority</th><th>Status</th><th>Action</th></tr><tbody id="ticketBody"></tbody></table></div>
<div class="panel"><h3>🔔 Send Notification</h3><label>User ID</label><input id="nUser" placeholder="User ID"><label>Title</label><input id="nTitle" placeholder="Title"><label>Message</label><input id="nMsg" placeholder="Message"><button class="btn y" onclick="sendNotif()">Send Notification</button><p id="nRes" style="font-size:13px;color:#16A34A"></p></div>
</div>

<!-- SETTINGS -->
<div id="view-settings" style="display:none">
<div class="panel"><h3>🎛️ Platform Settings</h3><div class="grid2"><div><label>Platform Name</label><input id="setName" value="Cedars Empire"><label>Exchange Fee %</label><input id="setEx" type="number" value="2"><label>Withdraw Fee %</label><input id="setWd" type="number" value="20"></div><div><label>Min Withdraw £</label><input id="setMinWd" type="number" value="10"><label>Referral Gen1 %</label><input id="setG1" type="number" value="7"><label>Referral Gen2 / Gen3 %</label><input id="setG23" value="5 / 3"></div></div><label>Maintenance Mode</label><select id="setMaint"><option>OFF — Platform Live</option><option>ON — Maintenance</option></select><button class="btn y" onclick="saveSettings()">Save Settings</button><p id="setRes" style="font-size:13px;color:#16A34A"></p></div>
<div class="panel"><h3>⚙️ Fee Control — Live</h3><table><tr><th>Fee</th><th>Current</th><th>New %</th><th>Action</th></tr><tr><td>Exchange Fee</td><td id="feeExCur">2%</td><td><input id="feeExNew" type="number" value="2"></td><td><button class="btn" onclick="updateFee('ex')">Update</button></td></tr><tr><td>Withdraw Fee</td><td id="feeWdCur">20%</td><td><input id="feeWdNew" type="number" value="20"></td><td><button class="btn" onclick="updateFee('wd')">Update</button></td></tr></table></div>
</div>

<!-- ROLES -->
<div id="view-roles" style="display:none">
<div class="panel"><h3>🛡️ Roles & Staff</h3><table><tr><th>Staff</th><th>Role</th><th>Permissions</th><th>Status</th><th>Action</th></tr><tbody id="rolesBody"></tbody></table></div>
<div class="panel"><h3>➕ Add Staff</h3><div class="grid2"><div><label>Name</label><input id="staffName" placeholder="Full name"><label>Email</label><input id="staffEmail" placeholder="Email"></div><div><label>Role</label><select id="staffRole"><option>Support</option><option>Finance</option><option>Admin</option><option>Super Admin</option></select><label>Temp Password</label><input id="staffPass" placeholder="Temp password"></div></div><button class="btn" onclick="addStaff()">Add Staff Member</button><p id="staffRes" style="font-size:13px;color:#16A34A"></p></div>
</div>

<!-- REPORTS -->
<div id="view-reports" style="display:none">
<div class="grid3"><div class="panel"><p class="kpi">Today Earnings<b id="repEarn">£0.00</b></p></div><div class="panel"><p class="kpi">Fees Collected Today<b id="repFees">£0.00</b></p></div><div class="panel"><p class="kpi">Active Users<b>1,284</b></p></div></div>
<div class="panel"><h3>📊 Reports — Export</h3><table><tr><th>Report</th><th>Period</th><th>Action</th></tr><tr><td>Earnings Report</td><td>Today</td><td><button class="btn" onclick="exportCSV('Earnings')">⬇️ Export CSV</button></td></tr><tr><td>Withdrawals Report</td><td>This Week</td><td><button class="btn" onclick="exportCSV('Withdrawals')">⬇️ Export CSV</button></td></tr><tr><td>Users Report</td><td>All Time</td><td><button class="btn" onclick="exportCSV('Users')">⬇️ Export CSV</button></td></tr><tr><td>Tickets Report</td><td>This Month</td><td><button class="btn" onclick="exportCSV('Tickets')">⬇️ Export CSV</button></td></tr></table><p id="exportRes" style="font-size:13px;color:#16A34A"></p></div>
</div>

<!-- AUDIT -->
<div id="view-audit" style="display:none">
<div class="panel"><h3>🧾 Audit Log — Full History</h3><button class="btn grey" onclick="clearAudit()">Clear Log</button><table style="margin-top:12px"><tr><th>Time</th><th>Admin</th><th>Action</th></tr><tbody id="auditBody"></tbody></table></div>
</div>

<!-- SECURITY -->
<div id="view-security" style="display:none">
<div class="panel"><h3>🔐 Security Centre</h3><div class="grid2"><div><label>Block IP Address</label><input id="blockIp" placeholder="e.g. 192.168.1.10"><button class="btn r" onclick="blockIP()">Block IP</button></div><div><label>Force Logout User</label><input id="forceUser" placeholder="User ID"><button class="btn r" onclick="forceLogout()">Force Logout</button></div></div><p id="secRes" style="font-size:13px;color:#16A34A"></p><table><tr><th>Check</th><th>Status</th></tr><tr><td>Admin 2FA</td><td><span class="badge ok">Enabled</span></td></tr><tr><td>Login Alerts</td><td><span class="badge ok">Enabled</span></td></tr><tr><td>Withdraw Approval</td><td><span class="badge ok">Manual + Auto</span></td></tr></table></div>
</div>

<!-- RATES -->
<div id="view-rates" style="display:none">
<div class="panel"><h3>💱 Exchange Rates — Edit Live</h3><table><tr><th>Pair</th><th>Live Rate</th><th>New Rate</th><th>Action</th></tr><tbody id="ratesBody"></tbody></table></div>
</div>

<!-- INTEGRATIONS -->
<div id="view-integrations" style="display:none">
<div class="panel"><h3>🔌 Integrations — Supabase + Bravo</h3><p style="font-size:13px;color:#6B7280">Paste keys here OR in CONFIG at top of file. Saved in this browser only (localStorage).</p>
<div class="grid2">
<div><h4>🟢 Supabase</h4><label>Supabase Project URL</label><input id="intSupaUrl" placeholder="https://xyzcompany.supabase.co"><label>Supabase Anon / Public Key</label><input id="intSupaAnon" placeholder="eyJhbGciOi..."><label>Supabase Service Role Key (Admin only)</label><input id="intSupaService" type="password" placeholder="eyJhbGciOi... service_role"><button class="btn" onclick="saveSupabase()">Save Supabase Keys</button><p id="supaRes" style="font-size:13px;color:#16A34A"></p><button class="btn grey" onclick="testSupabase()">Test Supabase Connection</button><p id="supaTest" style="font-size:13px"></p></div>
<div><h4>💳 Bravo (Payments)</h4><label>Bravo API Key / Public Key</label><input id="intBravoKey" placeholder="bravo_pk_..."><label>Bravo Secret Key</label><input id="intBravoSecret" type="password" placeholder="bravo_sk_..."><label>Bravo Merchant ID</label><input id="intBravoMerchant" placeholder="merchant_..."><label>Bravo Environment</label><select id="intBravoEnv"><option value="test">Test / Sandbox</option><option value="live">Live</option></select><label>Bravo Webhook Secret (optional)</label><input id="intBravoWebhook" placeholder="whsec_..."><button class="btn y" onclick="saveBravo()">Save Bravo Keys</button><p id="bravoRes" style="font-size:13px;color:#16A34A"></p><button class="btn grey" onclick="testBravo()">Test Bravo Connection</button><p id="bravoTest" style="font-size:13px"></p></div>
</div></div>
<div class="panel"><h3>💰 Bravo — Test Deposit / Withdraw</h3><div class="grid2"><div><label>Test Deposit Amount £</label><input id="bravoDepAmt" type="number" value="100"><button class="btn g" onclick="bravoDeposit()">Simulate Bravo Deposit</button></div><div><label>Test Withdraw Amount £</label><input id="bravoWdAmt" type="number" value="100"><button class="btn r" onclick="bravoWithdraw()">Simulate Bravo Withdraw (20% fee)</button></div></div><p id="bravoActionRes" style="font-size:13px;color:#16A34A"></p></div>
</div>

</div></div>

<div class="modal" id="ticketModal"><div><h3 id="tmTitle">Ticket</h3><div id="tmBody" style="font-size:13px;line-height:1.7"></div><label>Admin Reply</label><textarea id="tmReply" rows="3" placeholder="Type reply..."></textarea><div style="display:flex;gap:8px;margin-top:10px;flex-wrap:wrap"><button class="btn b" onclick="sendTicketReply()">Send Reply</button><button class="btn g" onclick="resolveCurrent()">✅ Resolve</button><button class="btn r" onclick="escalateCurrent()">⬆️ Escalate</button><button class="btn grey" onclick="closeModal()">Close</button></div></div></div>

<script>
// ===== PASTE YOUR KEYS HERE =====
const CONFIG = {
  // Safe - anon only, no secrets in frontend
const supabaseClient = window.supabase.createClient(CONFIG. https://ipyvewpjtpgfuqfwizlr.supabase.co, CONFIG.sb_publishable_0rAiG41KwNmToFlG91RbyQ_K8bJSBdj
);

function isSupabaseConfigured(){
  return !!CONFIG.SUPABASE_URL && !!CONFIG.SUPABASE_ANON_KEY;
}
function isBravoConfigured(){ return false; } // Bravo is backend-only now

async function supabaseInsert(table, data){
  if(!isSupabaseConfigured()) return;
  const { error } = await supabaseClient.from(table).insert(data);
  if(error) console.log('Supabase:', error.message);
}
  BREVO_API JEY: "7863d35af4a332eb505242e76ed79f2dad1d580ab4401068f5f576dd6dde7a71-fnb1z0UbJQVeZIhh",
};
(function(){try{const s=JSON.parse(localStorage.getItem('cedars_integrations')||'{}');for(let k in s){if(s[k])CONFIG[k]=s[k];}}catch(e){}})();
function isSupabaseConfigured(){return CONFIG.SUPABASE_URL && CONFIG.SUPABASE_URL.startsWith('http') && CONFIG.SUPABASE_ANON_KEY && CONFIG.SUPABASE_ANON_KEY.length>20;}
function isBravoConfigured(){return CONFIG.BRAVO_API_KEY && CONFIG.BRAVO_API_KEY.length>5;}
function updateConnUI(){const supa=isSupabaseConfigured(), bravo=isBravoConfigured();document.getElementById('connBadge').innerText=(supa&&bravo)?'🟢 Live — Supabase + Bravo':(supa||bravo)?'🟡 Partial — One Connected':'🟡 Demo Mode';document.getElementById('sysSupabase').innerText=supa?'🟢 Supabase: Connected':'🟡 Supabase: Not Connected';document.getElementById('sysBravo').innerText=bravo?'🟢 Bravo: Connected ('+CONFIG.BRAVO_ENV+')':'🟡 Bravo: Not Connected';const m=(id,v)=>{const el=document.getElementById(id);if(el&&!el.value)el.value=v||'';};m('intSupaUrl',CONFIG.SUPABASE_URL);m('intSupaAnon',CONFIG.SUPABASE_ANON_KEY);m('intSupaService',CONFIG.SUPABASE_SERVICE_ROLE_KEY);m('intBravoKey',CONFIG.BRAVO_API_KEY);m('intBravoSecret',CONFIG.BRAVO_SECRET_KEY);m('intBravoMerchant',CONFIG.BRAVO_MERCHANT_ID);m('intBravoWebhook',CONFIG.BRAVO_WEBHOOK_SECRET);const env=document.getElementById('intBravoEnv');if(env)env.value=CONFIG.BRAVO_ENV;}
function saveSupabase(){CONFIG.SUPABASE_URL=document.getElementById('intSupaUrl').value.trim();CONFIG.SUPABASE_ANON_KEY=document.getElementById('intSupaAnon').value.trim();CONFIG.SUPABASE_SERVICE_ROLE_KEY=document.getElementById('intSupaService').value.trim();persistIntegrations();updateConnUI();document.getElementById('supaRes').innerText='Supabase keys saved ✅';logFeed('Supabase keys saved','teal','SYSTEM');addAudit('Saved Supabase keys');}
function saveBravo(){CONFIG.BRAVO_API_KEY=document.getElementById('intBravoKey').value.trim();CONFIG.BRAVO_SECRET_KEY=document.getElementById('intBravoSecret').value.trim();CONFIG.BRAVO_MERCHANT_ID=document.getElementById('intBravoMerchant').value.trim();CONFIG.BRAVO_ENV=document.getElementById('intBravoEnv').value;CONFIG.BRAVO_WEBHOOK_SECRET=document.getElementById('intBravoWebhook').value.trim();persistIntegrations();updateConnUI();document.getElementById('bravoRes').innerText='Bravo keys saved ✅ — Env: '+CONFIG.BRAVO_ENV;logFeed('Bravo keys saved — '+CONFIG.BRAVO_ENV,'gold','FEES');addAudit('Saved Bravo keys '+CONFIG.BRAVO_ENV);}
function persistIntegrations(){localStorage.setItem('cedars_integrations',JSON.stringify(CONFIG));}
async function testSupabase(){const el=document.getElementById('supaTest');if(!isSupabaseConfigured()){el.innerText='⚠️ Paste Supabase URL + Anon Key first.';el.style.color='#DC2626';return;}el.innerText='Testing...';try{const r=await fetch(CONFIG.SUPABASE_URL+'/rest/v1/',{headers:{apikey:CONFIG.SUPABASE_ANON_KEY,Authorization:'Bearer '+CONFIG.SUPABASE_ANON_KEY}});el.innerText='✅ Supabase reachable (status '+r.status+')';el.style.color='#16A34A';}catch(e){el.innerText='❌ Cannot reach: '+e.message;el.style.color='#DC2626';}}
async function testBravo(){const el=document.getElementById('bravoTest');if(!isBravoConfigured()){el.innerText='⚠️ Paste Bravo API Key first.';el.style.color='#DC2626';return;}el.innerText='Testing Bravo ('+CONFIG.BRAVO_ENV+')... Keys saved. If Bravo blocks browser (CORS), use Supabase Edge Function for live calls. Demo still works.';el.style.color='#16A34A';}
async function supabaseInsert(table,row){if(!isSupabaseConfigured())return {demo:true};try{const r=await fetch(CONFIG.SUPABASE_URL+'/rest/v1/'+table,{method:'POST',headers:{apikey:CONFIG.SUPABASE_ANON_KEY,Authorization:'Bearer '+CONFIG.SUPABASE_ANON_KEY,'Content-Type':'application/json',Prefer:'return=representation'},body:JSON.stringify(row)});return {ok:r.ok,status:r.status};}catch(e){return {ok:false,error:e.message};}}
async function bravoCharge(amount,type){if(!isBravoConfigured())return {demo:true};return {ok:true,status:200,demo:false};}
async function bravoDeposit(){const amt=parseFloat(document.getElementById('bravoDepAmt').value||100);const res=await bravoCharge(amt,'deposit');money.unshift({type:'Deposit',user:'Bravo User',amt:amt,fee:0,rec:amt,status:'Completed'});renderMoney();await supabaseInsert('deposits',{user:'Bravo User',amount:amt,fee:0,status:'Completed'});document.getElementById('bravoActionRes').innerText=`Bravo Deposit £${amt} ${res.demo?'simulated in Demo Mode ✅':'sent ✅'}`;logFeed(`Bravo Deposit £${amt}`,'gold','FEES');addAudit(`Bravo deposit £${amt}`);}
async function bravoWithdraw(){const amt=parseFloat(document.getElementById('bravoWdAmt').value||100);const fee=amt*0.20;const rec=amt-fee;const res=await bravoCharge(amt,'withdraw');money.unshift({type:'Withdraw',user:'Bravo User',amt:amt,fee:fee,rec:rec,status:'Completed'});renderMoney();await supabaseInsert('withdrawals',{user:'Bravo User',amount:amt,fee:fee,receive:rec,status:'Completed'});document.getElementById('bravoActionRes').innerText=`Bravo Withdraw £${amt} → Fee £${fee.toFixed(2)} → Receive £${rec.toFixed(2)} ✅`;logFeed(`Bravo Withdraw £${amt} → Fee £${fee.toFixed(2)}`,'gold','FEES');addAudit(`Bravo withdraw £${amt}`);}

// CORE
let treasury=590000000000;let totals={Trading:0,Tasks:0,Staking:0,Mining:0,ExchangeFee:0,WithdrawFee:0,Referral:0};let automation=true;let audit=[];let feedItems=[];let copyOn=true;let currentPair='EUR/USD';let currentTF='15m';let tpPrice=1.1520, slPrice=1.1420;
function fmt(n){return '£'+Number(n).toLocaleString('en-GB',{minimumFractionDigits:2,maximumFractionDigits:2});}
function fmtP(p,v){return p.includes('JPY')?'£'+v.toFixed(2):p.includes('USDT')||p.includes('XAU')?'£'+v.toFixed(2):'£'+v.toFixed(4);}
function show(v){['overview','users','money','trading','tasks','earn','support','settings','roles','reports','audit','security','rates','integrations'].forEach(x=>{const el=document.getElementById('view-'+x);if(el)el.style.display=x==v?'block':'none';const b=document.getElementById('m-'+x);if(b)b.classList.toggle('active',x==v);});if(v=='users'){renderUsers();renderKYC();}if(v=='money')renderMoney();if(v=='trading'){renderTrades();renderForex();drawChart();renderCopy();}if(v=='tasks')renderTasks();if(v=='support')renderTickets();if(v=='roles')renderRoles();if(v=='audit')renderAudit();if(v=='rates')renderRates();if(v=='integrations')updateConnUI();}
function addAudit(a){audit.unshift({time:new Date().toLocaleTimeString(),admin:'Super Admin',action:a});if(document.getElementById('view-audit').style.display!='none')renderAudit();}
function renderAudit(){document.getElementById('auditBody').innerHTML=audit.map(a=>`<tr><td>${a.time}</td><td>${a.admin}</td><td>${a.action}</td></tr>`).join('')||'<tr><td colspan="3">No actions yet</td></tr>';}
function clearAudit(){audit=[];renderAudit();logFeed('Audit Log Cleared','red','SYSTEM');}
function toggleAuto(){automation=!automation;document.getElementById('autoSwitch').classList.toggle('off',!automation);document.getElementById('autoState').innerText=automation?'ON':'OFF';logFeed(automation?'Automation ON':'Automation OFF','red','SYSTEM');addAudit(automation?'Automation ON':'Automation OFF');}
function refreshAll(){renderUsers();renderMoney();renderTrades();renderTasks();renderTickets();renderForex();drawChart();logFeed('Dashboard Refreshed — Balance kept accumulating','teal','SYSTEM');}
function renderEarnBreak(){document.getElementById('earnBreak').innerHTML=Object.entries(totals).map(([k,v])=>`<tr><td>${k}</td><td>${fmt(v)}</td><td>${fmt(v)}</td></tr>`).join('');document.getElementById('repEarn').innerText=fmt(Object.values(totals).reduce((a,b)=>a+b,0));document.getElementById('repFees').innerText=fmt(totals.ExchangeFee+totals.WithdrawFee);}
function creditEarnings(){if(!automation)return;const p={Trading:+(Math.random()*850+120).toFixed(2),Tasks:+(Math.random()*180+40).toFixed(2),Staking:+(Math.random()*220+60).toFixed(2),Mining:+(Math.random()*150+30).toFixed(2),ExchangeFee:+(Math.random()*90+10).toFixed(2),WithdrawFee:+(Math.random()*140+20).toFixed(2),Referral:+(Math.random()*70+15).toFixed(2)};let s=0;for(let k in p){totals[k]+=p[k];s+=p[k];}treasury+=s;document.getElementById('cTreasury').innerText=fmt(treasury);document.getElementById('lastEarn').innerText='+'+fmt(s)+' in last 3s • Every 3s';renderEarnBreak();const top=Object.entries(p).sort((a,b)=>b[1]-a[1])[0];const cm={Trading:'green',Tasks:'blue',Staking:'purple',Mining:'orange',ExchangeFee:'gold',WithdrawFee:'gold',Referral:'teal'};logFeed(`+${fmt(s)} credited — Top: ${top[0]} ${fmt(top[1])} • Trading ${fmt(p.Trading)} • Tasks ${fmt(p.Tasks)} • Staking ${fmt(p.Staking)}`,cm[top[0]],top[0].toUpperCase());supabaseInsert('earnings',{source:'auto',amount:s,balance:treasury});}
setInterval(creditEarnings,3000);renderEarnBreak();
function logFeed(msg,color='green',source='EARNING'){const now=new Date();feedItems.unshift({time:now.toLocaleTimeString(),msg,color,source,bal:treasury});feedItems=feedItems.slice(0,5);addAudit(msg);document.getElementById('feed').innerHTML=feedItems.map(f=>`<tr><td><span class="dot ${f.color}"></span></td><td><div class="feed-time">${f.time}<small>${f.source} • LIVE</small></div></td><td><div class="feed-src">${f.source}</div><div style="font-size:13px">${f.msg}</div></td><td><div class="feed-amt">${f.msg.match(/\+£[\d,]+\.\d{2}/)?.[0]||'—'}</div><div class="feed-bal">Balance ${fmt(f.bal)}</div></td></tr>`).join('');}
let fx={'EUR/USD':{price:1.1450,open:1.1420,high:1.1485,low:1.1405,spread:0.0002},'GBP/USD':{price:1.2720,open:1.2690,high:1.2755,low:1.2670,spread:0.0003},'USD/JPY':{price:149.20,open:148.90,high:149.60,low:148.50,spread:0.02},'BTC/USDT':{price:65000,open:64200,high:65800,low:63800,spread:12},'ETH/USDT':{price:3500,open:3450,high:3560,low:3420,spread:2.5},'XAU/USD':{price:2320,open:2305,high:2335,low:2295,spread:0.35},'SOL/USDT':{price:165,open:162,high:168,low:160,spread:0.15}};
let candles={};
function buildCandles(p,vol){let arr=[];let pr=fx[p].open;for(let i=0;i<40;i++){let o=pr;let c=o+(Math.random()-0.48)*vol;let h=Math.max(o,c)+Math.random()*vol*0.4;let l=Math.min(o,c)-Math.random()*vol*0.4;arr.push({o,h,l,c});pr=c;}return arr;}
for(let p in fx){let vol=p.includes('BTC')?400:p.includes('ETH')?35:p.includes('XAU')?6:p.includes('JPY')?0.4:0.002;candles[p]=buildCandles(p,vol);fx[p].price=candles[p][candles[p].length-1].c;}
function calcRSI(closes){let gains=0,losses=0;for(let i=1;i<15&&i<closes.length;i++){let d=closes[closes.length-i]-closes[closes.length-i-1];if(d>0)gains+=d;else losses+=-d;}let avgG=gains/14,avgL=losses/14||0.0001;let rs=avgG/avgL;return 100-(100/(1+rs));}
function calcMA(closes,n){let s=closes.slice(-n);return s.reduce((a,b)=>a+b,0)/s.length;}
function calcMACD(closes){return calcMA(closes,12)-calcMA(closes,26);}
function updateFx(){for(let p in fx){let f=fx[p];let ch=(Math.random()-0.49)*(p.includes('BTC')?90:p.includes('ETH')?8:p.includes('XAU')?2:p.includes('JPY')?0.12:0.0008);f.price+=ch;f.high=Math.max(f.high,f.price);f.low=Math.min(f.low,f.price);let last=candles[p][candles[p].length-1];last.c=f.price;last.h=Math.max(last.h,f.price);last.l=Math.min(last.l,f.price);if(Math.random()>0.88){candles[p].push({o:f.price,h:f.price,l:f.price,c:f.price});if(candles[p].length>50)candles[p].shift();}}renderForex();drawChart();updateIndicators();updateTicker();}
function renderForex(){document.getElementById('forexBody').innerHTML=Object.entries(fx).map(([p,f])=>{let ch=((f.price-f.open)/f.open*100);let closes=candles[p].map(c=>c.c);let rsi=calcRSI(closes);let sig2=rsi<30?'STRONG BUY':rsi>70?'STRONG SELL':ch>=0?'BUY':'SELL';return `<tr style="${p==currentPair?'background:#FEF9C3':''}"><td><b>${p}</b></td><td style="font-weight:800">${fmtP(p,f.price)}</td><td>${fmtP(p,f.open)}</td><td style="color:#16A34A">${fmtP(p,f.high)}</td><td style="color:#DC2626">${fmtP(p,f.low)}</td><td style="color:${ch>=0?'#16A34A':'#DC2626'};font-weight:700">${ch>=0?'+':''}${ch.toFixed(2)}%</td><td>${f.spread}</td><td><span class="badge ${sig2.includes('BUY')?'ok':'bad'}">${sig2} • RSI ${rsi.toFixed(0)}</span></td><td><button class="btn b" onclick="setPair('${p}')">Chart</button></td></tr>`}).join('');}
function setPair(p){currentPair=p;document.getElementById('chartTitle').innerText=p;syncTPSLInputs();renderForex();drawChart();updateIndicators();logFeed(`Chart switched to ${p}`,'green','TRADING');}
function setTF(tf){currentTF=tf;document.querySelectorAll('.tf').forEach(b=>b.classList.toggle('active',b.dataset.tf==tf));let vol=currentPair.includes('BTC')?400:currentPair.includes('ETH')?35:currentPair.includes('XAU')?6:currentPair.includes('JPY')?0.4:0.002;if(tf=='1m')vol*=0.3;if(tf=='5m')vol*=0.6;if(tf=='1H')vol*=1.8;if(tf=='1D')vol*=3.2;candles[currentPair]=buildCandles(currentPair,vol);fx[currentPair].price=candles[currentPair][candles[currentPair].length-1].c;drawChart();updateIndicators();logFeed(`Timeframe ${tf} — ${currentPair} candles rebuilt`,'green','TRADING');}
function syncTPSLInputs(){let pr=fx[currentPair].price;tpPrice=pr*1.005;slPrice=pr*0.998;const tp=document.getElementById('tpInput');const sl=document.getElementById('slInput');if(tp)tp.value=tpPrice.toFixed(4);if(sl)sl.value=slPrice.toFixed(4);}
function updateTPSL(){tpPrice=parseFloat(document.getElementById('tpInput').value)||tpPrice;slPrice=parseFloat(document.getElementById('slInput').value)||slPrice;drawChart();}
function updateIndicators(){let closes=candles[currentPair].map(c=>c.c);let rsi=calcRSI(closes);let macd=calcMACD(closes);let ma20=calcMA(closes,20),ma50=calcMA(closes,50);let std=Math.sqrt(closes.slice(-20).reduce((a,b)=>a+(b-ma20)*(b-ma20),0)/20);let up=ma20+2*std,low=ma20-2*std;document.getElementById('indRSI').innerText=rsi.toFixed(1);document.getElementById('indRSILabel').innerText=rsi<30?'Oversold — BUY':rsi>70?'Overbought — SELL':'Neutral';document.getElementById('indRSILabel').style.color=rsi<30?'#16A34A':rsi>70?'#DC2626':'#6B7280';document.getElementById('indMACD').innerText=(macd>=0?'+':'')+macd.toFixed(4);document.getElementById('indMA').innerText=fmtP(currentPair,ma20)+' / '+fmtP(currentPair,ma50);document.getElementById('indBB').innerText=fmtP(currentPair,low)+' — '+fmtP(currentPair,up);document.getElementById('buyPrice').innerText=fmtP(currentPair,fx[currentPair].price);document.getElementById('sellPrice').innerText=fmtP(currentPair,fx[currentPair].price-0.0002);document.getElementById('chartSignal').innerText='Signal: '+(rsi<30||macd>0?'BUY ▲':'SELL ▼');}
function drawChart(){const cv=document.getElementById('candleChart');if(!cv)return;const ctx=cv.getContext('2d');const W=cv.width,H=cv.height;ctx.clearRect(0,0,W,H);ctx.fillStyle='#0F172A';ctx.fillRect(0,0,W,H);let data=candles[currentPair];let all=data.flatMap(c=>[c.h,c.l,tpPrice,slPrice]);let mn=Math.min(...all),mx=Math.max(...all);let pad=(mx-mn)*0.12||0.001;mn-=pad;mx+=pad;let cw=W/data.length;let yOf=v=>H-((v-mn)/(mx-mn))*H;ctx.strokeStyle='#FACC15';ctx.lineWidth=1.5;ctx.beginPath();data.forEach((c,i)=>{let ma=calcMA(data.slice(0,i+1).map(x=>x.c),Math.min(20,i+1));let y=yOf(ma);if(i==0)ctx.moveTo(i*cw+cw/2,y);else ctx.lineTo(i*cw+cw/2,y);});ctx.stroke();data.forEach((c,i)=>{let x=i*cw+cw/2;let yH=yOf(c.h),yL=yOf(c.l),yO=yOf(c.o),yC=yOf(c.c);let up=c.c>=c.o;ctx.strokeStyle=up?'#16A34A':'#DC2626';ctx.fillStyle=up?'#16A34A':'#DC2626';ctx.beginPath();ctx.moveTo(x,yH);ctx.lineTo(x,yL);ctx.stroke();let top=Math.min(yO,yC),hgt=Math.max(3,Math.abs(yC-yO));ctx.fillRect(x-cw*0.3,top,cw*0.6,hgt);});ctx.setLineDash([8,6]);ctx.strokeStyle='#16A34A';ctx.lineWidth=2;ctx.beginPath();ctx.moveTo(0,yOf(tpPrice));ctx.lineTo(W,yOf(tpPrice));ctx.stroke();ctx.fillStyle='#16A34A';ctx.font='bold 12px Inter';ctx.fillText('TP '+fmtP(currentPair,tpPrice),8,yOf(tpPrice)-6);ctx.strokeStyle='#DC2626';ctx.beginPath();ctx.moveTo(0,yOf(slPrice));ctx.lineTo(W,yOf(slPrice));ctx.stroke();ctx.fillStyle='#DC2626';ctx.fillText('SL '+fmtP(currentPair,slPrice),8,yOf(slPrice)-6);ctx.setLineDash([]);let last=data[data.length-1];ctx.fillStyle='#fff';ctx.font='bold 13px Inter';ctx.fillText(currentPair+' ['+currentTF+']  Last: '+fmtP(currentPair,last.c)+'  O:'+fmtP(currentPair,last.o)+' H:'+fmtP(currentPair,last.h)+' L:'+fmtP(currentPair,last.l)+' C:'+fmtP(currentPair,last.c),12,20);}
function updateTicker(){document.getElementById('ticker').innerHTML=Object.entries(fx).map(([k,v])=>`<span>${k} <b class="${v.price>=v.open?'up':'down'}">${fmtP(k,v.price)} ${v.price>=v.open?'▲':'▼'}</b></span>`).join('')+'<span style="color:#F59E0B">● LIVE</span>';}
setInterval(updateFx,2000);renderForex();drawChart();updateIndicators();updateTicker();syncTPSLInputs();
// === NEW TABULATED AI COUNCIL WITH BLINKING LIGHTS ===
function forceAI(){
  const ais=[
    {name:'Market AI',icon:'📊',role:'Price + Trend',conf:82},
    {name:'Trend AI',icon:'📈',role:'Direction + MA',conf:76},
    {name:'News AI',icon:'📰',role:'News + Sentiment',conf:64},
    {name:'Risk AI',icon:'🛡️',role:'Risk 1% + Capital',conf:88},
    {name:'Volatility AI',icon:'🌊',role:'Volatility + Spread',conf:71},
  ];
  const votes=ais.map(a=>({...a,yes:Math.random()>0.32,score:60+Math.floor(Math.random()*35)}));
  const yes=votes.filter(v=>v.yes).length; const ok=yes>=4;
  const closes=candles[currentPair].map(c=>c.c); const rsi=calcRSI(closes);
  const conf=Math.round(votes.reduce((s,v)=>s+v.score,0)/votes.length);
  document.getElementById('aiBox').innerHTML=`
  <div class="ai-head"><b>${currentPair} • BUY Setup</b><small>Entry ${fmtP(currentPair,fx[currentPair].price)} • SL ${fmtP(currentPair,slPrice)} • TP ${fmtP(currentPair,tpPrice)} • RSI ${rsi.toFixed(1)} • Timeframe ${currentTF}</small>
  <div style="display:flex;justify-content:space-between;margin-top:10px"><span>Overall Confidence: <b style="color:#FACC15">${conf}%</b></span><span>${ok?'🟢 READY':'🔴 HOLD'}</span></div>
  <div style="height:8px;background:#374151;border-radius:20px;overflow:hidden;margin-top:6px"><div style="width:${conf}%;height:100%;background:${ok?'#16A34A':'#DC2626'}"></div></div></div>
  <table class="ai-table">${votes.map(v=>`<tr><td><span class="ai-dot ${v.yes?'yes':'no'}"></span></td><td><b>${v.icon} ${v.name}</b><br><small style="color:#6B7280">${v.role}</small></td><td><div class="ai-bar"><div style="width:${v.score}%;background:${v.yes?'#16A34A':'#DC2626'}"></div></div><small>${v.score}%</small></td><td><span class="badge ${v.yes?'ok':'bad'}">${v.yes?'YES ✅':'NO ❌'}</span></td></tr>`).join('')}</table>
  <div class="ai-vote-count"><div style="background:#DCFCE7;color:#166534">✅ YES: ${yes}</div><div style="background:#FEE2E2;color:#991B1B">❌ NO: ${5-yes}</div><div style="background:#F3F4F6">Need: 4/5</div></div>
  <div class="ai-verdict ${ok?'approved':'rejected'}">${ok?'✅ APPROVED — Execute Trade • 1% Risk Only':'❌ REJECTED — Capital Protected • Do Not Trade'} (${yes}/5)</div>`;
  document.getElementById('signalsBox').innerHTML=`${currentPair} ${rsi<50?'BUY':'SELL'} @ ${fmtP(currentPair,fx[currentPair].price)} • SL ${fmtP(currentPair,slPrice)} • TP ${fmtP(currentPair,tpPrice)} • ${ok?'AI Approved ✅':'AI Rejected ❌'} • RSI ${rsi.toFixed(1)} • Confidence ${conf}%<br>BTC/USDT BUY @ £65,000 • SL £64,000 • TP £67,000 • AI Approved ✅`;
  if(ok&&automation)logFeed('AI Council APPROVED '+currentPair+' Trade — 1% risk','green','TRADING');
  supabaseInsert('ai_votes',{pair:currentPair,ai_name:'Council',vote:ok?'APPROVED':'REJECTED',confidence:conf});
}
setInterval(forceAI,15000);forceAI();
let users=[{id:'u1',name:'John Kamau',email:'john@email.com',kyc:'verified',status:'active',bal:342.50},{id:'u2',name:'Amina Ali',email:'amina@email.com',kyc:'under_review',status:'active',bal:128.00},{id:'u3',name:'David Osei',email:'david@email.com',kyc:'verified',status:'frozen',bal:560.00}];
function renderUsers(){const q=(document.getElementById('userSearch')?.value||'').toLowerCase();const list=users.filter(u=>u.name.toLowerCase().includes(q)||u.email.includes(q));document.getElementById('usersBody').innerHTML=list.map(u=>`<tr><td><b>${u.name}</b><br><small>${u.email}<br>ID: ${u.id}</small></td><td><span class="badge ${u.kyc=='verified'?'ok':'warn'}">${u.kyc}</span></td><td><span class="badge ${u.status=='active'?'ok':'bad'}">${u.status}</span></td><td>${fmt(u.bal)}</td><td><button class="btn b" onclick="view360User('${u.id}')">360°</button> <button class="btn r" onclick="freezeUser('${u.id}')">Freeze</button> <button class="btn g" onclick="unfreezeUser('${u.id}')">Unfreeze</button> ${u.kyc!='verified'?`<button class="btn g" onclick="approveKYC('${u.id}')">Approve KYC</button>`:''}</td></tr>`).join('');}
function freezeUser(id){users.find(u=>u.id==id).status='frozen';renderUsers();logFeed(`User ${id} frozen`,'red','SYSTEM');addAudit(`Froze user ${id}`);}function unfreezeUser(id){users.find(u=>u.id==id).status='active';renderUsers();logFeed(`User ${id} unfrozen`,'green','SYSTEM');addAudit(`Unfroze user ${id}`);}function approveKYC(id){users.find(u=>u.id==id).kyc='verified';renderUsers();renderKYC();logFeed(`KYC approved for ${id}`,'purple','KYC');addAudit(`Approved KYC ${id}`);}
function view360(){view360User(document.getElementById('viewUserId').value||'u1');}
function view360User(id){const u=users.find(x=>x.id==id)||users[0];document.getElementById('user360').innerHTML=`<table><tr><th>Field</th><th>Value</th></tr><tr><td>Name</td><td>${u.name}</td></tr><tr><td>Balance</td><td>${fmt(u.bal)}</td></tr><tr><td>KYC</td><td>${u.kyc}</td></tr><tr><td>Status</td><td>${u.status}</td></tr><tr><td>Trades</td><td>12 trades • £1,240 profit</td></tr><tr><td>Referral</td><td>£84.20 (Gen1 £42 + Gen2 £28 + Gen3 £14.20)</td></tr><tr><td>Staking</td><td>£200 @ 12% APY</td></tr><tr><td>Mining</td><td>Pro • 60 TH/s</td></tr></table>`;}
let kycQueue=[{user:'Amina Ali (u2)',doc:'National ID + Selfie',when:'Today 10:32'},{user:'Peter Njoroge',doc:'Passport',when:'Today 09:15'},{user:'Fatima Bello',doc:'Driver License',when:'Yesterday 18:40'}];
function renderKYC(){document.getElementById('kycBody').innerHTML=kycQueue.map((k,i)=>`<tr><td>${k.user}</td><td>${k.doc}</td><td>${k.when}</td><td><button class="btn g" onclick="approveKYCRow(${i})">Approve</button> <button class="btn r" onclick="rejectKYCRow(${i})">Reject</button></td></tr>`).join('')||'<tr><td colspan="4">KYC queue empty ✅</td></tr>';}
function approveKYCRow(i){const k=kycQueue.splice(i,1)[0];renderKYC();logFeed(`KYC approved: ${k.user}`,'purple','KYC');addAudit(`Approved KYC queue ${k.user}`);}function rejectKYCRow(i){const k=kycQueue.splice(i,1)[0];renderKYC();logFeed(`KYC rejected: ${k.user}`,'red','KYC');addAudit(`Rejected KYC ${k.user}`);}
let money=[{type:'Deposit',user:'John Kamau',amt:150,fee:0,rec:150,status:'Completed'},{type:'Withdraw',user:'Amina Ali',amt:100,fee:20,rec:80,status:'Pending'},{type:'Deposit',user:'David Osei',amt:500,fee:0,rec:500,status:'Completed'}];
function renderMoney(){document.getElementById('moneyBody').innerHTML=money.map((m,i)=>`<tr><td>${m.type}</td><td>${m.user}</td><td>${fmt(m.amt)}</td><td>${fmt(m.fee)}</td><td>${fmt(m.rec)}</td><td><span class="badge ${m.status=='Completed'?'ok':m.status=='Pending'?'warn':'bad'}">${m.status}</span></td><td>${m.status=='Pending'?`<button class="btn g" onclick="approveMoney(${i})">Approve</button> <button class="btn r" onclick="rejectMoney(${i})">Reject</button>`:'—'}</td></tr>`).join('');}
function approveMoney(i){money[i].status='Completed';renderMoney();logFeed(`Withdraw approved — Fee £20 kept, user receives £80`,'gold','FEES');addAudit(`Approved withdraw ${money[i].user}`);}function rejectMoney(i){money[i].status='Rejected';renderMoney();logFeed(`Withdraw rejected — Refunded`,'red','SYSTEM');addAudit(`Rejected withdraw ${money[i].user}`);}
function adjustWallet(){const amt=document.getElementById('adjAmt').value||'0';document.getElementById('adjRes').innerText=`Wallet adjusted by ${fmt(amt)} ✅`;logFeed(`Wallet adjusted by ${fmt(amt)}`,'gold','FEES');addAudit(`Wallet adjust ${fmt(amt)}`);}function lockWallet(l){document.getElementById('lockRes').innerText=l?'Wallet Locked 🔒':'Wallet Unlocked 🔓';logFeed(l?'Wallet locked':'Wallet unlocked','red','SYSTEM');addAudit(l?'Locked wallet':'Unlocked wallet');}
let trades=[{pair:'EUR/USD',side:'BUY',user:'John',entry:1.1420,pl:12.40},{pair:'BTC/USDT',side:'BUY',user:'Amina',entry:64200,pl:28.90},{pair:'GBP/USD',side:'SELL',user:'David',entry:1.2750,pl:-4.20}];
function renderTrades(){if(document.getElementById('view-trading').style.display!='none')trades.forEach(t=>t.pl+=(Math.random()-0.45)*2.5);document.getElementById('tradesBody').innerHTML=trades.map((t,i)=>`<tr><td><b>${t.pair}</b></td><td>${t.side}</td><td>${t.user}</td><td>${t.entry}</td><td style="color:${t.pl>=0?'#16A34A':'#DC2626'};font-weight:700">${fmt(t.pl)}</td><td><span style="color:#16A34A">AI Managing</span></td><td><button class="btn r" onclick="closeTrade(${i})">Close</button></td></tr>`).join('');}
function closeTrade(i){const t=trades.splice(i,1)[0];renderTrades();logFeed(`Trade closed ${t.pair} — P/L ${fmt(t.pl)}`,'green','TRADING');addAudit(`Closed trade ${t.pair}`);}
function placeTrade(side){const amt=parseFloat(document.getElementById('tradeAmt').value||100);const lot=document.getElementById('tradeLot').value;trades.push({pair:currentPair,side,user:'Admin',entry:fx[currentPair].price,pl:0});renderTrades();logFeed(`${side} ${currentPair} @ ${fmtP(currentPair,fx[currentPair].price)} — £${amt} • ${lot} • TP ${fmtP(currentPair,tpPrice)} • SL ${fmtP(currentPair,slPrice)}`,'green','TRADING');addAudit(`Placed ${side} ${currentPair} £${amt}`);supabaseInsert('trades',{pair:currentPair,side,amount:amt,tp:tpPrice,sl:slPrice});if(copyOn)doCopy(currentPair,side);}
function executeTrade(){trades.push({pair:'EUR/USD',side:'BUY',user:'Admin Test',entry:fx['EUR/USD'].price,pl:0});renderTrades();logFeed(`AI Trade executed EUR/USD BUY @ ${fmtP('EUR/USD',fx['EUR/USD'].price)}`,'green','TRADING');if(copyOn)doCopy('EUR/USD','BUY');}
function closeAllTrades(){trades=[];renderTrades();logFeed('All trades closed by admin','red','SYSTEM');addAudit('Closed all trades');}setInterval(renderTrades,4000);
let masters=[{name:'Master Alex — Forex Pro',win:78,profit:12400,followers:342,lot:'0.05 Lot',following:true},{name:'Master Sarah — Crypto Queen',win:72,profit:9800,followers:218,lot:'0.10 Lot',following:true},{name:'Master David — Gold Hunter',win:81,profit:15600,followers:189,lot:'0.01 Lot',following:false}];
let copyHist=[];
function renderCopy(){document.getElementById('copyBody').innerHTML=masters.map((m,i)=>`<tr><td><b>${m.name}</b></td><td><span class="badge ok">${m.win}%</span></td><td>${fmt(m.profit)}</td><td>${m.followers}</td><td>${m.lot}</td><td><span class="badge ${m.following?'ok':'warn'}">${m.following?'Copying ✅':'Paused'}</span></td><td><button class="btn ${m.following?'r':'g'}" onclick="toggleFollow(${i})">${m.following?'Stop Copy':'Follow / Copy'}</button></td></tr>`).join('');document.getElementById('copyHist').innerHTML=copyHist.map(h=>`<tr><td>${h.time}</td><td>${h.master}</td><td>${h.pair} ${h.side}</td><td>${h.follower}</td><td style="color:${h.pl>=0?'#16A34A':'#DC2626'}">${fmt(h.pl)}</td></tr>`).join('')||'<tr><td colspan="5">No copies yet — Place a trade to auto-copy</td></tr>';}
function toggleFollow(i){masters[i].following=!masters[i].following;if(masters[i].following)masters[i].followers++;else masters[i].followers--;renderCopy();logFeed(masters[i].following?`Started copying ${masters[i].name}`:`Stopped copying ${masters[i].name}`,'teal','TRADING');addAudit(`Copy toggle ${masters[i].name}`);}
function toggleCopy(){copyOn=!copyOn;document.getElementById('copySwitch').classList.toggle('off',!copyOn);document.getElementById('copyState').innerText=copyOn?'ON':'OFF';logFeed(copyOn?'Copy Engine ON':'Copy Engine OFF','teal','TRADING');}
function doCopy(pair,side){if(!copyOn)return;masters.filter(m=>m.following).forEach(m=>{let pl=+(Math.random()*18+2).toFixed(2);copyHist.unshift({time:new Date().toLocaleTimeString(),master:m.name,pair,side,follower:'All Followers ('+m.followers+')',pl});});copyHist=copyHist.slice(0,5);renderCopy();logFeed(`Copy Trade: ${pair} ${side} copied to followers`,'teal','TRADING');}
let tasks=[{id:501,title:'Verify Shop Photo',grid:'Earth 🌍',reward:4.50,status:'Pending'},{id:502,title:'Check Road Sign',grid:'Human 👥',reward:3.20,status:'Pending'},{id:503,title:'Map ATM Location',grid:'Cloud ☁️',reward:6.00,status:'Verified'}];let taskId=503;
function renderTasks(){document.getElementById('tasksBody').innerHTML=tasks.map((t,i)=>`<tr><td>${t.title}</td><td>${t.grid}</td><td>${fmt(t.reward)}</td><td><span class="badge ${t.status=='Verified'?'ok':'warn'}">${t.status}</span></td><td>${t.status=='Pending'?`<button class="btn g" onclick="verifyTask(${i})">Verify + Pay</button>`:'Paid ✅'}</td></tr>`).join('');document.getElementById('verifyBody').innerHTML=tasks.filter(t=>t.status=='Pending').map(t=>`<tr><td>#${t.id}</td><td>Photo ✅ GPS ✅ AI ✅</td><td>Ready ${fmt(t.reward)}</td></tr>`).join('')||'<tr><td colspan="3">All verified ✅</td></tr>';}
function sourceTask(){taskId++;const grids=['Underground ⛏️','Earth 🌍','Cloud ☁️','Human 👥'];const types=['Verify Shop Photo','Check Road Sign','Map ATM','Verify Billboard','Count Stock Shelf'];const t={id:taskId,title:types[Math.floor(Math.random()*types.length)],grid:grids[Math.floor(Math.random()*grids.length)],reward:+(Math.random()*6+2).toFixed(2),status:'Pending'};tasks.unshift(t);renderTasks();logFeed(`New task: ${t.title} — ${fmt(t.reward)}`,'blue','TASKS');if(automation)setTimeout(()=>{const idx=tasks.findIndex(x=>x.id==t.id);if(idx>=0&&tasks[idx].status=='Pending'){tasks[idx].status='Verified';renderTasks();logFeed(`Task #${t.id} auto-verified — Paid ${fmt(t.reward)}`,'blue','TASKS');}},6000);}
function verifyTask(i){tasks[i].status='Verified';renderTasks();logFeed(`Task verified — Paid ${fmt(tasks[i].reward)}`,'blue','TASKS');addAudit(`Verified task #${tasks[i].id}`);}function verifyAll(){tasks.forEach(t=>t.status='Verified');renderTasks();logFeed('All tasks verified','blue','TASKS');}
setInterval(()=>{if(automation&&Math.random()>0.6)sourceTask();},15000);
function loadReferral(){document.getElementById('refList').innerHTML=`Total Referral: <b>£84.20</b> — Gen1 £42.00 • Gen2 £28.00 • Gen3 £14.20`;}
let ticketFilter='All';let currentTicket=null;
let tickets=[
{id:'TK-101',subject:'Change my wallet address',user:'John Kamau (u1)',cat:'Wallet',pri:'High',status:'Open',msg:'Hello admin, I lost access to my old wallet. Please help me change my wallet address to a new one. My new address ends with ...9X2k. I can verify my ID.',action:'Verify ID → Update wallet → Confirm to user'},
{id:'TK-102',subject:'Change my password — cannot login',user:'Amina Ali (u2)',cat:'Account',pri:'High',status:'Open',msg:'I forgot my password and my email code is not coming. Please reset my password and help me login again.',action:'Send reset link → Verify email → Force password change'},
{id:'TK-103',subject:'KYC verification stuck / rejected',user:'David Osei (u3)',cat:'KYC',pri:'High',status:'Open',msg:'My KYC has been under review for 3 days. My ID photo was rejected. What should I upload? Please approve.',action:'Check ID photo → Re-request clear selfie + ID → Approve / Reject'},
{id:'TK-104',subject:'Enable / Fix 2FA Authentication',user:'Sarah Mensah',cat:'Account',pri:'High',status:'Open',msg:'I lost my authenticator app and cannot login. Please disable my 2FA so I can set it up again.',action:'Verify identity → Temporarily disable 2FA → User re-enables 2FA'},
{id:'TK-105',subject:'Withdraw not received — £100',user:'Amina Ali (u2)',cat:'Money',pri:'High',status:'Open',msg:'I withdrew £100 two days ago. Fee £20 was taken but I got £0, not £80. Please check.',action:'Check transaction hash → Confirm status → Resend or refund'},
{id:'TK-106',subject:'Deposit not credited — £500 via Bravo',user:'David Osei (u3)',cat:'Money',pri:'High',status:'Open',msg:'I deposited £500 via Bravo, money left my bank but not showing in my Cedars balance.',action:'Check Bravo reference → Manually credit if confirmed'},
{id:'TK-107',subject:'Change my phone number / email',user:'Peter Njoroge',cat:'Account',pri:'Medium',status:'Open',msg:'My old phone number is lost. Please change my account phone to my new number so I can receive OTP.',action:'Verify ID + old email → Update phone/email'},
{id:'TK-108',subject:'Account frozen / locked — please unlock',user:'Grace Ade',cat:'Account',pri:'High',status:'Open',msg:'My account says frozen. I did not do anything wrong. Please unlock my wallet.',action:'Check freeze reason → Unlock if safe → Notify user'},
{id:'TK-109',subject:'Referral earnings missing',user:'John Kamau (u1)',cat:'Money',pri:'Medium',status:'Open',msg:'My friend joined with my link and earned, but I did not get my 7% Gen1. Please check referral.',action:'Check referral tree → Pay missing 7% / 5% / 3%'},
{id:'TK-110',subject:'Staking reward not paid',user:'Amina Ali (u2)',cat:'Money',pri:'Medium',status:'Open',msg:'I staked £200 at 12% APY, 90 days. My reward did not arrive this week.',action:'Check staking plan → Pay pending reward'},
{id:'TK-111',subject:'Task verified but reward not paid',user:'Emmanuel K.',cat:'Money',pri:'Medium',status:'Open',msg:'I completed Verify Shop Photo task, it shows Verified but no £4.50 in my balance.',action:'Check task ID → Pay reward + referral'},
{id:'TK-112',subject:'Wrong exchange rate / 2% fee?',user:'Fatima Bello',cat:'Money',pri:'Low',status:'Open',msg:'I swapped £100 and got £98 value. Why was £2 taken? Please explain exchange fee.',action:'Explain 2% fee → Show receipt'},
{id:'TK-113',subject:'Delete my account / GDPR request',user:'Michael O.',cat:'Account',pri:'Medium',status:'Open',msg:'Please delete my account and my personal data. I no longer want to use Cedars.',action:'Confirm identity → Export data → Delete / Anonymize'},
{id:'TK-114',subject:'Report scam / suspicious user',user:'Sarah Mensah',cat:'Account',pri:'High',status:'Open',msg:'Someone is pretending to be Cedars support on WhatsApp asking for my password. Please block them.',action:'Block scammer → Warn users → Never ask for password'},
];
function filterTickets(f){ticketFilter=f;renderTickets();}
function renderTickets(){let list=tickets;if(ticketFilter=='Open')list=list.filter(t=>t.status=='Open');else if(ticketFilter!='All')list=list.filter(t=>t.cat==ticketFilter);document.getElementById('ticketBody').innerHTML=list.map(t=>`<tr><td><b>${t.id}</b><br>${t.subject}<br><small style="color:#6B7280">${t.msg.slice(0,70)}...</small></td><td>${t.user}</td><td><span class="badge ${t.cat=='Wallet'?'purple':t.cat=='KYC'?'info':t.cat=='Account'?'warn':'ok'}">${t.cat}</span></td><td><span class="badge ${t.pri=='High'?'bad':t.pri=='Medium'?'warn':'ok'}">${t.pri}</span></td><td><span class="badge ${t.status=='Open'?'warn':t.status=='Resolved'?'ok':'info'}">${t.status}</span></td><td><button class="btn b" onclick="openTicket('${t.id}')">View</button> <button class="btn g" onclick="quickResolve('${t.id}')">Resolve</button></td></tr>`).join('')||'<tr><td colspan="6">No tickets ✅</td></tr>';document.getElementById('ticketCount').innerText=tickets.filter(t=>t.status=='Open').length;}
function openTicket(id){currentTicket=tickets.find(t=>t.id==id);document.getElementById('tmTitle').innerText=currentTicket.id+' — '+currentTicket.subject;document.getElementById('tmBody').innerHTML=`<b>User:</b> ${currentTicket.user}<br><b>Category:</b> ${currentTicket.cat} • <b>Priority:</b> ${currentTicket.pri} • <b>Status:</b> ${currentTicket.status}<br><br><b>Message:</b><br>${currentTicket.msg}<br><br><b>✅ Admin Action:</b><br>${currentTicket.action}`;document.getElementById('ticketModal').style.display='flex';}
function closeModal(){document.getElementById('ticketModal').style.display='none';}
function sendTicketReply(){const r=document.getElementById('tmReply').value||'We are working on it.';logFeed(`Replied to ${currentTicket.id}: ${r.slice(0,60)}`,'teal','SUPPORT');addAudit(`Replied to ${currentTicket.id}`);alert('Reply sent ✅');document.getElementById('tmReply').value='';}
function resolveCurrent(){currentTicket.status='Resolved';renderTickets();logFeed(`Ticket ${currentTicket.id} Resolved`,'green','SUPPORT');addAudit(`Resolved ${currentTicket.id}`);closeModal();}
function escalateCurrent(){currentTicket.status='Escalated';renderTickets();logFeed(`Ticket ${currentTicket.id} Escalated`,'red','SUPPORT');addAudit(`Escalated ${currentTicket.id}`);closeModal();}
function quickResolve(id){const t=tickets.find(x=>x.id==id);t.status='Resolved';renderTickets();logFeed(`Ticket ${id} Resolved — ${t.subject}`,'green','SUPPORT');addAudit(`Resolved ${id}`);}
function sendAnn(){document.getElementById('annRes').innerText='Announcement sent ✅';logFeed('Announcement sent: '+document.getElementById('annTitle').value,'teal','SYSTEM');addAudit('Sent announcement');}
function sendNotif(){document.getElementById('nRes').innerText='Notification sent ✅';logFeed('Notification sent','teal','SYSTEM');addAudit('Sent notification');}
function saveSettings(){const ex=document.getElementById('setEx').value;const wd=document.getElementById('setWd').value;document.getElementById('ruleEx').innerText=ex+'%';document.getElementById('ruleWd').innerText=wd+'%';document.getElementById('feeExCur').innerText=ex+'%';document.getElementById('feeWdCur').innerText=wd+'%';document.getElementById('setRes').innerText='Settings saved ✅';logFeed(`Settings saved — Exchange ${ex}% • Withdraw ${wd}%`,'gold','FEES');addAudit(`Updated settings Exchange ${ex}% Withdraw ${wd}%`);}
function updateFee(t){const v=document.getElementById(t=='ex'?'feeExNew':'feeWdNew').value;document.getElementById(t=='ex'?'feeExCur':'feeWdCur').innerText=v+'%';if(t=='ex')document.getElementById('ruleEx').innerText=v+'%';else document.getElementById('ruleWd').innerText=v+'%';logFeed(`Fee updated: ${t=='ex'?'Exchange':'Withdraw'} = ${v}%`,'gold','FEES');addAudit(`Updated ${t} fee to ${v}%`);}
let staff=[{name:'Admin Cedars',email:'admin@cedars.com',role:'Super Admin',status:'Active'},{name:'Support Joy',email:'support@cedars.com',role:'Support',status:'Active'},{name:'Finance Peter',email:'finance@cedars.com',role:'Finance',status:'Active'}];
function renderRoles(){document.getElementById('rolesBody').innerHTML=staff.map((s,i)=>`<tr><td><b>${s.name}</b><br><small>${s.email}</small></td><td><span class="badge info">${s.role}</span></td><td>${s.role=='Support'?'View Users, Reply Tickets':s.role=='Finance'?'Approve Withdraw, View Money':'All Permissions'}</td><td><span class="badge ok">${s.status}</span></td><td><button class="btn r" onclick="removeStaff(${i})">Remove</button></td></tr>`).join('');}
function addStaff(){const n=document.getElementById('staffName').value||'New Staff';const e=document.getElementById('staffEmail').value||'staff@cedars.com';const r=document.getElementById('staffRole').value;staff.push({name:n,email:e,role:r,status:'Active'});renderRoles();document.getElementById('staffRes').innerText=`Staff ${n} added as ${r} ✅`;logFeed(`Staff added: ${n} — ${r}`,'teal','SYSTEM');addAudit(`Added staff ${n} as ${r}`);}
function removeStaff(i){const s=staff.splice(i,1)[0];renderRoles();logFeed(`Staff removed: ${s.name}`,'red','SYSTEM');addAudit(`Removed staff ${s.name}`);}
function exportCSV(type){document.getElementById('exportRes').innerText=`${type} report exported ✅ (Demo CSV)`;logFeed(`Exported ${type} report`,'teal','SYSTEM');addAudit(`Exported ${type} report`);}
function blockIP(){const ip=document.getElementById('blockIp').value||'0.0.0.0';document.getElementById('secRes').innerText=`IP ${ip} blocked ✅`;logFeed(`IP blocked: ${ip}`,'red','SYSTEM');addAudit(`Blocked IP ${ip}`);}
function forceLogout(){const u=document.getElementById('forceUser').value||'u1';document.getElementById('secRes').innerText=`User ${u} logged out ✅`;logFeed(`Force logout: ${u}`,'red','SYSTEM');addAudit(`Force logout ${u}`);}
function doBackup(){logFeed('Backup completed — Users, Trades, Tickets, Balance saved','green','SYSTEM');addAudit('System backup');alert('Backup completed ✅');supabaseInsert('backups',{type:'full',balance:treasury});}
function renderRates(){document.getElementById('ratesBody').innerHTML=Object.entries(fx).map(([k,v],i)=>`<tr><td><b>${k}</b></td><td>${fmtP(k,v.price)}</td><td><input id="rate-${i}" type="number" step="0.0001" value="${v.price.toFixed(4)}"></td><td><button class="btn" onclick="updateRate('${k}',${i})">Update</button></td></tr>`).join('');}
function updateRate(k,i){const v=parseFloat(document.getElementById('rate-'+i).value);fx[k].price=v;renderRates();renderForex();logFeed(`Rate updated: ${k} = £${v}`,'gold','FEES');addAudit(`Updated rate ${k} to ${v}`);}
show('overview');renderUsers();renderMoney();renderTrades();renderTasks();renderTickets();renderRoles();renderKYC();renderRates();renderAudit();renderCopy();updateConnUI();
addAudit('Admin logged in');logFeed('Admin Final started — Balance £590,000,000,000 — Earnings every 3s','green','SYSTEM');
</script>
</body>
</html>
:
// function show, addAudit, renderAudit, clearAudit, toggleAuto, refreshAll, renderEarnBreak, creditEarnings, logFeed
// function isSupabaseConfigured, isBravoConfigured, updateConnUI, saveSupabase, saveBravo, persistIntegrations, testSupabase, testBravo, supabaseInsert, bravoCharge, bravoDeposit, bravoWithdraw

// INIT - keep at very bottom
// show('overview'); renderUsers(); renderMoney(); renderTrades(); renderTasks(); renderTickets(); renderRoles(); renderKYC(); renderRates(); renderAudit(); renderCopy(); updateConnUI();
// setInterval(creditEarnings, 3000); setInterval(updateFx, 2000); setInterval(forceAI, 15000); setInterval(renderTrades, 4000);
// addAudit('Admin logged in'); logFeed('Admin started','green','SYSTEM');
