#!/usr/bin/env python3
"""PulseDeck 页面模板（登录页 + 仪表盘）。"""

LOGIN_PAGE = r"""<!DOCTYPE html>
<html lang="zh-CN"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1"><link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 128 128'%3E%3Crect x='6' y='6' width='116' height='116' rx='28' fill='%232f7cf6'/%3E%3Cpath d='M18 66H36L44 44L56 88L66 58L72 66H110' fill='none' stroke='%23fff' stroke-width='7' stroke-linecap='round' stroke-linejoin='round'/%3E%3Ccircle cx='110' cy='66' r='8' fill='%2334c759'/%3E%3C/svg%3E">
<title>PulseDeck · 登录</title>
<style>
:root{color-scheme:light dark;--bg:#f2f2f7;--card:#fff;--ink:#1c1c1e;--sub:#6e6e73;--line:#e3e3e8;--blue:#007aff}
@media(prefers-color-scheme:dark){:root{--bg:#000;--card:#1c1c1e;--ink:#f5f5f7;--sub:#98989f;--line:#38383a;--blue:#0a84ff}}
*{box-sizing:border-box}body{margin:0;min-height:100vh;min-height:100dvh;display:flex;align-items:center;justify-content:center;background:var(--bg);color:var(--ink);font:14px/1.6 -apple-system,BlinkMacSystemFont,"Segoe UI","PingFang SC",sans-serif;padding:16px}
.box{background:var(--card);border-radius:16px;padding:28px 30px;width:100%;max-width:360px}
h1{font-size:20px;font-weight:700;margin:0 0 4px}p{color:var(--sub);font-size:12px;margin:0 0 20px}
input{width:100%;padding:11px 12px;border:1px solid var(--line);border-radius:9px;background:var(--bg);color:var(--ink);font:inherit;font-size:16px}
button{margin-top:14px;width:100%;background:var(--blue);color:#fff;border:0;border-radius:9px;padding:12px;min-height:44px;font-size:15px;font-weight:600;cursor:pointer}
.err{color:#ff3b30;font-size:12px;margin-top:10px;min-height:16px}
</style></head><body><div class="box">
<h1>PulseDeck</h1><p>设备在线脉搏台 · 请输入访问令牌</p>
<form onsubmit="go();return false">
<input type="text" name="username" autocomplete="username" value="PulseDeck" tabindex="-1" aria-hidden="true" style="position:absolute;width:1px;height:1px;padding:0;margin:-1px;overflow:hidden;clip:rect(0,0,0,0);white-space:nowrap;border:0">
<input type="password" id="t" name="current-password" placeholder="访问令牌" autocomplete="current-password" autofocus><div class="err" id="e"></div>
<button type="submit">进入</button>
</form>
</div><script>
function go(){var t=document.getElementById('t').value.trim();if(!t){document.getElementById('e').textContent='请输入令牌';return;}localStorage.setItem('pd_token',t);location.reload();}
document.getElementById('t').addEventListener('keydown',function(e){if(e.key==='Enter')go();});
</script></body></html>"""

PAGE = r"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 128 128'%3E%3Crect x='6' y='6' width='116' height='116' rx='28' fill='%232f7cf6'/%3E%3Cpath d='M18 66H36L44 44L56 88L66 58L72 66H110' fill='none' stroke='%23fff' stroke-width='7' stroke-linecap='round' stroke-linejoin='round'/%3E%3Ccircle cx='110' cy='66' r='8' fill='%2334c759'/%3E%3C/svg%3E">
<title>PulseDeck · 设备在线脉搏台</title>
<link rel="manifest" href="/manifest.webmanifest">
<meta name="theme-color" id="themeMeta" content="#2f7cf6">
<link rel="apple-touch-icon" href="/icon-192.png">
<script>try{var _pt=localStorage.getItem('pd_theme');document.documentElement.setAttribute('data-theme',(_pt==='light'||_pt==='dark')?_pt:'system');}catch(e){document.documentElement.setAttribute('data-theme','system');}</script>
<script src="https://cdn.jsdelivr.net/npm/lucide@0.468.0/dist/umd/lucide.min.js"></script>
<style>
:root{color-scheme:light dark;--bg:#f2f2f7;--card:#fff;--ink:#1c1c1e;--sub:#6e6e73;--line:#e3e3e8;
--blue:#007aff;--green:#34c759;--orange:#ff9500;--red:#ff3b30;--green-bg:rgba(52,199,89,.12);--red-bg:rgba(255,59,48,.11);--orange-bg:rgba(255,149,0,.13);--blue-bg:rgba(0,122,255,.10)}
:root[data-theme="light"]{color-scheme:light}
@media(prefers-color-scheme:dark){:root:not([data-theme="light"]){--bg:#181818;--card:#252526;--ink:#f5f5f7;--sub:#9d9d9d;--line:#3c3c3c;--blue:#0a84ff;--green:#30d158;--orange:#ff9f0a;--red:#ff453a;--green-bg:rgba(48,209,88,.15);--red-bg:rgba(255,69,58,.15);--orange-bg:rgba(255,159,10,.15);--blue-bg:rgba(10,132,255,.16)}}
:root[data-theme="dark"]{color-scheme:dark;--bg:#181818;--card:#252526;--ink:#f5f5f7;--sub:#9d9d9d;--line:#3c3c3c;--blue:#0a84ff;--green:#30d158;--orange:#ff9f0a;--red:#ff453a;--green-bg:rgba(48,209,88,.15);--red-bg:rgba(255,69,58,.15);--orange-bg:rgba(255,159,10,.15);--blue-bg:rgba(10,132,255,.16)}
:root[data-theme="system"]{color-scheme:light dark}
*{box-sizing:border-box;scrollbar-width:thin;scrollbar-color:rgba(128,128,128,.42) transparent}
*::-webkit-scrollbar{width:6px;height:6px}
*::-webkit-scrollbar-track{background:transparent}
*::-webkit-scrollbar-thumb{background:rgba(128,128,128,.42);border-radius:3px}
*::-webkit-scrollbar-thumb:hover{background:rgba(128,128,128,.7)}
*::-webkit-scrollbar-button{display:none}
*::-webkit-scrollbar-corner{background:transparent}
html,body{height:100%;height:100dvh}
body{margin:0;background:var(--bg);color:var(--ink);font:14px/1.5 -apple-system,BlinkMacSystemFont,"Segoe UI","PingFang SC","Microsoft YaHei",sans-serif;-webkit-font-smoothing:antialiased;overflow:hidden}
.app{height:100vh;height:100dvh;display:flex;flex-direction:column;padding:18px 24px 10px;max-width:1500px;margin:0 auto}
.top{display:flex;align-items:center;gap:12px;flex-shrink:0;margin-bottom:12px}
h1{font-size:24px;font-weight:700;letter-spacing:-.02em;margin:0}
.brand{display:flex;align-items:center;gap:9px;white-space:nowrap;flex-shrink:0}
.brand img{width:30px;height:30px;border-radius:8px;flex-shrink:0}
.top-actions{display:flex;align-items:center;gap:12px;flex-shrink:0}
.brand h1{margin:0}.brand .tag{font-size:13px;color:var(--sub);margin-left:9px}
.spacer{flex:1}
.stats{display:flex;gap:7px}
.stat{background:var(--card);border-radius:10px;padding:6px 11px;display:flex;align-items:baseline;gap:6px}
.stat .num{font-size:21px;font-weight:700;line-height:1}
.stat .lbl{font-size:12px;color:var(--sub)}
.iconbtn{background:var(--card);border:0;border-radius:9px;width:32px;height:32px;display:flex;align-items:center;justify-content:center;cursor:pointer;color:var(--ink);flex-shrink:0;position:relative}
.iconbtn:hover{opacity:.8}
.theme-switch{display:flex;background:var(--card);border-radius:9px;padding:2px;gap:2px;flex-shrink:0}
.theme-opt{width:28px;height:28px;border:0;border-radius:7px;background:transparent;color:var(--sub);display:flex;align-items:center;justify-content:center;cursor:pointer;position:relative}
.theme-opt:hover{opacity:.75}
.theme-opt.on{background:var(--blue);color:#fff}
.theme-opt svg{width:14px;height:14px;stroke-width:2}
.desc-wrap{position:relative}
.desc-wrap input{padding-right:52px!important}
.desc-count{position:absolute;right:10px;top:50%;transform:translateY(-50%);font-size:10.5px;color:var(--sub);pointer-events:none}
.desc-count.over{color:var(--red);font-weight:700;animation:blink .4s 3}
@keyframes blink{50%{opacity:.25}}
.name-err{font-size:11px;color:var(--red);margin-top:4px;min-height:0}
.created-at{font-size:11px;color:var(--sub);margin-top:4px}
.confirm-modal{max-width:400px}
.login-overlay{z-index:40}
.login-modal{max-width:360px}
.login-modal input{font-size:16px}
.vh{position:absolute!important;width:1px!important;height:1px!important;padding:0!important;margin:-1px!important;overflow:hidden!important;clip:rect(0,0,0,0)!important;white-space:nowrap!important;border:0!important}
.login-modal img{flex-shrink:0}
body.locked .app{pointer-events:none;user-select:none}
body.locked .tip-float,body.locked .popconfirm,body.locked .toast{display:none}
.tip-float{position:fixed;z-index:50;background:var(--ink);color:var(--bg);font-size:11px;white-space:nowrap;padding:5px 9px;border-radius:6px;pointer-events:none;opacity:0;transition:opacity .12s;transform:translateX(-50%);box-shadow:0 4px 16px rgba(0,0,0,.18)}
.tip-float.show{opacity:1}
.iconbtn[data-tip],.mini-btn[data-tip]{position:relative}
.btn{background:var(--blue);color:#fff;border:0;border-radius:9px;padding:8px 13px;font-size:13px;cursor:pointer;font-weight:600;white-space:nowrap;display:inline-flex;align-items:center;gap:6px}
.btn:hover{opacity:.9}.btn.ghost{background:transparent;color:var(--blue)}
.btn.danger{background:var(--red)}
.btn.sm{padding:6px 11px;font-size:12px}
button:focus{outline:none}
button:focus-visible{outline:2px solid var(--blue);outline-offset:2px}
.cards{display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,420px));gap:10px;flex:1;min-height:0;grid-auto-rows:276px;align-content:start;overflow-y:auto;padding-right:2px;justify-content:start;width:100%}
.cards[data-timeline="both"]{grid-auto-rows:312px}
.card{background:var(--card);border-radius:12px;padding:11px 13px;display:flex;flex-direction:column;min-height:0;overflow:hidden}
.card-head{display:flex;justify-content:space-between;align-items:center;gap:6px}
.card-name{font-size:15px;font-weight:700;line-height:1.3;overflow:hidden;text-overflow:ellipsis;white-space:nowrap;cursor:pointer;flex:0 1 auto;min-width:0}
.card-name:hover{opacity:.8}
.timeline{display:flex;height:12px;border-radius:4px;overflow:hidden;background:var(--line);margin-top:8px;flex-shrink:0}
.tl-seg{height:100%;min-width:0;box-shadow:inset -1px 0 0 var(--card)}
.tl-seg:last-child{box-shadow:none}
.tl-seg.up{background:var(--green)}
.tl-seg.down{background:var(--red)}
.tl-seg.unknown{background:var(--line)}
.tl-seg.inferred{background-image:repeating-linear-gradient(135deg,rgba(255,255,255,.34) 0 4px,transparent 4px 8px)}
.tl-seg.tick{flex:0 0 3px}
.tl-legend{display:flex;justify-content:space-between;font-size:9.5px;color:var(--sub);margin-top:3px;opacity:.7}
.badge{font-size:11.5px;font-weight:600;padding:3px 9px;border-radius:999px;white-space:nowrap;flex-shrink:0}
.badge.up{background:var(--green-bg);color:var(--green)}.badge.down{background:var(--red-bg);color:var(--red)}
.badge.new,.badge.late{background:var(--orange-bg);color:var(--orange)}
.tags{display:flex;flex-wrap:nowrap;gap:4px;margin-top:7px;padding-bottom:2px;overflow-x:auto;overflow-y:hidden;line-height:1.5;scrollbar-width:none;-ms-overflow-style:none;overscroll-behavior-x:contain;-webkit-overflow-scrolling:touch}
.tags::-webkit-scrollbar{display:none}
.tags .tag{flex:0 0 auto}
.tags.more-r{-webkit-mask-image:linear-gradient(to right,#000 calc(100% - 26px),transparent);mask-image:linear-gradient(to right,#000 calc(100% - 26px),transparent)}
.tags.more-l{-webkit-mask-image:linear-gradient(to left,#000 calc(100% - 26px),transparent);mask-image:linear-gradient(to left,#000 calc(100% - 26px),transparent)}
.tags.more-l.more-r{-webkit-mask-image:linear-gradient(to right,transparent,#000 26px,#000 calc(100% - 26px),transparent);mask-image:linear-gradient(to right,transparent,#000 26px,#000 calc(100% - 26px),transparent)}
.tag{font-size:10.5px;padding:2px 7px;border-radius:5px;line-height:1.5;background:hsl(var(--h,210) 68% 78%);color:hsl(var(--h,210) 80% 22%);white-space:nowrap}
:root[data-theme="dark"] .tag{background:hsl(var(--h,210) 50% 32%);color:hsl(var(--h,210) 85% 86%)}
@media(prefers-color-scheme:dark){:root:not([data-theme="light"]) .tag{background:hsl(var(--h,210) 50% 32%);color:hsl(var(--h,210) 85% 86%)}}
.meta{font-size:12px;color:var(--sub);margin-top:6px;font-variant-numeric:tabular-nums;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.bars{margin-top:auto;padding-top:5px;min-height:0;overflow:hidden}
.bars-label{font-size:11px;color:var(--sub);margin-bottom:4px;display:flex;align-items:center;justify-content:space-between}
.mini-btn{background:none;border:0;padding:0;cursor:pointer;color:var(--sub);display:flex;align-items:center;position:relative}
.mini-btn:hover{color:var(--ink)}
.mini-btn svg{width:14px;height:14px;stroke-width:2}

.bar{display:flex;align-items:center;gap:6px;font-size:11px;margin:2px 0;font-variant-numeric:tabular-nums;color:var(--sub)}
.bar .dot{width:6px;height:6px;border-radius:50%;flex-shrink:0}
.bar .dot.up{background:var(--green)}
.bar .dot.down{background:var(--red)}
.bar .t{flex:0 0 auto;white-space:nowrap}
.bar .ev{flex:1;overflow:hidden;text-overflow:ellipsis;white-space:nowrap;margin-left:2px}
.bar .d{flex-shrink:0}
.bar.up .ev{color:var(--green)}
.bar.down .ev{color:var(--red)}
.bar .d.ongoing{color:var(--orange)}
.bar.old{opacity:.45}
.bar.old .ev{color:var(--sub)}
.bar.old .dot.up{background:var(--green)}
.bar.old .dot.down{background:var(--red)}
.nohistory{font-size:11px;color:var(--sub);opacity:.65;margin-top:auto}
.card-foot{display:flex;justify-content:flex-end;align-items:center;gap:4px;margin-top:5px;flex-shrink:0}
.card-head .iconbtn{width:28px;height:28px;background:transparent;margin-left:2px}
.card-head .card-fold{margin-left:auto}
.card-head .iconbtn::after{content:'';position:absolute;inset:-6px}
.cards.reorder .card-head .iconbtn:not(.card-fold){display:none}
.card.collapsed{padding:8px 12px;align-self:start;min-height:0}
.card.collapsed .tags,.card.collapsed .timeline,.card.collapsed .tl-legend,.card.collapsed .bars,.card.collapsed .nohistory,.card.collapsed .card-head .iconbtn:not(.card-fold){display:none}
.card-fold i,.card-fold svg.lucide{transition:transform .15s}
.card.collapsed .card-fold i,.card.collapsed .card-fold svg.lucide{transform:rotate(180deg)}
.card.collapsed .card-foot{margin-top:6px}
.seg{display:inline-flex;background:var(--card);border:1px solid var(--line);border-radius:9px;padding:2px;gap:2px;flex-shrink:0}
.seg-opt{border:0;background:transparent;color:var(--sub);font:inherit;font-size:13px;padding:6px 10px;border-radius:7px;cursor:pointer;white-space:nowrap;min-height:32px}
.seg-opt.on{background:var(--blue);color:#fff}
.foot{flex-shrink:0;text-align:center;font-size:11px;color:var(--label-3,var(--sub));opacity:.6;padding:6px 0 2px}
.overlay{position:fixed;inset:0;background:rgba(0,0,0,.4);backdrop-filter:blur(12px);display:flex;align-items:center;justify-content:center;padding:20px;opacity:0;visibility:hidden;transition:opacity .18s,visibility .18s;z-index:10}
.overlay.open{opacity:1;visibility:visible}
.modal{background:var(--card);border-radius:16px;padding:20px 22px;width:100%;max-width:480px;max-height:88vh;overflow:auto;transform:scale(.96);transition:transform .2s cubic-bezier(.2,.8,.2,1)}
.overlay.open .modal{transform:scale(1)}
.modal.login-modal{position:relative;overflow-x:hidden}
.modal h2{font-size:18px;font-weight:700;margin:0 0 3px}
.modal .desc{font-size:13px;color:var(--sub);margin:0 0 12px}
.modal-head{display:flex;align-items:flex-start;justify-content:space-between;gap:12px}
.modal-head>div{min-width:0}
.modal-head .iconbtn{flex-shrink:0;margin:-4px -6px 0 0}
.modal label{display:block;font-size:12px;color:var(--sub);margin:10px 0 4px}
.modal input{width:100%;padding:8px 10px;border:1px solid var(--line);border-radius:8px;background:var(--bg);color:var(--ink);font:inherit;font-size:12.5px;outline:none}
.modal input:focus{border-color:var(--blue);box-shadow:0 0 0 3px var(--blue-bg)}
.set-pane select{padding:7px 9px;border:1px solid var(--line);border-radius:8px;background:var(--bg);color:var(--ink);font:inherit;font-size:12.5px}
.modal textarea{width:100%;padding:8px 10px;border:1px solid var(--line);border-radius:8px;background:var(--bg);color:var(--ink);font:inherit;font-size:12.5px;resize:vertical}
.urlrow input{flex:1;min-width:0}
.modal .actions{display:flex;justify-content:flex-end;gap:8px;margin-top:14px;flex-wrap:wrap}
.urlrow{display:flex;gap:5px;align-items:center;margin-top:4px}
.linkbox{flex:1;background:var(--bg);border:1px solid var(--line);border-radius:8px;padding:8px 10px;font:12px/1.5 ui-monospace,Consolas,monospace;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;user-select:all;cursor:pointer}
.err{color:var(--red);font-size:12.5px;margin-top:8px;min-height:16px}
.tagpicker{display:flex;flex-wrap:wrap;gap:4px;margin-top:4px}
.tagopt{font-size:10.5px;padding:2px 7px;border-radius:5px;line-height:1.5;border:1px solid hsl(var(--h,210) 55% 80%);background:hsl(var(--h,210) 70% 94%);color:hsl(var(--h,210) 65% 28%);cursor:pointer;user-select:none}
:root[data-theme="dark"] .tagopt{border-color:hsl(var(--h,210) 40% 35%);background:hsl(var(--h,210) 40% 20%);color:hsl(var(--h,210) 70% 82%)}
@media(prefers-color-scheme:dark){:root:not([data-theme="light"]) .tagopt{border-color:hsl(var(--h,210) 40% 35%);background:hsl(var(--h,210) 40% 20%);color:hsl(var(--h,210) 70% 82%)}}
.tagopt:hover{border-color:var(--blue)}
.tagopt.disabled{opacity:.35;cursor:not-allowed;pointer-events:none}
.tagopt.on{background:hsl(var(--h,210) 68% 78%);border-color:hsl(var(--h,210) 60% 66%);color:hsl(var(--h,210) 80% 22%)}
:root[data-theme="dark"] .tagopt.on{background:hsl(var(--h,210) 50% 32%);border-color:hsl(var(--h,210) 50% 44%);color:hsl(var(--h,210) 85% 86%)}
@media(prefers-color-scheme:dark){:root:not([data-theme="light"]) .tagopt.on{background:hsl(var(--h,210) 50% 32%);border-color:hsl(var(--h,210) 50% 44%);color:hsl(var(--h,210) 85% 86%)}}
.tagopt.candidate{outline:2px solid var(--blue);outline-offset:1px}
.sel-tag{display:inline-flex;align-items:center;gap:3px;cursor:grab}
.sel-tag:active{cursor:grabbing}
.tag-move{background:none;border:0;color:inherit;opacity:.55;cursor:pointer;padding:0 2px;font-size:12px;line-height:1;font-family:inherit}
.tag-move:hover{opacity:1}
.tag-move:disabled{opacity:.15;cursor:default}
.tag-x{opacity:.75;margin-left:1px}
.tagsearch{position:relative;margin-top:6px}
.tagsearch input{padding-right:118px}
.tag-hint{position:absolute;right:10px;top:50%;transform:translateY(-50%);font-size:11px;color:var(--sub);pointer-events:none;white-space:nowrap;max-width:112px;overflow:hidden;text-overflow:ellipsis}
.danger-icon{color:var(--red)}
.sw{position:relative;display:inline-flex;align-items:center;cursor:pointer}
.sw input{position:absolute;opacity:0;width:0;height:0}
.sw-track{width:38px;height:22px;border-radius:11px;background:var(--line);transition:background .18s;position:relative;display:block}
.sw-thumb{position:absolute;top:2px;left:2px;width:18px;height:18px;border-radius:50%;background:#fff;box-shadow:0 1px 3px rgba(0,0,0,.2);transition:left .18s}
.sw input:checked + .sw-track{background:var(--blue)}
.sw input:checked + .sw-track .sw-thumb{left:18px}
.lhint{font-size:10.5px;color:var(--sub);opacity:.75;font-weight:400;margin-left:6px}
.req{color:var(--red);font-weight:700}
.hist-modal{max-width:620px;padding:0;display:flex;flex-direction:column;max-height:80vh}
.hist-head{padding:16px 20px;border-bottom:1px solid var(--line);display:flex;align-items:center;justify-content:space-between}
.hist-head h2{font-size:16px;font-weight:700;margin:0}
.hist-head .desc{margin:2px 0 0}
.hist-body{display:flex;gap:16px;padding:16px 20px;overflow:auto;min-height:0}
.hist-cal{flex:0 0 auto}
.hist-list{flex:1;min-width:0}
.cal-month{display:flex;align-items:center;justify-content:space-between;font-size:13px;font-weight:600;margin-bottom:6px}
.cal-nav{background:var(--bg);border:0;border-radius:6px;width:24px;height:24px;cursor:pointer;color:var(--ink);display:flex;align-items:center;justify-content:center}
.cal-nav:disabled{opacity:.3;cursor:default}
.cal-grid{display:grid;grid-template-columns:repeat(7,28px);gap:3px}
.cal-dow{font-size:10px;color:var(--sub);text-align:center}
.cal-day{width:28px;height:28px;border:0;background:transparent;color:var(--sub);border-radius:7px;font-size:12px;cursor:default;text-align:center;position:relative}
.cal-day.has{background:var(--blue-bg);color:var(--blue);font-weight:600;cursor:pointer}
.cal-day.has:hover{background:var(--blue);color:#fff}
.cal-day.sel{background:var(--blue)!important;color:#fff!important}
.hist-day-title{font-size:13px;font-weight:600;margin-bottom:8px}
.hist-err{font-size:12px;color:var(--sub);padding:12px 0}
.popconfirm{position:fixed;z-index:30;background:var(--card);border:1px solid var(--line);border-radius:12px;box-shadow:0 8px 28px rgba(0,0,0,.18);padding:14px 16px;width:280px;display:none}
.sort-bar{display:none;align-items:center;gap:8px;margin-bottom:8px;flex-shrink:0}
.sort-chip{background:var(--card);border:1px solid var(--line);border-radius:9px;padding:0 12px;min-height:36px;display:inline-flex;align-items:center;gap:7px;font:inherit;font-size:13px;color:var(--ink);cursor:pointer;flex-shrink:0}
.sort-chip .lbl{color:var(--sub)}
.sort-chip i{width:15px;height:15px}
.sort-bar .hint{font-size:12px;color:var(--sub);flex:1;min-width:0;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.sort-bar .btn{margin-left:auto;flex-shrink:0}
.sortmenu{position:fixed;z-index:31;background:var(--card);border:1px solid var(--line);border-radius:12px;box-shadow:0 8px 28px rgba(0,0,0,.18);padding:6px;min-width:214px;display:none}
.sortmenu.open{display:block}
.sortmenu button{display:flex;align-items:center;gap:8px;width:100%;background:none;border:0;border-radius:8px;padding:8px 10px;min-height:38px;font:inherit;font-size:13.5px;color:var(--ink);cursor:pointer;text-align:left}
.sortmenu button:hover{background:var(--bg)}
.sortmenu button .ck{width:15px;height:15px;flex-shrink:0;color:var(--blue);opacity:0}
.sortmenu button[aria-checked="true"] .ck{opacity:1}
.sortmenu button[aria-checked="true"]{font-weight:600}
.sortmenu .sep{height:1px;background:var(--line);margin:5px 4px}
.cards.reorder .card-name{pointer-events:none;cursor:default}
.card-foot .iconbtn[disabled]{opacity:.28;cursor:default}
.popconfirm.open{display:block}
.popconfirm .pc-title{font-size:13.5px;font-weight:700;margin-bottom:4px}
.popconfirm .pc-body{font-size:12px;color:var(--sub);margin-bottom:12px;line-height:1.55}
.popconfirm .pc-actions{display:flex;justify-content:flex-end;gap:6px}
.settings-modal{max-width:760px;padding:0;display:flex;flex-direction:column;height:min(560px,86vh)}
.set-head{padding:18px 20px 14px;border-bottom:1px solid var(--line);display:flex;align-items:center}
.set-head h2{font-size:18px;font-weight:700;margin:0}
.set-head .iconbtn{margin-left:auto;flex-shrink:0}
.set-body{display:flex;flex:1;min-height:0}
.set-nav{width:150px;flex-shrink:0;border-right:1px solid var(--line);padding:12px 10px;overflow:auto}
.set-nav-item{display:flex;align-items:center;gap:9px;padding:10px 11px;border:0;background:transparent;width:100%;text-align:left;border-radius:8px;cursor:pointer;font:inherit;font-size:13px;color:var(--sub);margin-bottom:2px}
.set-nav-item:hover{background:var(--bg)}
.set-nav-item.active{background:var(--blue);color:#fff;font-weight:600}
.set-pane{flex:1;padding:20px 24px;overflow:auto;min-width:0}
.set-pane h3{font-size:17px;font-weight:700;margin:0 0 4px}
.set-pane .hint{font-size:13px;color:var(--label-3,var(--sub));opacity:.85;margin:0 0 18px}
.set-row{display:flex;justify-content:space-between;align-items:center;gap:16px;padding:12px 0;border-bottom:1px solid var(--line)}
.set-row .k{font-size:14px;font-weight:600}
.set-row .d{font-size:12px;color:var(--sub);margin-top:2px}
.set-row input{max-width:230px}
.tok-mask{font-size:15px;letter-spacing:2px;color:var(--sub);user-select:none;white-space:nowrap;flex-shrink:0}
.path-val{font:11px ui-monospace,Consolas,monospace;color:var(--sub);white-space:nowrap;min-width:0;max-width:100%;overflow-x:auto;overflow-y:hidden;scrollbar-width:none;-ms-overflow-style:none;-webkit-overflow-scrolling:touch}
.path-val::-webkit-scrollbar{display:none}
.set-group{border:1px solid var(--line);border-radius:12px;padding:12px 16px;margin-bottom:14px}
.set-group .sg-title{font-size:12px;font-weight:700;color:var(--sub);margin-bottom:4px}
.set-group .set-row:last-child{border-bottom:0}
.repo-link{display:inline-flex;align-items:center;justify-content:center;width:36px;height:36px;border-radius:9px;background:var(--bg);color:var(--ink);position:relative;margin-top:16px}
.repo-link:hover{opacity:.75}
.repo-link svg{width:20px;height:20px}
.set-actions{display:flex;justify-content:flex-end;gap:8px;margin-top:18px}
.about-card{background:var(--bg);border-radius:12px;padding:18px}
.about-head{display:flex;align-items:center;gap:12px;margin-bottom:14px}
.about-logo{font-size:20px;font-weight:700;letter-spacing:-.02em}
.about-ver{font-size:12px;color:var(--sub);margin-top:2px}
.about-text{font-size:13px;color:var(--sub);line-height:1.7;margin:0 0 14px}
.about-grid{display:grid;grid-template-columns:1fr 1fr;gap:10px}
.about-kv{background:var(--card);border-radius:10px;padding:10px 12px}
.about-kv .ak{font-size:10.5px;color:var(--sub);margin-bottom:2px}
.about-kv .av{font-size:12.5px;font-weight:600}
.about-logo{font-size:22px;font-weight:700;letter-spacing:-.02em;margin:0}
.about-ver{font-size:13px;color:var(--label-3,var(--sub));font-weight:400;opacity:.8}
.about-card p{font-size:13px;color:var(--sub);margin:6px 0;line-height:1.7}
.about-card .spec{font:12px/1.9 ui-monospace,Consolas,monospace;margin-top:14px;padding-top:12px;border-top:1px solid var(--line)}
.toast{position:fixed;bottom:20px;left:50%;transform:translateX(-50%);background:var(--ink);color:var(--bg);padding:9px 16px;border-radius:9px;font-size:13px;opacity:0;transition:opacity .2s;pointer-events:none;z-index:20}
.toast.show{opacity:1}
svg.lucide{width:15px;height:15px;stroke-width:2}
@media(max-width:640px){
  html,body{height:auto;min-height:100dvh;overflow:visible}
  body{overflow-y:auto;-webkit-text-size-adjust:100%}
  .app{height:auto;min-height:100dvh;padding:12px 12px calc(12px + env(safe-area-inset-bottom))}
  .top{flex-wrap:wrap;gap:5px;row-gap:8px;margin-bottom:10px}
  .top>.spacer{display:none}
  .brand{flex-shrink:0;gap:6px;min-width:0}
  .brand h1{font-size:15px;white-space:nowrap;overflow:visible}
  .brand img{width:26px;height:26px}
  .stats{display:none}
  .btn-label{display:none}
  .btn{min-height:38px}
  .top-actions{gap:5px;margin-left:auto}
  .top-actions>.btn{padding:0;width:38px;height:38px;min-height:38px;justify-content:center}
  .iconbtn{width:38px;height:38px}
  .theme-opt{width:30px;height:30px}
  .cards,.cards[data-timeline="both"]{grid-template-columns:1fr;grid-auto-rows:max-content;gap:10px;overflow:visible;flex:none;min-height:0;padding-right:0}
  .card{padding:12px 14px;overflow:hidden}
  .bars{overflow:hidden}
  .bar.e2{display:none}
  .timeline{height:14px;position:relative;overflow:clip;overflow-clip-margin:12px}
  .timeline::before{content:'';position:absolute;left:0;right:0;top:-10px;bottom:-10px}
  .tl-seg[data-tip-tap]{cursor:pointer}
  .tags{gap:3px;margin-top:5px}
  .tag{font-size:9.5px;padding:1px 5px}
  .overlay{padding:10px;align-items:center}
  .modal{padding:16px;max-height:min(560px,90vh);max-height:min(560px,90dvh);font-size:15px}
  .modal input,.modal textarea,.set-pane select,.set-pane input{font-size:16px}
  .modal .actions{gap:8px}
  .settings-modal{height:min(560px,90vh);height:min(560px,90dvh)}
  .set-body{flex-direction:column}
  .set-nav{width:100%;display:flex;gap:4px;padding:8px;overflow-x:auto;border-right:0;border-bottom:1px solid var(--line);flex-shrink:0}
  .set-nav-item{width:auto;flex:1 0 auto;justify-content:center;white-space:nowrap;padding:9px 8px;min-height:40px;margin-bottom:0;gap:6px;font-size:13px}
  .set-pane{padding:14px 16px}
  .set-row{flex-wrap:wrap;gap:8px}
  .set-row>input:not([type=checkbox]):not([type=number]){max-width:none;width:100%;flex-basis:100%}
  .set-row>input[type=number]{max-width:120px}
  .hist-modal{max-height:min(560px,90vh);max-height:min(560px,90dvh)}
  .hist-body{flex-direction:column;gap:12px;padding:12px 16px}
  .hist-cal{width:100%;display:flex;flex-direction:column;align-items:center}
  .cal-month{width:100%;max-width:336px;margin-bottom:8px}
  .cal-nav{width:40px;height:40px;border-radius:9px;font-size:16px}
  .cal-grid{grid-template-columns:repeat(7,1fr);max-width:336px;width:100%}
  .cal-day{width:auto;height:40px}
  .hist-list{width:100%}
  .about-grid{grid-template-columns:1fr}
  .tag-move{width:26px;height:26px;font-size:14px;padding:0}
  .popconfirm{width:min(280px,calc(100vw - 24px))}
  .refresh-top{display:none}
  .top .theme-switch{display:none}
  .set-row .seg{width:100%;flex-basis:100%}
  .seg-opt{flex:1}
  .sort-top{display:inline-flex}
  .sort-bar{display:none}
  .sort-bar.reorder{display:flex}
  .sort-bar.reorder .sort-chip{display:none}
  .sort-bar .hint{flex:1}
  .sort-chip{min-height:38px}
  .sortmenu{min-width:0;width:min(260px,calc(100vw - 24px))}
  .toast{bottom:calc(16px + env(safe-area-inset-bottom));max-width:calc(100vw - 24px);text-align:center}
}
@media(max-width:360px){
  .top{gap:4px}
  .brand h1{font-size:14px}
  .brand img{width:24px;height:24px}
  .top-actions{gap:4px}
  .iconbtn,.top-actions>.btn{width:36px;height:36px;min-height:36px}
  .theme-opt{width:28px;height:28px}
  .set-row>.btn{margin-left:auto}
  .set-nav-item{font-size:12px;padding:9px 6px;gap:4px}
}
@media(min-width:641px) and (max-height:480px){
  .app{max-width:none;padding:10px 16px 4px}
  .top{margin-bottom:8px}
  h1{font-size:20px}
  .brand img{width:26px;height:26px}
  .cards,.cards[data-timeline="both"]{grid-template-columns:repeat(auto-fill,minmax(280px,1fr));grid-auto-rows:max-content;gap:8px}
  .card{padding:9px 12px}
  .tags{margin-top:4px;gap:3px}
  .tag{font-size:10px;padding:1px 6px}
  .timeline{height:8px;margin-top:5px}
  .tl-legend{font-size:9px;margin-top:2px}
  .bars{padding-top:3px}
  .bar{font-size:10.5px;margin:1px 0}
  .bar.e3{display:none}
  .card-foot{margin-top:3px}
  .iconbtn{width:28px;height:28px}
  .foot{padding:2px 0 0}
  .cal-nav{width:28px;height:28px}
}
@media(max-height:480px){
  .modal{max-height:94vh;max-height:94dvh}
  .settings-modal{height:94vh;height:94dvh}
  .hist-modal{max-height:94vh;max-height:94dvh}
}
@media(min-width:641px){
  .sort-bar.reorder{display:flex}
}
@media(min-width:641px) and (min-height:481px){
  .cards,.cards[data-timeline="both"]{grid-auto-rows:max-content}
  .cards .card{min-height:276px}
  .cards[data-timeline="both"] .card{min-height:312px}
  .cards .card.collapsed{min-height:0}
}
@media(prefers-reduced-motion:reduce){*{transition:none!important}}
</style>
</head>
<body>
<div class="app">
  <div class="top">
    <div class="brand"><img src="/icon.svg" alt=""><h1>PulseDeck</h1></div>
    <span class="spacer"></span>
    <div class="stats" id="stats" role="status" aria-live="polite" aria-label="设备统计"></div>
    <div class="top-actions">
    <div class="theme-switch" role="group" aria-label="主题颜色">
    <button class="theme-opt" data-theme-opt="system" onclick="setTheme('system')" data-tip="跟随系统" aria-label="跟随系统"><i data-lucide="monitor"></i></button>
    <button class="theme-opt" data-theme-opt="light" onclick="setTheme('light')" data-tip="浅色" aria-label="浅色"><i data-lucide="sun"></i></button>
    <button class="theme-opt" data-theme-opt="dark" onclick="setTheme('dark')" data-tip="深色" aria-label="深色"><i data-lucide="moon"></i></button>
  </div>
    <button class="iconbtn sort-top" id="sortTopBtn" onclick="openSortMenu(this)" data-tip="排序方式" aria-label="排序方式" aria-haspopup="menu"><i data-lucide="arrow-up-down"></i></button>
    <button class="iconbtn refresh-top" onclick="manualCheck()" data-tip="立即检查" aria-label="立即检查"><i data-lucide="refresh-cw"></i></button>
    <button class="iconbtn" onclick="openSettings()" data-tip="设置" aria-label="设置" aria-haspopup="dialog"><i data-lucide="settings"></i></button>
    <button class="btn" onclick="openAdd()" aria-haspopup="dialog" aria-label="新增设备"><i data-lucide="plus" aria-hidden="true"></i><span class="btn-label">新增设备</span></button>
    </div>
  </div>
  <div class="sort-bar" id="sortBar">
    <button class="sort-chip" id="sortChip" onclick="openSortMenu(this)" aria-haspopup="menu" aria-label="排序方式"><i data-lucide="arrow-up-down" aria-hidden="true"></i><span class="lbl">排序</span><span id="sortLabel">默认</span></button>
    <span class="hint" id="sortHint"></span>
    <button class="btn sm" id="sortDone" onclick="exitReorder()" style="display:none">完成</button>
  </div>
  <div class="cards" id="cards" role="region" aria-label="设备列表"></div>
  <div class="foot" id="foot"></div>
</div>

<div class="overlay" id="editOverlay" role="presentation"><div class="modal" role="dialog" aria-modal="true" aria-labelledby="editTitle">
  <div class="modal-head"><div><h2 id="editTitle">编辑设备信息</h2><p class="desc" id="editName"></p></div><button class="iconbtn" onclick="closeModal('editOverlay')" data-tip="关闭" aria-label="关闭"><i data-lucide="x"></i></button></div>
  <label for="eName">设备名称</label><input type="text" id="eName" maxlength="60" data-enter="saveSettings(true)" oninput="onNameInput()">
  <div class="name-err" id="eNameErr"></div>
  <div class="created-at" id="eCreated"></div>
  <div id="eRemoteOnly1">
  <label for="eUrl">上报 URL</label>
  <div class="urlrow"><input type="text" id="eUrl" readonly onfocus="this.select()" onclick="this.select()"><button class="iconbtn" onclick="copyText(document.getElementById('eUrl').value)" data-tip="复制" aria-label="复制"><i data-lucide="copy"></i></button><button class="iconbtn" onclick="resetUrl()" data-tip="重设" aria-label="重设"><i data-lucide="refresh-cw"></i></button></div>
  </div>
  <label for="eDesc">设备描述</label>
  <div class="desc-wrap"><input type="text" id="eDesc" maxlength="100" placeholder="例如：办公室文件服务器" data-enter="saveSettings(true)" oninput="onDescInput()"><span class="desc-count" id="eDescCount">0/100</span></div>
  <div id="eRemoteOnly2">
  <label for="ePeriod">Period（秒）<span class="lhint">期望心跳间隔，超过这个时间未收到上报开始计时</span></label><input type="number" id="ePeriod" min="10" data-enter="saveSettings(true)">
  <label for="eGrace">Grace（秒）<span class="lhint">宽限期，迟到的容忍时间，超过 Period + Grace 判离线</span></label><input type="number" id="eGrace" min="0" data-enter="saveSettings(true)">
  </div>
  <label id="eTagsLabel">标签（最多打 10 个）<span class="lhint">可拖动或用 ‹ › 排序，卡片按此顺序显示</span></label>
  <div class="tagpicker" id="eTagsSel" style="margin-bottom:6px;padding-bottom:6px;border-bottom:1px solid var(--line)"></div>
  <div class="tagsearch"><input type="text" id="eTagSearch" placeholder="输入文字检索标签，按 Tab 填充" oninput="onTagSearch()" onkeydown="onTagSearchKey(event)" autocomplete="off" spellcheck="false"><span class="tag-hint" id="eTagHint" aria-live="polite"></span></div>
  <div class="tagpicker" id="eTags"></div>
  <div class="err" id="eErr"></div>
  <div class="actions">
    <button class="iconbtn" id="eHistBtn" onclick="openHistoryFromEdit()" data-tip="查看全部动态" aria-label="查看全部动态"><i data-lucide="calendar-clock"></i></button>
    <button class="iconbtn danger-icon" id="eDeleteBtn" onclick="askDelete(this)" data-tip="删除设备" aria-label="删除设备"><i data-lucide="trash-2"></i></button>
    <button class="btn ghost sm" id="eHideBtn" onclick="hideLocal()" style="display:none"><i data-lucide="eye-off"></i>隐藏服务端</button>
    <span style="flex:1"></span>
    <button class="btn" onclick="saveSettings()">保存并关闭</button>
  </div>
</div></div>

<div class="overlay" id="addOverlay" role="presentation"><div class="modal" role="dialog" aria-modal="true" aria-labelledby="addTitle">
  <div class="modal-head"><div><h2 id="addTitle">新增设备</h2><p class="desc">只需填一个名字，其余自动生成。</p></div><button class="iconbtn" onclick="closeModal('addOverlay')" data-tip="关闭" aria-label="关闭"><i data-lucide="x"></i></button></div>
  <label for="aName">设备名称 <span class="req">*</span></label><input type="text" id="aName" placeholder="英文字母、数字、连字符，如 Study-NAS" data-enter="addDevice()">
  <label for="aPeriod">Period（秒）<span class="lhint">默认 300（5 分钟）</span></label><input type="number" id="aPeriod" value="300" min="10" data-enter="addDevice()">
  <label for="aGrace">Grace（秒）<span class="lhint">默认 120（2 分钟）</span></label><input type="number" id="aGrace" value="120" min="0" data-enter="addDevice()">
  <div class="err" id="aErr"></div>
  <div id="aResult" style="display:none">
    <label>上报 URL</label>
    <div class="urlrow"><input type="text" id="aUrl" readonly onfocus="this.select()" onclick="this.select()"><button class="iconbtn" onclick="copyText(document.getElementById('aUrl').value)" data-tip="复制" aria-label="复制"><i data-lucide="copy"></i></button></div>
  </div>
  <div class="actions"><button class="btn ghost" onclick="closeModal('addOverlay')">关闭</button><button class="btn" id="aSubmit" onclick="addDevice()">创建</button></div>
</div></div>

<div class="overlay" id="histOverlay" role="presentation"><div class="modal hist-modal" role="dialog" aria-modal="true" aria-labelledby="histName">
  <div class="hist-head"><div><h2 id="histName"></h2><p class="desc">全部动态，按日期查看</p></div><button class="iconbtn" onclick="closeModal('histOverlay')" data-tip="关闭" aria-label="关闭"><i data-lucide="x"></i></button></div>
  <div class="hist-body">
    <div class="hist-cal" id="histCal"></div>
    <div class="hist-list" id="histList"></div>
  </div>
</div></div>

<div class="popconfirm" id="delConfirm" role="alertdialog" aria-labelledby="delConfirmTitle" aria-describedby="dName">
  <div class="pc-title" id="delConfirmTitle">删除设备</div>
  <div class="pc-body" id="dName"></div>
  <div class="pc-actions"><button class="btn ghost sm" onclick="closeConfirm()">取消</button><button class="btn danger sm" onclick="doDelete()">确认删除</button></div>
</div>

<div class="overlay" id="setOverlay" role="presentation"><div class="modal settings-modal" role="dialog" aria-modal="true" aria-labelledby="setTitle">
  <div class="set-head"><h2 id="setTitle">设置</h2><span class="spacer"></span><button class="iconbtn" onclick="closeSettings()" data-tip="关闭" aria-label="关闭"><i data-lucide="x"></i></button></div>
  <div class="set-body">
    <div class="set-nav" role="tablist" aria-label="设置分类">
      <button class="set-nav-item active" role="tab" aria-selected="true" data-sec="general" onclick="switchSec('general')"><i data-lucide="sliders-horizontal" aria-hidden="true"></i>常规</button>
      <button class="set-nav-item" role="tab" aria-selected="false" data-sec="notify" onclick="switchSec('notify')"><i data-lucide="bell" aria-hidden="true"></i>通知</button>
      <button class="set-nav-item" role="tab" aria-selected="false" data-sec="data" onclick="switchSec('data')"><i data-lucide="database" aria-hidden="true"></i>数据</button>
      <button class="set-nav-item" role="tab" aria-selected="false" data-sec="security" onclick="switchSec('security')"><i data-lucide="shield" aria-hidden="true"></i>安全</button>
      <button class="set-nav-item" role="tab" aria-selected="false" data-sec="about" onclick="switchSec('about')"><i data-lucide="info" aria-hidden="true"></i>关于</button>
    </div>
    <div class="set-pane" id="setPane" role="tabpanel" aria-live="polite"></div>
  </div>
</div></div>

<div class="overlay" id="confirmOverlay"><div class="modal confirm-modal" role="alertdialog" aria-modal="true" aria-labelledby="cfTitle" aria-describedby="cfBody">
  <h2 id="cfTitle">确认操作</h2><p class="desc" id="cfBody"></p>
  <div class="actions"><button class="btn ghost" id="cfCancel" onclick="closeConfirmDialog(false)">取消</button><button class="btn" id="cfOk" onclick="closeConfirmDialog(true)">确定</button></div>
</div></div>

<div class="overlay login-overlay" id="loginOverlay"><div class="modal login-modal" role="dialog" aria-modal="true" aria-labelledby="loginTitle">
  <img src="/icon.svg" alt="" style="width:44px;height:44px;border-radius:10px;margin-bottom:12px">
  <h2 id="loginTitle">PulseDeck</h2><p class="desc">设备在线脉搏台 · 请输入访问令牌</p>
  <form onsubmit="doLogin();return false">
    <input type="text" name="username" autocomplete="username" value="PulseDeck" tabindex="-1" aria-hidden="true" class="vh">
    <input type="password" id="loginToken" name="current-password" placeholder="访问令牌" autocomplete="current-password">
    <div class="err" id="loginErr"></div>
    <div class="actions"><button class="btn" type="submit">进入</button></div>
  </form>
</div></div>

<div class="sortmenu" id="sortMenu" role="menu" aria-label="排序方式">
  <button type="button" role="menuitemradio" data-mode="default" onclick="setSortMode('default')"><i data-lucide="check" class="ck" aria-hidden="true"></i><span>默认（服务端优先）</span></button>
  <button type="button" role="menuitemradio" data-mode="status" onclick="setSortMode('status')"><i data-lucide="check" class="ck" aria-hidden="true"></i><span>状态优先（异常在前）</span></button>
  <button type="button" role="menuitemradio" data-mode="name" onclick="setSortMode('name')"><i data-lucide="check" class="ck" aria-hidden="true"></i><span>名称 A→Z</span></button>
  <button type="button" role="menuitemradio" data-mode="nameDesc" onclick="setSortMode('nameDesc')"><i data-lucide="check" class="ck" aria-hidden="true"></i><span>名称 Z→A</span></button>
  <button type="button" role="menuitemradio" data-mode="recent" onclick="setSortMode('recent')"><i data-lucide="check" class="ck" aria-hidden="true"></i><span>最近状态变化</span></button>
  <button type="button" role="menuitemradio" data-mode="added" onclick="setSortMode('added')"><i data-lucide="check" class="ck" aria-hidden="true"></i><span>添加时间（最新在前）</span></button>
  <div class="sep"></div>
  <button type="button" role="menuitemradio" data-mode="custom" onclick="setSortMode('custom',true)"><i data-lucide="check" class="ck" aria-hidden="true"></i><span>自定义顺序</span></button>
  <button type="button" id="sortAdjust" onclick="enterReorder()"><i data-lucide="move" class="ck" aria-hidden="true"></i><span>调整顺序…</span></button>
</div>
<div class="tip-float" id="tipFloat" role="tooltip"></div>
<div class="toast" id="toast" role="status" aria-live="polite"></div>
<script>
const $=s=>document.querySelector(s);
let AUTH=localStorage.getItem('pd_token')||'';
let DATA=null, EDIT_TOKEN='', CFG=null, SEL_TAGS=[];
function api(path,opt){
  opt=opt||{};
  opt.headers=Object.assign({},opt.headers||{});
  if(AUTH)opt.headers['X-AUTH-TOKEN']=AUTH;
  return fetch(path,opt);
}
function fmtDur(sec){if(sec==null)return'进行中';sec=Math.round(sec);if(sec<60)return sec+'s';if(sec<3600)return Math.floor(sec/60)+'m';if(sec<86400)return Math.floor(sec/3600)+'h'+Math.floor(sec%3600/60)+'m';return Math.floor(sec/86400)+'d'+Math.floor(sec%86400/3600)+'h';}
function fmtDurFull(sec){
  if(sec==null)return'进行中';
  sec=Math.max(0,Math.floor(sec));
  var d=Math.floor(sec/86400),h=Math.floor(sec%86400/3600),m=Math.floor(sec%3600/60),s=sec%60;
  var ss=String(s).padStart(2,'0')+'秒';
  if(d)return d+'天'+h+'小时'+m+'分'+ss;
  if(h)return h+'小时'+m+'分'+ss;
  if(m)return m+'分'+ss;
  return s+'秒';
}
function fmtTime(ts){var d=new Date(ts*1000);var now=new Date();var y=d.getFullYear();var m=(d.getMonth()+1)+'月'+d.getDate()+'日';var hm=String(d.getHours()).padStart(2,'0')+':'+String(d.getMinutes()).padStart(2,'0');var yp='';if(y<now.getFullYear()){yp=(now.getFullYear()-y===1)?'去年':y+'年';}return yp+m+' '+hm;}
function fmtStamp(ts){var d=new Date(ts*1000);return String(d.getMonth()+1).padStart(2,'0')+'/'+String(d.getDate()).padStart(2,'0')+' '+String(d.getHours()).padStart(2,'0')+':'+String(d.getMinutes()).padStart(2,'0');}
function toast(m){var t=$('#toast');t.textContent=m;t.classList.add('show');setTimeout(function(){t.classList.remove('show');},1800);}
var _confirmResolve=null;
function askConfirm(title,body,okText,opts){
  opts=opts||{};
  return new Promise(function(resolve){
    _confirmResolve=resolve;
    $('#cfTitle').textContent=title;
    $('#cfBody').textContent=body;
    $('#cfOk').textContent=okText||'确定';
    $('#cfOk').className='btn'+(opts.danger?' danger':'');
    $('#cfCancel').textContent=opts.cancelText||'取消';
    openModal('confirmOverlay');
  });
}
function closeConfirmDialog(ok){
  var r=_confirmResolve;_confirmResolve=null;
  closeModal('confirmOverlay');
  if(r)r(ok);
}
function hideTip(){
  var t=$('#tipFloat'); if(t)t.classList.remove('show');
}
function showTip(el){
  var tip=$('#tipFloat');if(!tip||!el)return;
  var openOverlay=document.querySelector('.overlay.open');
  if(openOverlay&&!openOverlay.contains(el))return;
  tip.textContent=el.getAttribute('data-tip');
  tip.classList.add('show');
  var r=el.getBoundingClientRect();
  var w=tip.offsetWidth,h=tip.offsetHeight;
  var left=Math.max(8,Math.min(r.left+r.width/2, window.innerWidth-w/2-8));
  var top=r.bottom+8;
  if(top+h>window.innerHeight-8) top=r.top-h-8;
  tip.style.left=left+'px'; tip.style.top=top+'px';
}
var TOUCH_UI=window.matchMedia&&window.matchMedia('(hover: none)').matches;
function initTips(){
  if(TOUCH_UI){
    document.addEventListener('click',function(e){
      var tip=$('#tipFloat');
      var tap=e.target.closest&&e.target.closest('[data-tip-tap]');
      var tl=e.target.closest&&e.target.closest('.timeline');
      if(tl&&(!tap||tap.getBoundingClientRect().width<12)){
        var segs=[].slice.call(tl.querySelectorAll('.tl-seg')),best=null,bd=1e9;
        segs.forEach(function(s){var r=s.getBoundingClientRect();var d=Math.abs((r.left+r.right)/2-e.clientX);if(d<bd){bd=d;best=s;}});
        if(best)tap=best;
      }
      if(tap){
        e.preventDefault();e.stopPropagation();
        if(tip.classList.contains('show')&&tip.dataset.for===tap.getAttribute('data-tip')){hideTip();tip.dataset.for='';return;}
        tip.dataset.for=tap.getAttribute('data-tip');showTip(tap);return;
      }
      if(tip.classList.contains('show')){hideTip();tip.dataset.for='';}
    },true);
  }else{
    document.addEventListener('pointerover',function(e){
      var el=e.target.closest&&e.target.closest('[data-tip]');
      if(el)showTip(el);
    });
    document.addEventListener('pointerout',function(e){
      var el=e.target.closest&&e.target.closest('[data-tip]');
      if(el)hideTip();
    });
  }
  window.addEventListener('scroll',function(){hideTip();},true);
}
function icons(){if(window.lucide)lucide.createIcons();}
function hashHue(t){var h=0;for(var i=0;i<t.length;i++)h=(h*31+t.charCodeAt(i))>>>0;return h%360;}
function tagStyle(t){return '--h:'+hashHue(t);}
function baseUrl(){return (CFG&&CFG.base_url)?CFG.base_url.replace(/\/$/,''):location.origin;}
function reportUrl(d){return baseUrl()+'/ping/'+encodeURIComponent(d.name)+'/'+d.token;}
function copyText(t){if(navigator.clipboard){navigator.clipboard.writeText(t).then(function(){toast('已复制');},function(){fallbackCopy(t);});}else fallbackCopy(t);}
function fallbackCopy(t){var a=document.createElement('textarea');a.value=t;document.body.appendChild(a);a.select();try{document.execCommand('copy');toast('已复制');}catch(e){toast('复制失败，请手动选择');}document.body.removeChild(a);}
function tokMask(){var n=(AUTH||'').length;return new Array(Math.max(12,Math.min(20,n||12))+1).join('•');}
function renderTimeline(evs,span,label,nowKind,base){
  var now=Date.now()/1000, start=now-span;
  var bts=(base&&base.ts&&base.ts<=now)?base.ts:null, bkind=(base&&base.kind)?base.kind:null;
  var all=(evs||[]);
  if(bts!==null)all=all.filter(function(e){return e.ts>=bts;});
  var points=all.filter(function(e){return e.ts>=start&&e.ts<=now;});
  var beforeEv=all.filter(function(e){return e.ts<start;}).slice(-1)[0];
  var segs=[], cur=beforeEv?beforeEv.kind:null, t0=start, anchorTs=beforeEv?beforeEv.ts:-1;
  if(bts!==null&&bts<start&&bts>anchorTs){cur=bkind;anchorTs=bts;}
  if(bts!==null&&bts>=start){
    if(bts>t0)segs.push({s:t0,e:bts,k:null});
    cur=bkind; t0=bts;
  }
  points.forEach(function(e){
    segs.push({s:t0,e:e.ts,k:cur});
    cur=e.kind; t0=e.ts;
  });
  if(t0<now)segs.push({s:t0,e:now,k:cur});
  if(!segs.length)segs.push({s:start,e:now,k:null});
  return '<div class="timeline">'+segs.map(function(g){
    var dur=Math.max(0,g.e-g.s);
    var k=g.k, inferred=false, tick=(k&&dur<1);
    if(k===null&&nowKind&&g.e>=now-1){k=nowKind;inferred=true;}
    var tip=fmtStamp(g.s)+' - '+fmtStamp(g.e)+(inferred?'（无历史记录，按当前状态显示）':'')+(tick?'（瞬时）':'');
    return '<span class="tl-seg '+(k||'unknown')+(inferred?' inferred':'')+(tick?' tick':'')+'" style="'+(tick?'flex:0 0 3px':'flex:'+dur.toFixed(3)+' 1 0')+'" data-tip="'+tip+'" data-tip-tap="1"></span>';
  }).join('')+'</div><div class="tl-legend"><span>'+label+'前</span><span>现在</span></div>';
}
function cardTimelines(d,allEvs){
  var mode=timelineMode();
  var st=statusOf(d);
  var cur=(st==='up')?'up':(st==='new'?null:'down');
  return(mode!=='1h'?renderTimeline(allEvs,86400,'24小时',cur,d.baseline):'')+(mode!=='24h'?renderTimeline(allEvs,3600,'1小时',cur,d.baseline):'');
}
function statusOf(d){if(d.status==='down')return'down';if(d.age_seconds==null)return'new';if(d.age_seconds>d.period+d.grace)return'late';return'up';}
function render(){
  if(!DATA)return;
  var cards=$('#cards');
  if(cards){cards.setAttribute('data-timeline',timelineMode());cards.classList.toggle('reorder',REORDER);}
  var keepTags={};
  document.querySelectorAll('#cards .tags').forEach(function(el){var tk=el.getAttribute('data-token');if(tk&&el.scrollLeft)keepTags[tk]=el.scrollLeft;});
  var devs=sortedDevices(DATA.devices).filter(function(d){return !d.hidden;});
  var up=devs.filter(function(d){return statusOf(d)==='up';}).length;
  var down=devs.filter(function(d){return['down','late'].indexOf(statusOf(d))>=0;}).length;
  $('#stats').innerHTML='<div class="stat"><span class="num" style="color:var(--blue)">'+devs.length+'</span><span class="lbl">设备</span></div><div class="stat"><span class="num" style="color:var(--green)">'+up+'</span><span class="lbl">在线</span></div><div class="stat"><span class="num" style="color:var(--red)">'+down+'</span><span class="lbl">离线</span></div>';
  var v=(CFG&&CFG.version)?CFG.version:'?';
  $('#foot').innerHTML='© 2026 PulseDeck · v'+v;
  $('#cards').innerHTML=devs.map(function(d,i){
    var st=statusOf(d);var allEvs=d.events||[];var evs=allEvs.slice(-5).reverse();
    var tags=(d.tags||[]).map(function(t){return '<span class="tag" style="'+tagStyle(t)+'">'+t+'</span>';}).join('');
    var bars='<div class="nohistory">暂无动态</div>';
    if(evs.length){
      bars='<div class="bars">'+evs.map(function(e,i){
        var isUp=(e.kind==='up'); var old=(i>0);
        var durTxt = fmtDurFull(e.duration!=null ? e.duration : Date.now()/1000-e.ts);
        var cls='bar '+(isUp?'up':'down')+(old?' old':'')+(i>=2?' e2':'')+(i>=3?' e3':'');
        var dcls='d'+(e.duration==null?' ongoing tick':'');
        var attr=e.duration==null?' data-ts="'+e.ts+'"':'';
        return'<div class="'+cls+'" aria-label="'+fmtTime(e.ts)+' '+(isUp?'上线':'离线')+' '+durTxt+'"><span class="dot '+(isUp?'up':'down')+'" aria-hidden="true"></span><span class="t">'+fmtTime(e.ts)+'</span><span class="ev">'+(isUp?'上线':'离线')+'</span><span class="'+dcls+'"'+attr+'>'+durTxt+'</span></div>';
      }).join('')+'</div>';
    }else if(d.baseline&&d.baseline.ts){
      var bUp=d.baseline.kind==='up', bDur=fmtDurFull(Date.now()/1000-d.baseline.ts);
      bars='<div class="bars"><div class="bar '+(bUp?'up':'down')+'" aria-label="'+fmtTime(d.baseline.ts)+' '+(bUp?'上线':'离线')+' '+bDur+'"><span class="dot '+(bUp?'up':'down')+'" aria-hidden="true"></span><span class="t">'+fmtTime(d.baseline.ts)+'</span><span class="ev">'+(bUp?'上线':'离线')+'</span><span class="d ongoing tick" data-ts="'+d.baseline.ts+'">'+bDur+'</span></div></div>';
    }
    var stText=(d.is_local?'服务端':(st==='up'?'在线':st==='down'?'离线':st==='late'?'迟到':'未上报'));
    var stDesc=(d.is_local?'服务运行中':(st==='up'?'设备在线':st==='down'?'设备离线':st==='late'?'心跳迟到':'尚未上报'));
    var folded=isFolded(d.token);
    return'<article class="card'+(folded?' collapsed':'')+'" role="article" aria-label="设备 '+d.name+'，状态 '+stDesc+'"><div class="card-head"><span class="card-name" data-tip="编辑设备信息" onclick="openEdit(\''+d.token+'\')" role="button" aria-label="编辑 '+d.name+'">'+d.name+'</span><button class="iconbtn" onclick="openHistory(\''+d.token+'\')" data-tip="查看全部动态" aria-label="查看全部动态 '+d.name+'"><i data-lucide="calendar-clock" aria-hidden="true"></i></button><button class="iconbtn card-fold" onclick="toggleFold(\''+d.token+'\')" data-tip="'+(folded?'展开':'折叠')+'" aria-expanded="'+(folded?'false':'true')+'" aria-label="'+(folded?'展开':'折叠')+' '+d.name+'"><i data-lucide="chevron-up" aria-hidden="true"></i></button><span class="badge '+st+'" aria-label="状态：'+stDesc+'">'+stText+'</span></div><div class="tags" data-token="'+d.token+'">'+tags+'</div>'+cardTimelines(d,allEvs)+bars+cardFoot(d,i,devs.length)+'</article>';
  }).join('');
  icons();
  document.querySelectorAll('#cards .tags').forEach(function(el){var v=keepTags[el.getAttribute('data-token')];if(v)el.scrollLeft=v;});
  updateTagScroll();
  updateSortBar();
}
function updateTagScroll(){
  document.querySelectorAll('.tags').forEach(function(el){
    var over=el.scrollWidth-el.clientWidth>6;
    el.classList.toggle('more-l',over&&el.scrollLeft>1);
    el.classList.toggle('more-r',over&&el.scrollLeft<el.scrollWidth-el.clientWidth-1);
  });
}
document.addEventListener('scroll',function(e){
  var t=e.target;
  if(t&&t.classList&&(t.classList.contains('tags')||t.classList.contains('path-val')))return;
},true);
window.addEventListener('resize',updateTagScroll);
// 鼠标滚轮在标签行上转为横向滚动；到边界时交还给页面
document.addEventListener('wheel',function(e){
  if(e.shiftKey||e.ctrlKey)return;
  var el=e.target&&e.target.closest?e.target.closest('.tags,.path-val'):null;
  if(!el||el.scrollWidth-el.clientWidth<7)return;
  var dy=e.deltaY,dx=e.deltaX;
  if(e.deltaMode===1)dy*=16;else if(e.deltaMode===2)dy*=el.clientWidth;
  if(Math.abs(dy)<=Math.abs(dx))return;
  var before=el.scrollLeft;
  el.scrollLeft=before+dy;
  if(el.scrollLeft!==before)e.preventDefault();
},{passive:false});
var SORT_MODES=['default','status','name','nameDesc','recent','added','custom'];
var SORT_LABEL={default:'默认',status:'状态优先',name:'名称 A→Z',nameDesc:'名称 Z→A',recent:'最近变化',added:'添加时间',custom:'自定义'};
var REORDER=false;
function sortMode(){var m=CFG&&CFG.sort_mode;return SORT_MODES.indexOf(m)>=0?m:'default';}
function lastChangeTs(d){
  var t=0,evs=d.events||[];
  if(evs.length)t=evs[evs.length-1].ts||0;
  if(d.baseline&&d.baseline.ts)t=Math.max(t,d.baseline.ts);
  return t;
}
function byName(a,b){return a.name<b.name?-1:(a.name>b.name?1:0);}
function sortedDevices(list){
  var m=sortMode(),arr=(list||[]).slice();
  if(m==='status'){
    var rank={down:0,late:1,up:2,new:3};
    arr.sort(function(a,b){var ra=rank[statusOf(a)],rb=rank[statusOf(b)];return ra!==rb?ra-rb:byName(a,b);});
  }else if(m==='name'){
    arr.sort(function(a,b){return a.name.localeCompare(b.name,undefined,{numeric:true,sensitivity:'base'});});
  }else if(m==='nameDesc'){
    arr.sort(function(a,b){return b.name.localeCompare(a.name,undefined,{numeric:true,sensitivity:'base'});});
  }else if(m==='recent'){
    arr.sort(function(a,b){var d=lastChangeTs(b)-lastChangeTs(a);return d||byName(a,b);});
  }else if(m==='added'){
    arr.sort(function(a,b){var d=(b.created_at||0)-(a.created_at||0);return d||((b.added_seq||0)-(a.added_seq||0))||byName(a,b);});
  }else if(m==='custom'){
    arr.sort(function(a,b){var d=(a.sort_order||0)-(b.sort_order||0);return d||byName(a,b);});
  }else{
    arr.sort(function(a,b){return (b.is_local?1:0)-(a.is_local?1:0);});
  }
  return arr;
}
function cardFoot(d,i,total){
  if(REORDER){
    return '<div class="card-foot"><button class="iconbtn" onclick="moveDevice(\''+d.token+'\',-1)" data-tip="前移" aria-label="前移 '+d.name+'"'+(i===0?' disabled':'')+'><i data-lucide="chevron-up" aria-hidden="true"></i></button><button class="iconbtn" onclick="moveDevice(\''+d.token+'\',1)" data-tip="后移" aria-label="后移 '+d.name+'"'+(i===total-1?' disabled':'')+'><i data-lucide="chevron-down" aria-hidden="true"></i></button></div>';
  }
  return '';
}
function updateSortBar(){
  var lb=$('#sortLabel');if(lb)lb.textContent=SORT_LABEL[sortMode()];
  var bar=$('#sortBar');if(bar)bar.classList.toggle('reorder',REORDER);
  var hint=$('#sortHint');if(hint)hint.textContent=REORDER?'用箭头调整先后顺序':' ';
  var done=$('#sortDone');if(done)done.style.display=REORDER?'':'none';
}
function closeSortMenu(){var m=$('#sortMenu');if(m)m.classList.remove('open');}
function openSortMenu(btn){
  if(!AUTH){showLogin();return;}
  hideTip();
  var m=$('#sortMenu'),cur=sortMode();
  m.querySelectorAll('button[data-mode]').forEach(function(b){
    b.setAttribute('aria-checked',b.getAttribute('data-mode')===cur?'true':'false');
  });
  $('#sortAdjust').style.display=(cur==='custom')?'':'none';
  m.classList.add('open');
  if(m.querySelector('i[data-lucide]'))icons();
  var r=btn.getBoundingClientRect(),mw=m.offsetWidth,mh=m.offsetHeight;
  var left=Math.max(8,Math.min(r.left,window.innerWidth-mw-8));
  var top=r.bottom+6;
  if(top+mh>window.innerHeight-8)top=Math.max(8,r.top-mh-6);
  m.style.left=left+'px';m.style.top=top+'px';
}
async function setSortMode(mode,enter){
  closeSortMenu();
  if(!AUTH){showLogin();return;}
  if(SORT_MODES.indexOf(mode)<0)return;
  if(mode!==sortMode()){
    try{
      var r=await api('/api/config',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({sort_mode:mode})});
      var j=await r.json();
      if(!j.ok){toast(j.error||'保存失败');return;}
    }catch(e){toast('网络错误');return;}
    if(CFG)CFG.sort_mode=mode;
  }
  REORDER=(mode==='custom'&&!!enter);
  if(DATA)render();
  toast('排序方式：'+SORT_LABEL[mode]);
}
function enterReorder(){
  closeSortMenu();
  if(!AUTH){showLogin();return;}
  if(sortMode()!=='custom'){setSortMode('custom',true);return;}
  REORDER=true;if(DATA)render();
}
function exitReorder(){REORDER=false;if(DATA)render();toast('顺序已保存');}
async function moveDevice(token,dir){
  if(!AUTH||!DATA)return;
  var all=sortedDevices(DATA.devices);
  var vis=all.filter(function(d){return !d.hidden;});
  var i=vis.findIndex(function(d){return d.token===token;}),j=i+dir;
  if(i<0||j<0||j>=vis.length)return;
  var moved=vis.slice(),tmp=moved[i];moved[i]=moved[j];moved[j]=tmp;
  var slots=[];all.forEach(function(d,idx){if(!d.hidden)slots.push(idx);});
  var seq=all.slice();
  slots.forEach(function(slot,k){seq[slot]=moved[k];});
  var tokens=seq.map(function(d){return d.token;});
  seq.forEach(function(d,k){d.sort_order=k;});
  render();
  try{
    var r=await api('/api/reorder',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({tokens:tokens})});
    var j2=await r.json();
    if(!j2.ok)toast(j2.error||'保存失败');
  }catch(e){toast('网络错误');}
}
document.addEventListener('click',function(e){
  var m=$('#sortMenu');
  if(!m||!m.classList.contains('open'))return;
  var path=e.composedPath?e.composedPath():[];
  for(var i=0;i<path.length;i++){
    var el=path[i];
    if(el===m||(el&&(el.id==='sortTopBtn'||el.id==='sortChip')))return;
  }
  if(m.contains(e.target))return;
  closeSortMenu();
});
window.addEventListener('scroll',closeSortMenu,true);
window.addEventListener('resize',closeSortMenu);
function openModal(id){if(!AUTH&&id!=='loginOverlay'){showLogin();return;}hideTip();var el=$('#'+id);el.classList.add('open');icons();if(TOUCH_UI)return;var f=el.querySelector('input:not([readonly]):not([type=hidden]),textarea,select')||el.querySelector('button:not([aria-label="关闭"])');if(f)setTimeout(function(){try{f.focus();}catch(e){}},50);}
function hideModal(id){$('#'+id).classList.remove('open');}
function editDirty(){
  var d=DATA&&DATA.devices?DATA.devices.find(function(x){return x.token===EDIT_TOKEN;}):null;
  if(!d)return false;
  var isLocal=!!d.is_local;
  var p=parseInt($('#ePeriod').value),g=parseInt($('#eGrace').value);
  return $('#eName').value.trim()!==d.name||(!isLocal&&(p!==d.period||g!==d.grace))||
    $('#eDesc').value.trim()!==(d.description||'')||JSON.stringify(SEL_TAGS)!==JSON.stringify(d.tags||[]);
}
async function closeEdit(){
  if(editDirty()){
    if(!await askConfirm('放弃未保存的修改','当前设备信息尚未保存，关闭将丢弃这些修改。如需保留，请返回后点击「保存并关闭」。','放弃修改',{cancelText:'返回编辑',danger:true}))return;
  }
  hideModal('editOverlay');
}
function closeModal(id){
  if(id==='loginOverlay')return;
  if(id==='editOverlay'&&editDirty()){closeEdit();return;}
  if(id==='setOverlay'&&SET_DIRTY){(function(){discardConfirm(function(){SET_DIRTY=false;closeModal('setOverlay');});})();return;}
  $('#'+id).classList.remove('open');
  if(id==='confirmOverlay'&&_confirmResolve){_confirmResolve(false);_confirmResolve=null;}
}
var _downOnOverlay=null;
document.querySelectorAll('.overlay').forEach(function(o){
  o.addEventListener('mousedown',function(e){_downOnOverlay=(e.target===o&&o.id!=='loginOverlay')?o.id:null;});
  o.addEventListener('mouseup',function(e){if(_downOnOverlay===o.id&&e.target===o)closeModal(o.id);_downOnOverlay=null;});
});
document.addEventListener('click',function(e){var pc=$('#delConfirm');if(pc.classList.contains('open')&&!pc.contains(e.target)&&e.target.closest('[onclick*=askDelete]')===null)pc.classList.remove('open');});
document.addEventListener('keydown',function(e){
  if(e.key==='Escape'){
    if(!AUTH)return;
    var sm=$('#sortMenu');
    if(sm&&sm.classList.contains('open')){closeSortMenu();return;}
    var open=document.querySelectorAll('.overlay.open');
    if(open.length){
      var top=open[open.length-1];
      if(top.id==='loginOverlay')return;
      if(top.id==='setOverlay')closeSettings();else closeModal(top.id);
    }
    return;
  }
  var t=e.target;
  if(!t||!t.dataset||!t.dataset.enter)return;
  if(t.tagName==='TEXTAREA'){if(e.key==='Enter'&&(e.ctrlKey||e.metaKey)){e.preventDefault();eval(t.dataset.enter);}return;}
  if(e.key==='Enter'){e.preventDefault();eval(t.dataset.enter);}
});
const TAG_GROUPS=[
  ['低性能','中性能','高性能'],
  ['Windows','Linux','TencentOS','Armbian','macOS','Android'],
  ['台式机','笔记本','服务器','小主机'],
  ['公网','局域网'],
  ['昆明','嘉兴','大理','办公室'],
  ['ECS','CVM'],
  ['ARM','Intel','AMD'],
  ['无线','有线'],
  ['开发机','测试机','生产机','备用机']
];
function tagDisabled(t){
  if(SEL_TAGS.indexOf(t)>=0)return false;
  for(var i=0;i<TAG_GROUPS.length;i++){
    var g=TAG_GROUPS[i];
    if(g.indexOf(t)>=0&&g.some(function(x){return SEL_TAGS.indexOf(x)>=0;}))return true;
  }
  return false;
}
var TAG_CANDIDATE=null;
function renderTags(){
  var sel=$('#eTagsSel'), box=$('#eTags');if(!sel||!box)return;
  var lib=(CFG&&CFG.tag_library)||[];
  sel.innerHTML=SEL_TAGS.length?SEL_TAGS.map(function(t,i){
    var esc=t.replace(/'/g,"\\'"),last=SEL_TAGS.length-1;
    return'<span class="tagopt on sel-tag" draggable="true" data-i="'+i+'" style="'+tagStyle(t)+'" onclick="toggleTag(\''+esc+'\')" ondragstart="tagDragStart(event,'+i+')" ondragover="event.preventDefault()" ondrop="tagDrop(event,'+i+')">'+
      '<button type="button" class="tag-move" onclick="event.stopPropagation();moveTag('+i+','+(i-1)+')" '+(i===0?'disabled':'')+' aria-label="上移 '+t+'">‹</button>'+
      t+
      '<button type="button" class="tag-move" onclick="event.stopPropagation();moveTag('+i+','+(i+1)+')" '+(i===last?'disabled':'')+' aria-label="下移 '+t+'">›</button>'+
      '<span class="tag-x">×</span></span>';
  }).join(''):'<span style="font-size:12px;color:var(--sub)">未选择</span>';
  box.innerHTML=lib.filter(function(t){return SEL_TAGS.indexOf(t)<0;})
    .map(function(t){var dis=tagDisabled(t);return'<span class="tagopt'+(dis?' disabled':'')+'" data-tag="'+t.replace(/"/g,'&quot;')+'" style="'+tagStyle(t)+'" onclick="toggleTag(\''+t.replace(/'/g,"\\'")+'\')">+ '+t+'</span>';}).join('');
  highlightTagCandidate();
}
function highlightTagCandidate(){
  var inp=$('#eTagSearch'),hint=$('#eTagHint');if(!inp||!hint)return;
  var q=inp.value.trim().toLowerCase();
  TAG_CANDIDATE=null;
  var opts=document.querySelectorAll('#eTags .tagopt');
  for(var i=0;i<opts.length;i++)opts[i].classList.remove('candidate');
  if(!q){hint.textContent='';return;}
  var lib=(CFG&&CFG.tag_library)||[];
  var list=lib.filter(function(t){return SEL_TAGS.indexOf(t)<0&&!tagDisabled(t)&&t.toLowerCase().indexOf(q)>=0;});
  if(!list.length){hint.textContent='无匹配';return;}
  var cand=list.filter(function(t){return t.toLowerCase().indexOf(q)===0;})[0]||list[0];
  TAG_CANDIDATE=cand;
  for(var j=0;j<opts.length;j++){if(opts[j].dataset.tag===cand)opts[j].classList.add('candidate');}
  hint.textContent='Tab 填充：'+cand;
}
function onTagSearch(){highlightTagCandidate();}
function onTagSearchKey(e){
  if(e.key!=='Tab'||!TAG_CANDIDATE)return;
  e.preventDefault();
  var t=TAG_CANDIDATE;
  $('#eTagSearch').value='';
  TAG_CANDIDATE=null;
  toggleTag(t);
}
function timelineMode(){var m=localStorage.getItem('pd_timeline');return (m==='24h'||m==='1h')?m:'both';}
var TAG_DRAG_FROM=null;
function tagDragStart(e,i){TAG_DRAG_FROM=i;e.dataTransfer.effectAllowed='move';e.dataTransfer.setData('text/plain',String(i));}
function tagDrop(e,i){
  e.preventDefault();
  if(TAG_DRAG_FROM===null||TAG_DRAG_FROM===i)return;
  moveTag(TAG_DRAG_FROM,i);TAG_DRAG_FROM=null;
}
function moveTag(from,to){
  if(to<0||to>=SEL_TAGS.length)return;
  var t=SEL_TAGS.splice(from,1)[0];SEL_TAGS.splice(to,0,t);renderTags();
}
function toggleTag(t){
  var i=SEL_TAGS.indexOf(t);
  if(i>=0){SEL_TAGS.splice(i,1);}
  else{
    if(tagDisabled(t))return;
    if(SEL_TAGS.length>=10){toast('最多 10 个标签');return;}
    SEL_TAGS.push(t);
  }
  renderTags();
}
const BARK_SOUNDS=['mute','silence','alarm','anticipate','bell','birdsong','bloom','calypso','chime','choo','descent','electronic','fanfare','glass','gotosleep','healthnotification','horn','ladder','mailsent','minuet','multiwayinvitation','newmail','newsflash','noir','paymentsuccess','shake','sherwoodforest','spell','suspense','telegraph','tiptoes','typewriters','update'];
function soundOptions(){var cur=(CFG&&CFG.bark_sound)||'';return '<option value=""'+(cur?'':' selected')+'>跟随 App 默认</option>'+BARK_SOUNDS.map(function(s){return '<option value="'+s+'"'+(cur===s?' selected':'')+'>'+s+'</option>';}).join('');}
const THEMES=['system','light','dark'];
function applyTheme(t){
  if(!THEMES.includes(t))t='system';
  document.documentElement.setAttribute('data-theme',t);
  localStorage.setItem('pd_theme',t);
  var m=$('#themeMeta');
  if(m)m.setAttribute('content',t==='dark'?'#181818':(t==='light'?'#2f7cf6':(window.matchMedia&&window.matchMedia('(prefers-color-scheme: dark)').matches?'#181818':'#2f7cf6')));
  document.querySelectorAll('[data-theme-opt]').forEach(function(b){
    var on=b.getAttribute('data-theme-opt')===t;
    b.classList.toggle('on',on);
    b.setAttribute('aria-pressed',on?'true':'false');
  });
  if(window.lucide)lucide.createIcons();
}
if(window.matchMedia){var _mq=window.matchMedia('(prefers-color-scheme: dark)');var _onMq=function(){if((localStorage.getItem('pd_theme')||'system')==='system')applyTheme('system');};if(_mq.addEventListener)_mq.addEventListener('change',_onMq);else if(_mq.addListener)_mq.addListener(_onMq);}
function setTheme(t){applyTheme(t);}
var HIST={token:'',all:[],ym:'',selDay:''};
function histKey(ts){var d=new Date(ts*1000);return d.getFullYear()+'/'+String(d.getMonth()+1).padStart(2,'0')+'/'+String(d.getDate()).padStart(2,'0');}
function histMonKey(ts){var d=new Date(ts*1000);return d.getFullYear()+'-'+String(d.getMonth()+1).padStart(2,'0');}
async function openHistory(token){
  if(!AUTH||!DATA){showLogin();return;}
  HIST.token=token;HIST.all=[];HIST.selDay='';
  var dev=DATA.devices.find(function(x){return x.token===token;});
  $('#histName').textContent=(dev?dev.name:'');
  try{
    var r=await api('/api/events?token2='+encodeURIComponent(token));
    HIST.all=await r.json();
    if(HIST.all.length) HIST.ym=histMonKey(HIST.all[HIST.all.length-1].ts);
    else HIST.ym=histMonKey(Date.now()/1000);
  }catch(e){HIST.ym=histMonKey(Date.now()/1000);}
  renderHistory();
  openModal('histOverlay');
}
function renderHistory(){
  var all=HIST.all;
  var days={}; all.forEach(function(e){var k=histKey(e.ts);(days[k]=days[k]||[]).push(e);});
  var [yy,mm]=HIST.ym.split('-').map(Number);
  var first=new Date(yy,mm-1,1);var last=new Date(yy,mm,0);
  var startDow=first.getDay();var dim=last.getDate();
  var hasMonth=all.some(function(e){return histMonKey(e.ts)===HIST.ym;});
  var cells='<div class="cal-grid">';
  ['日','一','二','三','四','五','六'].forEach(function(w){cells+='<div class="cal-dow">'+w+'</div>';});
  for(var i=0;i<startDow;i++)cells+='<div></div>';
  for(var d=1;d<=dim;d++){
    var k=yy+'/'+String(mm).padStart(2,'0')+'/'+String(d).padStart(2,'0');
    var has=!!days[k];
    cells+='<button class="cal-day'+(has?' has':'')+(k===HIST.selDay?' sel':'')+'"'+(has?' onclick="selHistDay(\''+k+'\')"':' disabled')+' aria-label="'+yy+'年'+mm+'月'+d+'日'+(has?'，有动态':'，无动态')+'"'+(k===HIST.selDay?' aria-pressed="true"':'')+'>'+d+'</button>';
  }
  cells+='</div>';
  var months=histMonths(),mi=months.indexOf(HIST.ym);
  var canPrev=mi>0,canNext=mi>=0&&mi<months.length-1;
  $('#histCal').innerHTML='<div class="cal-month"><button class="cal-nav" onclick="histMonth(-1)" aria-label="更早的动态" title="更早的动态" '+(canPrev?'':'disabled')+'>‹</button><span>'+yy+'年'+mm+'月</span><button class="cal-nav" onclick="histMonth(1)" aria-label="更新的动态" title="更新的动态" '+(canNext?'':'disabled')+'>›</button></div>'+cells;
  if(hasMonth&&!HIST.selDay){
    // 默认选本月最近一天
    var ms=all.filter(function(e){return histMonKey(e.ts)===HIST.ym;});
    if(ms.length){HIST.selDay=histKey(ms[ms.length-1].ts);renderHistory();return;}
  }
  var list=$('#histList');
  if(HIST.selDay&&days[HIST.selDay]){
    var evs=days[HIST.selDay].slice().reverse();
    list.innerHTML='<div class="hist-day-title">'+HIST.selDay+'</div>'+evs.map(function(e){
      var isUp=(e.kind==='up');var dur=fmtDurFull(e.duration!=null?e.duration:Date.now()/1000-e.ts);
      return '<div class="bar '+(isUp?'up':'down')+'" style="font-size:12px"><span class="dot '+(isUp?'up':'down')+'"></span><span class="t">'+fmtTime(e.ts)+'</span><span class="ev">'+(isUp?'上线':'离线')+'</span><span class="d">'+dur+'</span></div>';
    }).join('');
  }else{
    list.innerHTML='<div class="hist-err">'+(all.length?'选择左侧有颜色的日期':'暂无动态记录')+'</div>';
  }
  icons();
}
function histMonths(){
  var s={};HIST.all.forEach(function(e){s[histMonKey(e.ts)]=1;});
  return Object.keys(s).sort();
}
function histMonth(delta){
  var months=histMonths(),i=months.indexOf(HIST.ym);
  if(i<0)return;
  var j=i+delta;if(j<0||j>=months.length)return;
  HIST.ym=months[j];HIST.selDay='';
  renderHistory();
}
function selHistDay(k){HIST.selDay=k;renderHistory();}
function onDescInput(){
  var v=$('#eDesc').value, c=$('#eDescCount');
  c.textContent=v.length+'/100';
  c.classList.toggle('over',v.length>100);
}
function onNameInput(){
  var nm=$('#eName').value.trim();
  var err=$('#eNameErr');
  if(!nm){err.textContent='设备名称不能为空';return;}
  if(!/^[A-Za-z0-9_-]{1,40}$/.test(nm)){
    err.textContent='不支持此字符或格式，仅允许字母、数字、下划线、连字符（1-40 位）';
  }else{
    err.textContent='';
  }
}
function renderNotifyList(){
  var box=$('#notifyDevs');if(!box||!DATA)return;
  var allOn=DATA.devices.length>0&&DATA.devices.every(function(d){return d.notify!==0;});
  var allOff=DATA.devices.every(function(d){return d.notify===0;});
  $('#swAll').checked=allOn; $('#swAll').indeterminate=!(allOn||allOff); $('#swAll').setAttribute('aria-checked', allOn?'true':(allOff?'false':'mixed'));
  box.innerHTML=DATA.devices.map(function(d){
    var on=(d.notify!==0);
    return'<div class="set-row"><div><div class="k">'+d.name+'</div></div><label class="sw"><input type="checkbox" role="switch" aria-checked="'+(on?'true':'false')+'" aria-label="'+d.name+' 通知开关" '+(on?'checked':'')+' onchange="toggleNotify(\''+d.token+'\',this.checked)"><span class="sw-track"><span class="sw-thumb"></span></span></label></div>';
  }).join('');
}
async function toggleNotify(token,enabled){
  var r=await api('/api/notify',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({token:token,enabled:enabled})});
  if(r.ok){await load();renderNotifyList();}else toast('保存失败');
}
async function toggleAll(enabled){
  var r=await api('/api/notify',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({all_enabled:enabled})});
  if(r.ok){await load();renderNotifyList();toast(enabled?'已全部开启':'已全部关闭');}else toast('保存失败');
}
function openEdit(token){
  if(!AUTH||!DATA){showLogin();return;}
  var d=DATA.devices.find(function(x){return x.token===token;});if(!d)return;
  EDIT_TOKEN=token;SEL_TAGS=(d.tags||[]).slice();
  $('#editName').textContent='ID: '+d.token;
  $('#eName').value=d.name;
  var ro1=$('#eRemoteOnly1'),ro2=$('#eRemoteOnly2'),del=$('#eDeleteBtn'),hb=$('#eHideBtn');
  if(ro1)ro1.style.display=d.is_local?'none':'';
  if(ro2)ro2.style.display=d.is_local?'none':'';
  if(del)del.style.display=d.is_local?'none':'';
  if(hb)hb.style.display=d.is_local?'':'none';
  $('#eCreated').textContent=d.created_at?'添加于 '+fmtTime(d.created_at):'';
  $('#eUrl').value=reportUrl(d);$('#eDesc').value=d.description||'';onDescInput();
  $('#ePeriod').value=d.period;$('#eGrace').value=d.grace;$('#eErr').textContent='';$('#eNameErr').textContent='';
  $('#eTagSearch').value='';
  renderTags();openModal('editOverlay');
}
async function saveSettings(keepOpen){
  var d=DATA.devices.find(function(x){return x.token===EDIT_TOKEN;});
  if(!d)return;
  var isLocal=!!d.is_local;
  var p=parseInt($('#ePeriod').value),g=parseInt($('#eGrace').value);
  if(!isLocal && (!(p>=10)||!(g>=0))){$('#eErr').textContent='period 至少 10，grace 不能为负';return;}
  if(SEL_TAGS.length>10){$('#eErr').textContent='最多 10 个标签';return;}
  var nm=$('#eName').value.trim();
  if(!/^[A-Za-z0-9_-]{1,40}$/.test(nm)){$('#eErr').textContent='不支持此字符或格式，仅允许字母、数字、下划线、连字符（1-40 位）';return;}
  var desc=$('#eDesc').value.trim();
  var nameChanged=(nm!==d.name);
  var tagsChanged=JSON.stringify(SEL_TAGS)!==JSON.stringify(d.tags||[]);
  var changed=(nameChanged||(!isLocal&&(p!==d.period||g!==d.grace))||desc!==(d.description||'')||tagsChanged);
  if(!changed){
    if(!keepOpen)hideModal('editOverlay');
    toast('没有进行任何更改');return;
  }
  if(nameChanged && !isLocal){
    if(!await askConfirm('更改设备名称','更改设备名称后，上报 URL 也会同步更改。请确认已复制新的上报 URL，并在设备端更新定时任务，否则会停止上报。','确认保存'))return;
  }
  try{
    var r=await api('/api/settings',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({token:EDIT_TOKEN,period:p,grace:g,tags:SEL_TAGS})});
    var j=await r.json();
    if(!j.ok){$('#eErr').textContent=j.error||('失败 '+r.status);return;}
    if(nameChanged){
      var r2=await api('/api/rename',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({token:EDIT_TOKEN,name:nm})});
      var j2=await r2.json();
      if(!j2.ok){$('#eErr').textContent=j2.error||'改名失败';return;}
    }
    if(desc!==(d.description||'')){
      var r3=await api('/api/description',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({token:EDIT_TOKEN,description:desc})});
      var j3=await r3.json();if(!j3.ok){$('#eErr').textContent=j3.error||'描述保存失败';return;}
    }
    if(!keepOpen)hideModal('editOverlay');toast('已保存');await load();
  }catch(e){$('#eErr').textContent='网络错误';}
}
async function resetUrl(){
  if(!await askConfirm('重设上报 URL','重设后旧 URL 立即失效，已配置在设备上的定时任务需同步更新。确定继续？','确认重设',{danger:true}))return;
  var r=await api('/api/reset-token',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({token:EDIT_TOKEN})});
  var j=await r.json();
  if(j.ok){EDIT_TOKEN=j.token;var d=DATA.devices.find(function(x){return x.token===j.token;});$('#eUrl').value=d?reportUrl(d):'';toast('已生成新 URL');await load();}
  else toast(j.error||'失败');
}
async function openHistoryFromEdit(){
  var t=EDIT_TOKEN;if(!t)return;
  await closeEdit();
  if(document.getElementById('editOverlay').classList.contains('open'))return;
  openHistory(t);
}
async function hideLocal(){  var r=await api('/api/hide',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({token:EDIT_TOKEN,hidden:true})});
  if(r.ok){hideModal('editOverlay');toast('已隐藏服务端，可在设置→常规重新显示');await load();}else toast('失败');
}
function openAdd(){if(!AUTH){showLogin();return;}$('#aName').value='';$('#aPeriod').value=300;$('#aGrace').value=120;$('#aErr').textContent='';$('#aResult').style.display='none';$('#aSubmit').style.display='';openModal('addOverlay');}
async function addDevice(){
  var name=$('#aName').value.trim(),p=parseInt($('#aPeriod').value),g=parseInt($('#aGrace').value);
  if(!/^[A-Za-z0-9_-]{1,40}$/.test(name)){$('#aErr').textContent='设备名只能字母数字下划线连字符，1-40 位';return;}
  if(!(p>=10)||!(g>=0)){$('#aErr').textContent='period 至少 10，grace 不能为负';return;}
  try{
    var r=await api('/api/register',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({name:name,period:p,grace:g})});
    var j=await r.json();
    if(j.ok){
      $('#aUrl').value=baseUrl()+'/ping/'+encodeURIComponent(name)+'/'+j.token;
      $('#aResult').style.display='block';$('#aSubmit').style.display='none';$('#aErr').textContent='';toast('已创建，请在编辑中补充标签');await load();
    }else $('#aErr').textContent=j.error||('失败 '+r.status);
  }catch(e){$('#aErr').textContent='网络错误';}
}
function askDelete(btn){
  var d=DATA.devices.find(function(x){return x.token===EDIT_TOKEN;});
  var pc=$('#delConfirm');$('#dName').textContent='确定删除 '+(d?d.name:'')+'？删除后旧 URL 上报会被记录。';
  pc.classList.add('open');
  var r=btn.getBoundingClientRect();
  var left=Math.min(r.left, window.innerWidth-300); var top=r.top-pc.offsetHeight-8;
  if(top<10) top=r.bottom+8;
  pc.style.left=Math.max(8,left)+'px'; pc.style.top=top+'px';
}
function closeConfirm(){$('#delConfirm').classList.remove('open');}
async function doDelete(){
  closeConfirm();
  try{
    var r=await api('/api/delete',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({token:EDIT_TOKEN})});
    var j=await r.json();
    if(j.ok){hideModal('editOverlay');toast('已删除');await load();}
    else toast(j.error||'删除失败');
  }catch(e){toast('网络错误');}
}
async function openSettings(){
  if(!AUTH){showLogin();return;}
  try{var r=await api('/api/config');CFG=await r.json();}catch(e){CFG={version:'?',check_interval:30,bark_url:'',tag_library:[]};}
  SET_DIRTY=false;SET_VALUES={};
  showSec('general');openModal('setOverlay');render();
}
function nav(sec){document.querySelectorAll('.set-nav-item').forEach(function(x){var on=x.dataset.sec===sec;x.classList.toggle('active',on);x.setAttribute('aria-selected',on?'true':'false');});}
var SET_DIRTY=false,SET_SEC='general',SET_VALUES={};
function setTimelineMode(m){localStorage.setItem('pd_timeline',m);if(DATA)render();toast('已切换时间线显示');}
function foldState(){try{var m=JSON.parse(localStorage.getItem('pd_fold')||'{}');return (m&&typeof m==='object')?m:{};}catch(e){return {};}}
function foldDefault(){return (CFG&&CFG.card_fold==='collapsed')?'collapsed':'expanded';}
function isFolded(token){var m=foldState();if(Object.prototype.hasOwnProperty.call(m,token))return !!m[token];return foldDefault()==='collapsed';}
function toggleFold(token){
  var m=foldState();m[token]=!isFolded(token);
  try{localStorage.setItem('pd_fold',JSON.stringify(m));}catch(e){}
  if(DATA)render();
}
var SAVE_FIELDS=['gCi','gBase','gFold','nBark','nLevel','nSound','nGroup','nIconOff','nIconOn','nClick','nVolume','nCall','sNew'];
function fieldVal(el){return el.type==='checkbox'?el.checked:el.value;}
function stashValues(){SAVE_FIELDS.forEach(function(id){var el=document.getElementById(id);if(el)SET_VALUES[id]=fieldVal(el);});}
function restoreValues(){
  SAVE_FIELDS.forEach(function(id){
    var el=document.getElementById(id);
    if(el&&Object.prototype.hasOwnProperty.call(SET_VALUES,id)){
      if(el.type==='checkbox')el.checked=SET_VALUES[id];else el.value=SET_VALUES[id];
    }
  });
  if(document.getElementById('nLevel'))onLevelChange();
}
function watchDirty(){
  var p=$('#setPane');if(!p)return;
  p.oninput=p.onchange=function(e){
    var el=e.target;if(el&&el.id&&SAVE_FIELDS.indexOf(el.id)>=0){SET_DIRTY=true;SET_VALUES[el.id]=fieldVal(el);}
  };
}
async function discardConfirm(onDiscard){
  if(!SET_DIRTY){onDiscard();return;}
  if(!await askConfirm('放弃未保存的修改','当前设置尚未保存，关闭将丢弃这些修改。如需保留，请返回后点击「保存并关闭」。','放弃修改',{cancelText:'返回编辑',danger:true}))return;
  SET_DIRTY=false;SET_VALUES={};onDiscard();
}
function switchSec(sec){
  if(sec===SET_SEC)return;
  stashValues();
  showSec(sec);
}
function closeSettings(){
  discardConfirm(function(){closeModal('setOverlay');});
}
async function showSec(sec){
  SET_SEC=sec;
  nav(sec);var p=$('#setPane');
  if(sec==='general'){
    var curT=localStorage.getItem('pd_theme')||'system';
    p.innerHTML='<p class="hint">服务运行参数与外观，修改后立即生效。</p>'+
      '<div class="set-group"><div class="sg-title">外观</div>'+
      '<div class="set-row"><div><div class="k">主题</div><div class="d">跟随系统、浅色或深色；仅在本机保存，不影响其他设备</div></div><div class="seg" role="group" aria-label="主题"><button type="button" class="seg-opt'+(curT==='system'?' on':'')+'" data-theme-opt="system" aria-pressed="'+(curT==='system'?'true':'false')+'" onclick="setTheme(\'system\')">跟随系统</button><button type="button" class="seg-opt'+(curT==='light'?' on':'')+'" data-theme-opt="light" aria-pressed="'+(curT==='light'?'true':'false')+'" onclick="setTheme(\'light\')">浅色</button><button type="button" class="seg-opt'+(curT==='dark'?' on':'')+'" data-theme-opt="dark" aria-pressed="'+(curT==='dark'?'true':'false')+'" onclick="setTheme(\'dark\')">深色</button></div></div>'+
      '<div class="set-row"><div><div class="k">卡片默认显示</div><div class="d">打开面板时卡片默认展开还是折叠；保存在服务端，所有设备同步。单个卡片的展开折叠状态只在本机保存</div></div><select id="gFold"><option value="expanded"'+(foldDefault()==='expanded'?' selected':'')+'>默认全部展开</option><option value="collapsed"'+(foldDefault()==='collapsed'?' selected':'')+'>默认全部折叠</option></select></div>'+
      '</div>'+
      '<div class="set-group"><div class="sg-title">运行参数</div>'+
      '<div class="set-row"><div><div class="k">超时检查间隔</div><div class="d">服务端检查设备超时的周期（秒），不影响上报频率</div></div><input type="number" id="gCi" min="10" data-enter="saveGeneral()" value="'+(CFG.check_interval||30)+'"></div>'+
      '<div class="set-row"><div><div class="k">状态时间线</div><div class="d">卡片上显示的状态时间线范围，仅在本机保存，不影响其他设备</div></div><select id="gTimeline" onchange="setTimelineMode(this.value)"><option value="both"'+(timelineMode()==='both'?' selected':'')+'>24 小时 + 1 小时</option><option value="24h"'+(timelineMode()==='24h'?' selected':'')+'>仅 24 小时</option><option value="1h"'+(timelineMode()==='1h'?' selected':'')+'>仅 1 小时</option></select></div>'+
      '<div class="set-row"><div><div class="k">基础 URL</div><div class="d">生成上报地址时使用的域名前缀；留空则用当前访问地址</div></div><input type="text" id="gBase" data-enter="saveGeneral()" value="'+((CFG.base_url||'').replace(/"/g,'&quot;'))+'" placeholder="https://你的域名"></div>'+
      '<div class="set-row"><div><div class="k">显示服务端设备</div><div class="d">服务端随服务自动在线；隐藏后仅不在面板显示，不影响服务</div></div><label class="sw"><input type="checkbox" role="switch" aria-checked="false" id="gShowLocal" aria-label="显示服务端设备" onchange="toggleShowLocal(this.checked)"'+((DATA&&DATA.devices.some(function(d){return d.is_local&&!d.hidden;}))?' checked':'')+'><span class="sw-track"><span class="sw-thumb"></span></span></label></div>'+
      '</div>'+
      '<div class="set-actions"><button class="btn" onclick="saveGeneral()">保存并关闭</button></div>';
  }else if(sec==='notify'){
    p.innerHTML='<p class="hint">设备离线或恢复时通过 Bark 推送到手机。</p>'+
      '<div class="set-group"><div class="sg-title">推送目标</div>'+
      '<div class="set-row"><div><div class="k">Bark URL</div><div class="d">包含设备 key 的完整地址</div></div><input type="text" id="nBark" value="'+(CFG.bark_url||'').replace(/"/g,'&quot;')+'" placeholder="https://push.example.com/yourkey" data-enter="saveBark()" style="flex:1;max-width:none"></div>'+
      '</div>'+
      '<div class="set-group"><div class="sg-title">提醒方式</div>'+
      '<div class="set-row"><div><div class="k">通知级别</div><div class="d">离线通知的送达级别</div></div><select id="nLevel" onchange="onLevelChange()"><option value="timeSensitive"'+(CFG.bark_level==='timeSensitive'?' selected':'')+'>timeSensitive · 时效性</option><option value="active"'+(CFG.bark_level==='active'?' selected':'')+'>active · 普通</option><option value="passive"'+(CFG.bark_level==='passive'?' selected':'')+'>passive · 静默</option><option value="critical"'+(CFG.bark_level==='critical'?' selected':'')+'>critical · 重要警告</option></select></div>'+
      '<div id="criticalOpts" style="display:'+(CFG.bark_level==='critical'?'block':'none')+'">'+
      '<div class="set-row"><div><div class="k">重要警告音量</div><div class="d">0-10，仅 critical 生效</div></div><select id="nVolume">'+Array.from({length:11},function(_,i){return '<option value="'+i+'"'+(i===(CFG.bark_volume!=null?CFG.bark_volume:5)?' selected':'')+'>'+i+'</option>';}).join('')+'</select></div>'+
      '<div class="set-row"><div><div class="k">循环响铃</div><div class="d">响铃 30 秒，仅 critical 生效</div></div><label class="sw"><input type="checkbox" role="switch" aria-checked="'+(CFG.bark_call==='1'?'true':'false')+'" id="nCall" aria-label="循环响铃"'+(CFG.bark_call==='1'?' checked':'')+'><span class="sw-track"><span class="sw-thumb"></span></span></label></div>'+
      '</div>'+
      '<div class="set-row"><div><div class="k">提示音</div><div class="d">通知铃声；mute / silence 均为静音，留空用 Bark App 默认</div></div><select id="nSound">'+soundOptions()+'</select></div>'+
      '<div class="set-row"><div><div class="k">通知分组</div><div class="d">通知中心的折叠分组</div></div><input type="text" id="nGroup" value="'+(CFG.bark_group||'').replace(/"/g,'&quot;')+'" placeholder="pulsesdeck"></div>'+
      '</div>'+
      '<div class="set-group"><div class="sg-title">可选增强</div>'+
      '<div class="set-row"><div><div class="k">离线图标</div><div class="d">设备离线通知上显示的图片 URL，仅影响推送外观，留空用 Bark 默认图标</div></div><input type="text" id="nIconOff" placeholder="https://..." value="'+(CFG.bark_icon_offline||'').replace(/"/g,'&quot;')+'"></div>'+
      '<div class="set-row"><div><div class="k">在线图标</div><div class="d">设备恢复通知上显示的图片 URL，仅影响推送外观，留空用 Bark 默认图标</div></div><input type="text" id="nIconOn" placeholder="https://..." value="'+(CFG.bark_icon_online||'').replace(/"/g,'&quot;')+'"></div>'+
      '<div class="set-row"><div><div class="k">点击跳转</div><div class="d">点击通知打开的页面，可空</div></div><input type="text" id="nClick" value="'+(CFG.bark_click_url||'').replace(/"/g,'&quot;')+'" placeholder="https://..."></div>'+
      '</div>'+
      '<div class="set-actions"><button class="btn" onclick="saveBark()">保存并关闭</button><button class="btn ghost" onclick="testNotify()">发送测试推送</button></div>'+
      '<div class="set-group" style="margin-top:24px"><div class="sg-title">设备通知开关</div><p class="hint">关闭后该设备不推送离线/恢复通知，状态仍照常记录。</p>'+
      '<div class="set-row"><div><div class="k">全部设备</div><div class="d">一键开启或关闭</div></div><label class="sw"><input type="checkbox" role="switch" aria-checked="true" id="swAll" aria-label="全部设备通知开关" onchange="toggleAll(this.checked)"><span class="sw-track"><span class="sw-thumb"></span></span></label></div>'+
      '<div id="notifyDevs"></div></div>';
    renderNotifyList();
    }else if(sec==='data'){
    var allDevs=(DATA&&DATA.devices)||[];
    var devCount=allDevs.length;
    var evCount=allDevs.reduce(function(n,d){return n+((d.events||[]).length);},0);
    var upDevs=allDevs.filter(function(d){return (d.events||[]).some(function(e){return e.kind==='up';});}).length;
    p.innerHTML='<p class="hint">清空操作不可撤销。</p>'+
      '<div class="set-group"><div class="sg-title">历史数据</div>'+
      '<div class="set-row"><div><div class="k">掉线事件</div><div class="d">所有设备的上线/离线记录，清空后不可恢复</div></div><button class="btn danger sm" onclick="clearEvents()">清空</button></div>'+
      '<div class="set-row"><div><div class="k">事件记录</div><div class="d">当前保存的上线/离线记录条数</div></div><div style="font-size:16px;font-weight:700;font-variant-numeric:tabular-nums">'+evCount+'</div></div>'+
      '<div class="set-row"><div><div class="k">累计上线设备</div><div class="d">有过上线记录的设备数量（含已隐藏）</div></div><div style="font-size:16px;font-weight:700;font-variant-numeric:tabular-nums">'+upDevs+'</div></div>'+
      '<div class="set-row"><div><div class="k">当前设备</div><div class="d">面板中在管的设备数量</div></div><div style="font-size:16px;font-weight:700;font-variant-numeric:tabular-nums">'+devCount+'</div></div>'+
      '</div>'+
      '<div class="set-group" style="margin-top:24px"><div class="sg-title">运行信息</div>'+
      '<div class="set-row"><div><div class="k">配置文件</div><div class="d">服务级设置存放位置</div></div><div class="path-val">'+(CFG.config_path||'')+'</div></div>'+
      '<div class="set-row"><div><div class="k">数据库</div><div class="d">设备与事件数据</div></div><div class="path-val">'+(CFG.db_path||'')+'</div></div>'+
      '<div class="set-row"><div><div class="k">日志</div><div class="d">按系统自动选择</div></div><div class="path-val">'+(CFG.log_path||'')+'</div></div>'+
      '</div>';
    }else if(sec==='security'){
    p.innerHTML='<p class="hint">管理令牌用于访问控制面板与所有设置接口。</p>'+
      '<div class="set-group"><div class="sg-title">管理令牌</div>'+
      '<div class="set-row"><div><div class="k">当前令牌</div><div class="d">用于访问控制面板与所有设置接口，修改后需用新令牌重新登录</div></div><span class="tok-mask" aria-label="已设置管理令牌">'+tokMask()+'</span></div>'+
      '<div class="set-row"><div><div class="k">新令牌</div><div class="d">至少 12 位，建议随机长串</div></div><input type="password" id="sNew" placeholder="输入新令牌" data-enter="changeToken()"><button class="btn danger" onclick="changeToken()">修改令牌</button></div>'+
      '<div class="err" id="sErr"></div>'+
      '</div>'+
      '<div class="set-group"><div class="sg-title">会话</div>'+
      '<div class="set-row"><div><div class="k">退出登录</div><div class="d">清除本机保存的令牌，下次打开需重新输入</div></div><button class="btn ghost sm" onclick="logout()">退出登录</button></div></div>';
  }else if(sec==='about'){
    var repo=(CFG.repo_url||'').replace(/"/g,'&quot;');
    p.innerHTML='<div class="about-card">'+
      '<div class="about-head"><img src="/icon.svg" style="width:44px;height:44px;border-radius:10px"><div><div class="about-logo">PulseDeck</div><div class="about-ver">v'+(CFG.version||'?')+' · Device Heartbeat Monitor</div></div></div>'+
      '<p class="about-text">基于心跳上报的设备存活监控。设备按周期向服务端上报，超时自动判定离线并通过 Bark 推送通知。</p>'+
      '<div class="about-grid">'+
        '<div class="about-kv"><div class="ak">运行环境</div><div class="av">Python 3 · 标准库</div></div>'+
        '<div class="about-kv"><div class="ak">数据存储</div><div class="av">SQLite（WAL 模式）</div></div>'+
        '<div class="about-kv"><div class="ak">通知通道</div><div class="av">Bark</div></div>'+
        '<div class="about-kv"><div class="ak">部署方式</div><div class="av">单目录 · 无外部依赖</div></div>'+
      '</div>'+
      (repo?'<a class="repo-link" href="'+repo+'" target="_blank" rel="noopener" data-tip="点击打开项目页面" aria-label="点击打开项目页面"><i data-lucide="github"></i></a>':'')+
      '</div>';
  }
  watchDirty();
  restoreValues();
  icons();
}
async function saveGeneral(){
  var ci=parseInt($('#gCi').value);
  if(!(ci>=10)){toast('探测间隔至少 10 秒');return;}
  var base=$('#gBase')?$('#gBase').value.trim():'';
  var oldBase=CFG.base_url||'';
  var fold=$('#gFold')?$('#gFold').value:'expanded';
  var oldFold=foldDefault();
  var body={check_interval:ci};
  if(base||oldBase) body.base_url=base;
  if(fold!==oldFold) body.card_fold=fold;
  var r=await api('/api/config',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(body)});
  var j=await r.json();
  if(!j.ok){toast(j.error||'失败');return;}
  CFG.check_interval=ci;CFG.base_url=base;CFG.card_fold=fold;
  if(fold!==oldFold){try{localStorage.removeItem('pd_fold');}catch(e){}}
  if(DATA)render();
  toast(fold!==oldFold?'已保存，卡片已按新的默认显示方式刷新':'已保存');
  if(base!==oldBase){
    await askConfirm('基础 URL 已更新','所有设备的上报 URL 前缀已变化，设备端定时任务里的地址需要同步更新，否则会停止上报。请到每台设备编辑弹窗复制新的上报 URL。','我知道了');
  }
  SET_DIRTY=false;SET_VALUES={};
  closeModal('setOverlay');
}
function toggleShowLocal(on){
  var loc=(DATA&&DATA.devices||[]).find(function(d){return d.is_local;});
  if(!loc)return;
  api('/api/hide',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({token:loc.token,hidden:!on})}).then(function(r){if(r.ok){load();toast(on?'已显示服务端':'已隐藏服务端');}});
}
function onLevelChange(){
  var v=$('#nLevel').value;
  $('#criticalOpts').style.display=(v==='critical')?'block':'none';
}
async function saveBark(){
  var u=$('#nBark').value.trim();
  var body={bark_url:u,bark_level:$('#nLevel').value,bark_sound:$('#nSound').value.trim(),bark_group:$('#nGroup').value.trim(),bark_icon_offline:$('#nIconOff').value.trim(),bark_icon_online:$('#nIconOn').value.trim(),bark_click_url:$('#nClick').value.trim(),bark_volume:parseInt($('#nVolume').value),bark_call:$('#nCall').checked?'1':''};
  var r=await api('/api/config',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(body)});
  var j=await r.json();if(j.ok){Object.assign(CFG,body);toast('已保存');SET_DIRTY=false;SET_VALUES={};closeModal('setOverlay');}else toast(j.error||'失败');
}
async function testNotify(){
  var r=await api('/api/test-notify',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({})});
  if(r.ok)toast('测试推送已发出');else toast('推送失败');
}
async function clearEvents(){
  if(!await askConfirm('清空掉线事件','将删除所有设备的上线与离线记录，状态时间线与历史动态会一并清空。此操作不可撤销，设备及其配置不受影响。','确认清空',{cancelText:'取消',danger:true}))return;
  var r=await api('/api/clear-events',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({})});
  if(r.ok){toast('已清空全部掉线事件');load();}else toast('失败');
}
async function changeToken(){
  var n=$('#sNew').value.trim();
  if(n.length<12){$('#sErr').textContent='新令牌至少 12 位';return;}
  if(!await askConfirm('修改管理令牌','修改后当前会话会立即退出，需要用新令牌重新登录。请先确认已记下新令牌，忘记后将无法访问面板。','确认修改',{cancelText:'取消',danger:true}))return;
  var r=await api('/api/change-token',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({new_token:n})});
  var j=await r.json();
  if(j.ok){toast('已修改，请用新令牌重新登录');AUTH='';localStorage.removeItem('pd_token');setTimeout(function(){showLogin();},1200);}
  else $('#sErr').textContent=j.error||'失败';
}
function logout(){AUTH='';localStorage.removeItem('pd_token');showLogin();}
async function manualCheck(){
  if(!AUTH){showLogin();return;}
  var r=await api('/api/check',{method:'POST',headers:{'Content-Type':'application/json'},body:'{}'});
  if(!r.ok){toast('检查失败');return;}
  var j=await r.json();
  await load();
  toast(j.changed?('已检查，'+j.changed+' 台状态变化'):'已检查，状态无变化');
}
async function load(){
  if(!AUTH)return;
  try{
    var r=await api('/api/dashboard');
    if(r.status===401){AUTH='';localStorage.removeItem('pd_token');showLogin();return;}
    DATA=await r.json();render();
  }catch(e){}
}
applyTheme(localStorage.getItem('pd_theme')||'system');
initTips();
function showLogin(){
  AUTH='';DATA=null;CFG=null;
  document.querySelectorAll('.overlay.open').forEach(function(o){if(o.id!=='loginOverlay')o.classList.remove('open');});
  var pc=$('#delConfirm');if(pc)pc.classList.remove('open');
  hideTip();
  var cards=$('#cards');if(cards)cards.innerHTML='';
  var st=$('#stats');if(st)st.innerHTML='';
  document.body.classList.add('locked');
  var app=$('.app');if(app)app.inert=true;
  $('#loginOverlay').classList.add('open');
  $('#loginToken').value=''; $('#loginErr').textContent='';
  if(!TOUCH_UI)setTimeout(function(){try{$('#loginToken').focus();}catch(e){}},50);
}
async function doLogin(){
  var t=$('#loginToken').value.trim();
  if(!t){$('#loginErr').textContent='请输入令牌';return;}
  AUTH=t;
  try{
    var r=await api('/api/dashboard');
    if(r.status===401){AUTH='';$('#loginErr').textContent='令牌错误';return;}
    localStorage.setItem('pd_token',t);
    DATA=await r.json();
    document.body.classList.remove('locked');
    var app=$('.app');if(app)app.inert=false;
    $('#loginOverlay').classList.remove('open');
    render();
    await boot();
  }catch(e){AUTH='';$('#loginErr').textContent='网络错误';}
}
async function boot(){
  if(!AUTH){showLogin();return;}
  try{var r=await api('/api/config');if(r.status===401){showLogin();return;}CFG=await r.json();}catch(e){CFG={version:'?',check_interval:30,bark_url:'',tag_library:[],repo_url:''};}
  await load();
}
if('serviceWorker' in navigator){navigator.serviceWorker.register('/sw.js').catch(function(){});}
boot();setInterval(function(){if(!REORDER)load();},15000);
setInterval(function(){
  document.querySelectorAll('.tick[data-ts]').forEach(function(el){
    var ts=parseFloat(el.getAttribute('data-ts'));
    if(!isNaN(ts))el.textContent=fmtDurFull(Date.now()/1000-ts);
  });
},1000);
</script>
</body>
</html>"""

