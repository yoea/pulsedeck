#!/usr/bin/env python3
"""PulseDeck 页面模板（登录页 + 仪表盘）。"""

import json as _json

DEFAULT_TAG_GROUPS = [
    ["低性能", "中性能", "高性能"],
    ["Windows", "Linux", "TencentOS", "Armbian", "OpenWrt", "macOS", "Android"],
    ["台式机", "笔记本", "服务器", "小主机", "音箱"],
    ["公网", "局域网"],
    ["昆明", "嘉兴", "大理", "办公室"],
    ["ECS", "CVM"],
    ["ARM", "Intel", "AMD", "Amlogic"],
    ["无线网", "有线网"],
    ["开发机", "测试机", "生产机", "备用机"],
]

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
<meta name="viewport" content="width=device-width, initial-scale=1, maximum-scale=1, user-scalable=no, viewport-fit=cover">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 128 128'%3E%3Crect x='6' y='6' width='116' height='116' rx='28' fill='%232f7cf6'/%3E%3Cpath d='M18 66H36L44 44L56 88L66 58L72 66H110' fill='none' stroke='%23fff' stroke-width='7' stroke-linecap='round' stroke-linejoin='round'/%3E%3Ccircle cx='110' cy='66' r='8' fill='%2334c759'/%3E%3C/svg%3E">
<title>PulseDeck · 设备在线脉搏台</title>
<link rel="manifest" href="/manifest.webmanifest">
<meta name="theme-color" id="themeMeta" content="#2f7cf6">
<link rel="apple-touch-icon" href="/icon-192.png">
<script>
(function(){
var SCHEMES=[
{id:"apple",name:"默认（Apple）",pal:["#1c1c1e","#ff3b30","#34c759","#ffcc00","#007aff","#af52de","#32ade6","#f2f2f7","#8e8e93","#ff6961","#30d158","#ffd60a","#0a84ff","#bf5af2","#64d2ff","#ffffff"],preset:{light:{bg:"#f2f2f7",card:"#ffffff",ink:"#1c1c1e",sub:"#6e6e73",line:"#e3e3e8",blue:"#007aff",green:"#34c759",red:"#ff3b30",orange:"#ff9500",tlUp:"#2ed8a0",tlDown:"#ff6f91",greenBg:"rgba(52,199,89,.12)",redBg:"rgba(255,59,48,.11)",orangeBg:"rgba(255,149,0,.13)",blueBg:"rgba(0,122,255,.10)",onAccent:"#ffffff",hatch:"rgba(0,0,0,.16)"},dark:{bg:"#181818",card:"#252526",ink:"#f5f5f7",sub:"#9d9d9d",line:"#3c3c3c",blue:"#0a84ff",green:"#30d158",red:"#ff453a",orange:"#ff9f0a",tlUp:"#3be3ae",tlDown:"#ff7d9c",greenBg:"rgba(48,209,88,.15)",redBg:"rgba(255,69,58,.15)",orangeBg:"rgba(255,159,10,.15)",blueBg:"rgba(10,132,255,.16)",onAccent:"#ffffff",hatch:"rgba(255,255,255,.34)"}}},
{id:"dimidium",name:"Dimidium",bg:"#141414",fg:"#BAB7B6",pal:["#000000","#CF494C","#60B442","#DB9C11","#0575D8","#AF5ED2","#1DB6BB","#BAB7B6","#817E7E","#FF643B","#37E57B","#FCCD1A","#688DFD","#ED6FE9","#32E0FB","#DEE3E4"]},
{id:"one-half-dark",name:"One Half Dark",bg:"#282C34",fg:"#DCDFE4",pal:["#282C34","#E06C75","#98C379","#E5C07B","#61AFEF","#C678DD","#56B6C2","#DCDFE4","#5A6374","#E06C75","#98C379","#E5C07B","#61AFEF","#C678DD","#56B6C2","#DCDFE4"]},
{id:"solarized-dark",name:"Solarized Dark",bg:"#002B36",fg:"#839496",pal:["#002B36","#DC322F","#859900","#B58900","#268BD2","#D33682","#2AA198","#EEE8D5","#073642","#CB4B16","#586E75","#657B83","#839496","#6C71C4","#93A1A1","#FDF6E3"]},
{id:"vscode-dark-modern",name:"VSCode Dark Modern",bg:"#1F1F1F",fg:"#CCCCCC",pal:["#000000","#CD3131","#0DBC79","#E5E510","#2472C8","#BC3FBC","#11A8CD","#E5E5E5","#666666","#F14C4C","#23D18B","#F5F543","#3B8EEA","#D670D6","#29B8DB","#E5E5E5"]},
{id:"vintage",name:"Vintage",bg:"#000000",fg:"#C0C0C0",pal:["#000000","#800000","#008000","#808000","#000080","#800080","#008080","#C0C0C0","#808080","#FF0000","#00FF00","#FFFF00","#0000FF","#FF00FF","#00FFFF","#FFFFFF"]},
{id:"amber-dusk",name:"琥珀暮橙",preset:{light:{"bg":"#fdf3e7","card":"#fffaf2","ink":"#3d2410","sub":"#8a6a48","line":"#ecd9bf","blue":"#c2410c","green":"#4d7c0f","red":"#b91c1c","orange":"#ea580c","tlUp":"#14b8a6","tlDown":"#f43f5e","greenBg":"rgba(77,124,15,.11)","redBg":"rgba(185,28,28,.10)","orangeBg":"rgba(234,88,12,.12)","blueBg":"rgba(194,65,12,.10)","onAccent":"#ffffff","hatch":"rgba(0,0,0,.16)"},dark:{"bg":"#241609","card":"#332313","ink":"#fcebd6","sub":"#b89371","line":"#4a3220","blue":"#fb923c","green":"#a3e635","red":"#f87171","orange":"#fbbf24","tlUp":"#2dd4bf","tlDown":"#fb7185","greenBg":"rgba(163,230,53,.15)","redBg":"rgba(248,113,113,.15)","orangeBg":"rgba(251,191,36,.15)","blueBg":"rgba(251,146,60,.16)","onAccent":"#1a0e04","hatch":"rgba(255,255,255,.34)"}}},
{id:"violet-dawn",name:"紫罗兰晨曦",preset:{light:{"bg":"#f5f0fc","card":"#ffffff","ink":"#2e1c47","sub":"#7a6990","line":"#e2d8f0","blue":"#6d28d9","green":"#0f766e","red":"#be123c","orange":"#c2410c","tlUp":"#0d9488","tlDown":"#c026d3","greenBg":"rgba(15,118,110,.11)","redBg":"rgba(190,18,60,.10)","orangeBg":"rgba(194,65,12,.11)","blueBg":"rgba(109,40,217,.10)","onAccent":"#ffffff","hatch":"rgba(0,0,0,.16)"},dark:{"bg":"#180f28","card":"#251a38","ink":"#f0e6ff","sub":"#a492c0","line":"#3a2b52","blue":"#c084fc","green":"#4ade80","red":"#fb7185","orange":"#fbbf24","tlUp":"#4ade80","tlDown":"#f0abfc","greenBg":"rgba(74,222,128,.15)","redBg":"rgba(251,113,133,.15)","orangeBg":"rgba(251,191,36,.15)","blueBg":"rgba(192,132,252,.16)","onAccent":"#160b24","hatch":"rgba(255,255,255,.34)"}}},
{id:"black",name:"Black",preset:{light:{bg:"#000000",card:"#1c1c1c",ink:"#ffffff",sub:"#a3a3a3",line:"#404040",blue:"#ffffff",green:"#ffffff",red:"#bdbdbd",orange:"#d4d4d4",tlUp:"#ffffff",tlDown:"#000000",greenBg:"rgba(255,255,255,.16)",redBg:"rgba(189,189,189,.18)",orangeBg:"rgba(212,212,212,.18)",blueBg:"rgba(255,255,255,.14)",onAccent:"#000000",hatch:"rgba(255,255,255,.45)"},dark:{bg:"#000000",card:"#1c1c1c",ink:"#ffffff",sub:"#a3a3a3",line:"#404040",blue:"#ffffff",green:"#ffffff",red:"#bdbdbd",orange:"#d4d4d4",tlUp:"#ffffff",tlDown:"#000000",greenBg:"rgba(255,255,255,.16)",redBg:"rgba(189,189,189,.18)",orangeBg:"rgba(212,212,212,.18)",blueBg:"rgba(255,255,255,.14)",onAccent:"#000000",hatch:"rgba(255,255,255,.45)"}}},
];
function h2r(h){h=h.replace('#','');if(h.length===3)h=h[0]+h[0]+h[1]+h[1]+h[2]+h[2];return [parseInt(h.substr(0,2),16),parseInt(h.substr(2,2),16),parseInt(h.substr(4,2),16)];}
function r2h(r){return '#'+r.map(function(v){v=Math.max(0,Math.min(255,Math.round(v)));var t=v.toString(16);return t.length<2?'0'+t:t;}).join('');}
function lum(c){var r=h2r(c).map(function(v){v/=255;return v<=0.03928?v/12.92:Math.pow((v+0.055)/1.055,2.4);});return 0.2126*r[0]+0.7152*r[1]+0.0722*r[2];}
function cr(a,b){var x=lum(a),y=lum(b),hi=Math.max(x,y),lo=Math.min(x,y);return (hi+0.05)/(lo+0.05);}
function mix(a,b,t){var A=h2r(a),B=h2r(b);return r2h([A[0]+(B[0]-A[0])*t,A[1]+(B[1]-A[1])*t,A[2]+(B[2]-A[2])*t]);}
function rgba(c,a){var r=h2r(c);return 'rgba('+r[0]+','+r[1]+','+r[2]+','+a+')';}
function best(a,b,bg){return cr(a,bg)>=cr(b,bg)?a:b;}
function pick(a,b,bg){return cr(a,bg)>=3?a:b;}
/* 保留色相与饱和度，把亮度提到目标值：让时间线颜色既跟着主题走，又足够醒目。
   深色底用较高亮度，浅色底用较低但仍有对比的亮度。 */
function hueLift(hex,targetL){
  var r=h2r(hex).map(function(v){return v/255;});
  var mx=Math.max.apply(null,r),mn=Math.min.apply(null,r),d=mx-mn,h=0,s=0,l=(mx+mn)/2;
  if(d>0.0001){
    s=d/(1-Math.abs(2*l-1));
    if(mx===r[0])h=((r[1]-r[2])/d)%6; else if(mx===r[1])h=(r[2]-r[0])/d+2; else h=(r[0]-r[1])/d+4;
    h=(h*60+360)%360;
  }
  l=targetL;
  var c=(1-Math.abs(2*l-1))*s, x=c*(1-Math.abs((h/60)%2-1)), m=l-c/2;
  var q=[];
  if(h<60)q=[c,x,0]; else if(h<120)q=[x,c,0]; else if(h<180)q=[0,c,x];
  else if(h<240)q=[0,x,c]; else if(h<300)q=[x,0,c]; else q=[c,0,x];
  return r2h(q.map(function(v){return Math.round((v+m)*255);}));
}
function mode(){var t=null;try{t=localStorage.getItem('pd_theme');}catch(e){}
  if(t==='light'||t==='dark')return t;
  return (window.matchMedia&&window.matchMedia('(prefers-color-scheme: dark)').matches)?'dark':'light';}
function byId(id){for(var i=0;i<SCHEMES.length;i++)if(SCHEMES[i].id===id)return SCHEMES[i];return SCHEMES[0];}
function vars(sc,m){
  if(sc.preset)return sc.preset[m];
  var dark=(m==='dark'),natDark=lum(sc.bg)<0.5,p=sc.pal,bg,ink,card;
  if(dark){bg=natDark?sc.bg:mix(sc.bg,'#000000',0.86);ink=natDark?sc.fg:'#f5f5f7';}
  else{bg=natDark?'#f2f2f7':sc.bg;ink=natDark?'#1c1c1e':sc.fg;}
  if(cr(ink,bg)<4.5){var g=0;while(cr(ink,bg)<4.5&&g<10){ink=dark?mix(ink,'#ffffff',0.15):mix(ink,'#000000',0.15);g++;}}
  card=dark?mix(bg,ink,0.07):mix(bg,'#ffffff',0.75);
  var sub=mix(ink,bg,0.45),line=mix(bg,ink,0.16);
  var blue=pick(p[4],p[12],card),green=pick(p[2],p[10],card),red=pick(p[1],p[9],card),orange=pick(p[3],p[11],card);
  // 时间线的在线/离线色不用主题的 green/red：终端配色的红绿在深底上常被压暗，
  // 时间线颜色跟着主题走：取主题调色板里的绿/红原始色（不经过 pick 压暗），
  // 只把亮度提到固定值，既保留各主题的色彩差异，又保证在线/离线两色醒目可分。
  var tlL=dark?0.62:0.42;
  var tlUp=hueLift(p[2],tlL), tlDown=hueLift(p[1],tlL);
  return {bg:bg,card:card,ink:ink,sub:sub,line:line,blue:blue,green:green,red:red,orange:orange,
    tlUp:tlUp,tlDown:tlDown,
    greenBg:rgba(green,dark?0.16:0.13),redBg:rgba(red,dark?0.16:0.12),orangeBg:rgba(orange,dark?0.16:0.14),blueBg:rgba(blue,dark?0.16:0.11),
    onAccent:(cr(blue,'#ffffff')>=cr(blue,'#111111'))?'#ffffff':'#111111',
    hatch:dark?'rgba(255,255,255,.34)':'rgba(0,0,0,.16)'};
}
var KEY={bg:'--bg',card:'--card',ink:'--ink',sub:'--sub',line:'--line',blue:'--blue',green:'--green',red:'--red',orange:'--orange',
  tlUp:'--tl-up',tlDown:'--tl-down',greenBg:'--green-bg',redBg:'--red-bg',orangeBg:'--orange-bg',blueBg:'--blue-bg',
  onAccent:'--on-accent',hatch:'--hatch'};
/* 标签配色：按色相环均匀取色，保证丰富且互不重复。
   色相从 8° 起（避开正红），共 N 个色位；紫色只占其中一个色位，不会成片出现。 */
var TAG_HUES=[8,34,52,78,140,168,196,214,236,262,292,322];
function hslHex(h,s,l){
  var a=s*Math.min(l,1-l);
  var f=function(n){var k=(n+h/30)%12;return l-a*Math.max(-1,Math.min(k-3,9-k,1));};
  return r2h([f(0)*255,f(8)*255,f(4)*255]);
}
function tagColors(sc,v,m){
  if(sc&&sc.id==='black'){
    var grades=[
      {bg:'#000000',fg:'#ffffff',bd:'#737373'},
      {bg:'#262626',fg:'#ffffff',bd:'#8a8a8a'},
      {bg:'#3d3d3d',fg:'#ffffff',bd:'#a3a3a3'},
      {bg:'#e5e5e5',fg:'#000000',bd:'#ffffff'},
      {bg:'#bfbfbf',fg:'#000000',bd:'#e5e5e5'},
      {bg:'#ffffff',fg:'#000000',bd:'#ffffff'}
    ];
    var out={};
    TAG_HUES.forEach(function(h,i){out['h'+i]=grades[i%grades.length];});
    out.neutral={bg:'#262626',fg:'#ffffff',bd:'#666666'};
    return out;
  }
  var dark=(m==='dark');
  // 饱和度/亮度：浅色模式用偏亮的底 + 深的字；深色模式反过来
  var mk=function(h){
    var fg=hslHex(h,dark?0.72:0.78,dark?0.74:0.30);
    var bg=hslHex(h,dark?0.45:0.85,dark?0.20:0.90);
    var bd=hslHex(h,dark?0.40:0.55,dark?0.32:0.74);
    return {bg:bg,fg:fg,bd:bd};
  };
  var out={};
  TAG_HUES.forEach(function(h,i){out['h'+i]=mk(h);});
  out.neutral={bg:mix(v.card,v.sub,dark?0.22:0.14),fg:v.ink,bd:mix(v.card,v.sub,dark?0.40:0.28)};
  return out;
}
var CUR={sc:SCHEMES[0],v:null,m:'light',tags:[],light:'apple',dark:'apple'};
var SIB={};
function readPair(){
  var p={light:'apple',dark:'apple'},raw=null;
  try{raw=localStorage.getItem('pd_scheme_pair');}catch(e){}
  if(raw){
    try{
      var o=JSON.parse(raw);
      if(o&&o.light&&byId(o.light)&&byId(o.light).id===o.light)p.light=o.light;
      if(o&&o.dark&&byId(o.dark)&&byId(o.dark).id===o.dark)p.dark=o.dark;
    }catch(e){}
    return p;
  }
  var old=null;try{old=localStorage.getItem('pd_scheme');}catch(e){}
  if(old){
    var os=byId(old);
    if(!os.preset){
      var onm=nativeMode(os);p[onm]=os.id;
      var osib=SIB[os.id];if(osib)p[onm==='dark'?'light':'dark']=osib;
    }
  }
  return p;
}
function savePair(p){try{localStorage.setItem('pd_scheme_pair',JSON.stringify(p));localStorage.removeItem('pd_scheme');}catch(e){}}
function apply(){
  var m=mode(),p=readPair(),sc=byId(m==='dark'?p.dark:p.light);
  if(!sc.preset&&nativeMode(sc)!==m)sc=byId('apple');
  var v=vars(sc,m),st=document.documentElement.style;
  for(var k in KEY)st.setProperty(KEY[k],v[k]);
  document.documentElement.setAttribute('data-scheme',sc.id);
  document.documentElement.setAttribute('data-tone',m);
  CUR={sc:sc,v:v,m:m,tags:tagColors(sc,v,m),light:p.light,dark:p.dark};
  var mt=document.getElementById('themeMeta');if(mt)mt.setAttribute('content',v.bg);
  if(window.PD_onScheme)window.PD_onScheme();
}
/* 标签语义分类：按内容归类到固定颜色，避免随机撞色，也避开「红色」这类容易误读的配色。
   顺序即优先级；每项第三个值是调色板下标。 */
/* 语义分类：每个类别用不同主色，同类标签在组内轮换，尽量不撞色 */
var TAG_RULES=[
  ['win',['windows','win','win10','win11','winserver'],4],
  ['mac',['macos','mac','osx','apple','macbook','imac'],5],
  ['linux',['linux','ubuntu','debian','centos','rhel','tencentos','alinux','armbian','openwrt','archlinux','fedora','proxmox','synology','群晖','rockylinux','almalinux','kalilinux','nixos','manjaro','linuxmint','opensuse','gentoo','raspbian','树莓派','raspberrypi','android'],6],
  ['rdp',['rdp','远程桌面','vnc','telnet'],12],
  ['ssh',['ssh','sftp','ftp','smb','samba','nfs'],13],
  ['web',['http','https','web','api','nginx','网关','frp','frps','frpc','内网穿透','vpn','wireguard'],11],
  ['city',['昆明','北京','上海','广州','深圳','杭州','成都','武汉','西安','南京','重庆','天津','苏州','长沙','郑州','青岛','大连','厦门','济南','福州','合肥'],3],
  ['place',['办公室','家','家里','公司','书房','卧室','客厅','宿舍','机房','idc','公网','内网','局域网','外网','互联网','wan','lan'],12],
  ['cpu',['intel','amd','arm','arm64','x86','nvidia','gpu','cpu','amlogic','内存','硬盘','ssd','nvme'],11],
  ['perf',['高性能','低性能','中性能'],3],
  ['form',['台式机','笔记本','小主机','服务器','主机','nas','显示器','音箱','有线网','无线网','有线','无线','wifi'],5],
  ['cloud',['腾讯云','阿里云','aws','azure','gcp','华为云','天翼云','cvm','ecs','vps','云','云主机','腾讯','阿里'],13],
  ['role',['数据库','mysql','postgresql','redis','docker','k8s','kubernetes','存储','备份','监控','下载','影音','游戏','办公','开发','测试','生产','准生产'],6]
];
/* 每个语义类别固定一个色相下标（对应 TAG_HUES），各类互不重复 */
var TAG_PAL={win:1,mac:8,linux:6,rdp:7,ssh:4,web:9,city:2,place:0,cpu:3,perf:10,form:5,cloud:11,role:1};
function normTagKey(t){return String(t||'').toLowerCase().replace(/[\s\-_]/g,'');}
function tagCategory(t){
  var k=normTagKey(t);
  for(var i=0;i<TAG_RULES.length;i++){
    var list=TAG_RULES[i][1];
    for(var j=0;j<list.length;j++){if(k===normTagKey(list[j]))return TAG_RULES[i][0];}
  }
  return '';
}
function hashIdx(t,n){var h=0,x=String(t||'');for(var i=0;i<x.length;i++)h=(h*31+x.charCodeAt(i))%100003;return n>0?h%n:0;}
function tagStyle(t){
  var cat=tagCategory(t);
  var c;
  if(cat&&TAG_PAL[cat]!==undefined&&CUR.tags['h'+TAG_PAL[cat]])c=CUR.tags['h'+TAG_PAL[cat]];
  else if(CUR.tags['h0'])c=CUR.tags['h'+hashIdx(t,TAG_HUES.length)];
  else c=CUR.tags.neutral;
  return 'background:'+c.bg+';color:'+c.fg+';border-color:'+c.bd;
}
function nativeMode(sc){return sc.preset?'system':(lum(sc.bg)<0.5?'dark':'light');}
function setScheme(id){
  var sc=byId(id),p=readPair(),nm=nativeMode(sc);
  if(sc.preset){
    // 季节色自带 light/dark 两套变量：两种模式都指向它，避免切模式时「受上一个主题影响」
    p.light=sc.id;p.dark=sc.id;
  }
  else{
    p[nm]=sc.id;
    var sib=SIB[sc.id];if(sib)p[nm==='dark'?'light':'dark']=sib;
  }
  savePair(p);
  if(!sc.preset&&mode()!==nm){
    try{localStorage.setItem('pd_theme',nm);}catch(e){}
    document.documentElement.setAttribute('data-theme',nm);
  }
  apply();
}
try{var _pt=localStorage.getItem('pd_theme');document.documentElement.setAttribute('data-theme',(_pt==='light'||_pt==='dark')?_pt:'system');}catch(e){document.documentElement.setAttribute('data-theme','system');}
apply();
window.PDS={SCHEMES:SCHEMES,apply:apply,setScheme:setScheme,tagStyle:tagStyle,native:nativeMode,nativeVars:function(sc){var m=nativeMode(sc);return vars(sc,m==='system'?'light':m);},cur:function(){return CUR;}};
})();
</script>
<script src="https://cdn.jsdelivr.net/npm/lucide@0.468.0/dist/umd/lucide.min.js"></script>
<style>
:root{color-scheme:light dark;--bg:#f2f2f7;--card:#fff;--ink:#1c1c1e;--sub:#6e6e73;--line:#e3e3e8;
--blue:#007aff;--green:#34c759;--orange:#ff9500;--red:#ff3b30;--green-bg:rgba(52,199,89,.12);--red-bg:rgba(255,59,48,.11);--orange-bg:rgba(255,149,0,.13);--blue-bg:rgba(0,122,255,.10);
--tl-up:#2ed8a0;--tl-down:#ff6f91}
:root{--reg:var(--blue)}
:root[data-scheme="black"]{--reg:#a3a3a3}
:root[data-theme="light"]{color-scheme:light}
@media(prefers-color-scheme:dark){:root:not([data-theme="light"]){--bg:#181818;--card:#252526;--ink:#f5f5f7;--sub:#9d9d9d;--line:#3c3c3c;--blue:#0a84ff;--green:#30d158;--orange:#ff9f0a;--red:#ff453a;--green-bg:rgba(48,209,88,.15);--red-bg:rgba(255,69,58,.15);--orange-bg:rgba(255,159,10,.15);--blue-bg:rgba(10,132,255,.16);--tl-up:#3be3ae;--tl-down:#ff7d9c}}
:root[data-theme="dark"]{color-scheme:dark;--bg:#181818;--card:#252526;--ink:#f5f5f7;--sub:#9d9d9d;--line:#3c3c3c;--blue:#0a84ff;--green:#30d158;--orange:#ff9f0a;--red:#ff453a;--green-bg:rgba(48,209,88,.15);--red-bg:rgba(255,69,58,.15);--orange-bg:rgba(255,159,10,.15);--blue-bg:rgba(10,132,255,.16);--tl-up:#3be3ae;--tl-down:#ff7d9c}
:root[data-theme="system"]{color-scheme:light dark}
*{box-sizing:border-box;scrollbar-width:thin;scrollbar-color:rgba(128,128,128,.42) transparent;touch-action:manipulation}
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
.theme-opt.on{background:var(--blue);color:var(--on-accent)}
.theme-opt svg{width:14px;height:14px;stroke-width:2}
.desc-wrap{position:relative}
.desc-wrap input{padding-right:52px!important}
.desc-count{position:absolute;right:10px;top:50%;transform:translateY(-50%);font-size:10.5px;color:var(--sub);pointer-events:none}
.desc-count.over{color:var(--red);font-weight:700;animation:blink .4s 3}
@keyframes blink{50%{opacity:.25}}
.name-err{font-size:11px;color:var(--red);margin-top:4px;min-height:0}
.created-at{font-size:10px;color:var(--sub);margin-top:4px;line-height:1.4}
.dev-id{font-family:ui-monospace,Consolas,Menlo,monospace;font-size:10px;letter-spacing:.2px}
.inline-field{display:flex;align-items:center;gap:8px;padding:6px 0;border-bottom:1px solid var(--line);cursor:text;font-size:12.5px;min-height:28px}
.inline-field span{flex:1;min-width:0;overflow-x:auto;overflow-y:hidden;white-space:nowrap;scrollbar-width:none;-ms-overflow-style:none;-webkit-overflow-scrolling:touch}
.inline-field span.empty{color:var(--sub)}
.inline-field svg{width:12px;height:12px;color:var(--sub);flex:0 0 auto;opacity:.6}
.inline-field:hover{border-bottom-color:var(--blue)}
.inline-field:hover svg{opacity:1;color:var(--blue)}
.modal .inline-edit input{font-size:12.5px}
.twocol{display:flex;gap:10px;align-items:flex-start}
.twocol>div{flex:1;min-width:0}
.twocol .lhint{font-size:11px;color:var(--sub);margin-top:3px;line-height:1.35}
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
.btn{background:var(--blue);color:var(--on-accent);border:0;border-radius:9px;padding:8px 13px;font-size:13px;cursor:pointer;font-weight:600;white-space:nowrap;display:inline-flex;align-items:center;gap:6px}
.btn:hover{opacity:.9}.btn.ghost{background:transparent;color:var(--blue)}
.btn:disabled{opacity:.45;cursor:not-allowed;pointer-events:none}
.btn.danger{background:var(--red)}
.btn.danger-soft{background:var(--red-bg);color:var(--red)}
.btn.success{background:var(--green);color:var(--on-accent)}
.btn.success:disabled{background:var(--green-bg);color:var(--green);opacity:.65}
.btn.muted{background:var(--line);color:var(--sub);opacity:1;cursor:default}
.btn.sm{padding:6px 11px;font-size:12px}
button:focus{outline:none}
button:focus-visible{outline:2px solid var(--blue);outline-offset:2px}
.cards{display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,420px));gap:10px;flex:1;min-height:0;grid-auto-rows:276px;align-content:start;overflow-y:auto;padding-right:2px;justify-content:start;width:100%}
.cards[data-timeline="both"]{grid-auto-rows:312px}
.card{position:relative;isolation:isolate;background:var(--card);border-radius:12px;padding:11px 13px;display:flex;flex-direction:column;min-height:0;overflow:hidden}
.card-head{display:flex;justify-content:space-between;align-items:center;gap:6px}
.card-name{font-size:15px;font-weight:700;line-height:1.3;overflow:hidden;text-overflow:ellipsis;white-space:nowrap;cursor:pointer;flex:0 1 auto;min-width:0}
.card-name:hover{opacity:.8}
.timeline{position:relative;isolation:isolate;height:12px;border-radius:4px;overflow:hidden;background:var(--line);margin-top:8px;flex-shrink:0}
.tl-seg{position:absolute;top:0;bottom:0;min-width:1px}
.tl-seg.up{background:var(--tl-up)}
.tl-seg.down{background:var(--tl-down)}
.tl-seg.register{background:var(--reg)}
.tl-seg.unknown{background:var(--line)}
.tl-seg.inferred{background-image:repeating-linear-gradient(135deg,var(--hatch) 0 4px,transparent 4px 8px)}
.tl-legend{display:flex;justify-content:space-between;gap:8px;font-size:10px;color:var(--sub);margin-top:3px;opacity:.85}
.tl-legend span:last-child{overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.badge{display:inline-flex;align-items:center;gap:5px;font-size:11.5px;font-weight:600;padding:4px 7px;border-radius:999px;white-space:nowrap;flex-shrink:0;border:0;background:transparent;font-family:inherit;cursor:pointer;color:var(--sub)}
.badge svg{width:16px;height:16px;flex-shrink:0}
/* PC：图标 + 文字；移动端：只留图标 */
.badge .bt{display:inline}
@media(max-width:640px){.badge .bt{display:none}.badge{padding:4px}}
.badge.up{color:var(--green)}.badge.down{color:var(--red)}
.badge.new,.badge.late{color:var(--orange)}
/* 状态区分：左侧一条 3px 状态色细条，卡片底保持原色，克制不抢眼 */
.card::before{content:'';position:absolute;left:0;top:0;bottom:0;width:3px;background:transparent}
.card[data-st="up"]::before{background:var(--green)}
.card[data-st="late"]::before{background:var(--orange)}
.card[data-st="down"]::before{background:var(--red)}
.card[data-st="new"]::before{background:var(--orange)}
/* 离线卡片整体「退下去」：内容区降透明度 + 时间线去饱和。
   用 --dim 变量逐层施加，而不是整卡 opacity —— 整卡 opacity 会连左侧红条和
   状态徽标一起压淡，反而把「这台离线」这个最关键的信号也削弱了。
   保留原色的只有两处：左侧 3px 红条、右上角状态徽标。
   历史绿段经 grayscale 后变成灰绿，不再是一条抢眼的大绿条。 */
.card{--dim:1}
.card[data-st="down"]{--dim:.55}
.card[data-st="down"]>*{opacity:var(--dim);transition:opacity .2s}
.card[data-st="down"]>.card-head{opacity:1}
.card[data-st="down"]>.card-head>*{opacity:var(--dim);transition:opacity .2s}
.card[data-st="down"]>.card-head>.badge{opacity:1}
.card[data-st="down"]::before{opacity:1}
.card[data-st="down"] .timeline{filter:grayscale(.85)}
.card[data-st="down"] .card-name,.card[data-st="down"] .meta{color:var(--sub)}
/* 悬停或键盘聚焦时恢复正常，方便细读历史动态 */
.card[data-st="down"]:hover,.card[data-st="down"]:focus-within{--dim:1}
.card[data-st="down"]:hover .timeline,.card[data-st="down"]:focus-within .timeline{filter:none}
.tags::-webkit-scrollbar,.url-text::-webkit-scrollbar,.inline-field span::-webkit-scrollbar{display:none}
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
.bars{margin-top:8px;padding-top:0;min-height:0;overflow:hidden}
.bars-label{font-size:11px;color:var(--sub);margin-bottom:4px;display:flex;align-items:center;justify-content:space-between}
.mini-btn{background:none;border:0;padding:0;cursor:pointer;color:var(--sub);display:flex;align-items:center;position:relative}
.mini-btn:hover{color:var(--ink)}
.mini-btn svg{width:14px;height:14px;stroke-width:2}

.bar{display:flex;align-items:center;gap:6px;font-size:11px;margin:2px 0;font-variant-numeric:tabular-nums;color:var(--sub)}
.bar .dot{width:6px;height:6px;border-radius:50%;flex-shrink:0}
.bar .dot.up{background:var(--green)}
.bar .dot.down{background:var(--red)}
.bar .dot.reg{background:var(--reg)}
.bar .t{flex:0 0 auto;white-space:nowrap}
.bar .ev{flex:1;overflow:hidden;text-overflow:ellipsis;white-space:nowrap;margin-left:2px}
.bar .d{flex-shrink:0}
.bar.up .ev{color:var(--green)}
.bar.down .ev{color:var(--red)}
.bar.reg .ev{color:var(--reg)}
.bar .d.ongoing{color:var(--orange)}
.bar.old{opacity:.45}
.bar.old .ev{color:var(--sub)}
.bar.old .dot.up{background:var(--green)}
.bar.old .dot.down{background:var(--red)}
.bar.old .dot.reg{background:var(--reg)}
.nohistory{font-size:11px;color:var(--sub);opacity:.65;margin-top:auto}
.card-foot{display:flex;justify-content:flex-end;align-items:center;gap:4px;margin-top:5px;flex-shrink:0}
.card-head .iconbtn{width:28px;height:28px;background:transparent;margin-left:2px}
.os-ic{display:inline-flex;width:17px;height:17px;flex-shrink:0;color:var(--sub)}
.os-ic svg{width:100%;height:100%;fill:currentColor;display:block}
.card-head .card-fold{flex:1 1 auto;min-width:16px;height:28px;margin:0;padding:0;border:0;background:transparent;border-radius:8px;cursor:pointer;-webkit-tap-highlight-color:transparent;outline:none;-webkit-appearance:none;appearance:none;touch-action:manipulation}
.card-head .card-fold:focus-visible{box-shadow:0 0 0 2px var(--blue)}
.card-head .card-fold .fold-ip{font-size:10.5px;font-weight:400;color:var(--sub);opacity:.8;letter-spacing:.2px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;user-select:none;-webkit-user-select:none;cursor:pointer}
@media (hover:hover) and (pointer:fine){.card-head .card-fold:hover{background:var(--bg)}}
.card-head .iconbtn::after{content:'';position:absolute;inset:-6px}
.cards.reorder .card-head .iconbtn:not(.card-fold){display:none}
/* 自定义排序：整张卡片可拖动。抓手在卡片 foot 左侧，拖拽时高亮目标位置 */
.cards.reorder .card{cursor:grab}
.cards.reorder .card.dragging{opacity:.45;cursor:grabbing}
.cards.reorder .card.drag-over{box-shadow:0 0 0 2px var(--blue),0 6px 18px rgba(0,0,0,.14)}
.drag-handle{display:inline-flex;align-items:center;justify-content:center;width:18px;height:18px;color:var(--sub);cursor:grab;flex-shrink:0}
.drag-handle svg{width:14px;height:14px;stroke-width:2}
.cards.reorder .card-foot{justify-content:space-between}
/* REORDER 下禁止文本选择，并让 .tags / .timeline 等可滚动、可交互子元素不抢走拖拽：
   在 overflow-x:auto 的容器上按下拖动，浏览器会优先做滚动/选字，从而取消 HTML5 drag。 */
.cards.reorder .card{-webkit-user-select:none;user-select:none}
.cards.reorder .card .tags{overflow-x:hidden;pointer-events:none}
.cards.reorder .card .timeline,.cards.reorder .card .bars,.cards.reorder .card .tag{pointer-events:none}
.cards.reorder .card .card-head .badge{pointer-events:none}
.card.collapsed{align-self:start;min-height:0}
.card.collapsed .tags,.card.collapsed .timeline,.card.collapsed .tl-legend,.card.collapsed .bars,.card.collapsed .nohistory,.card.collapsed .card-head .iconbtn:not(.card-fold){display:none}
.card-fold i,.card-fold svg.lucide{display:none}
.card.collapsed .card-foot{margin-top:6px}
.seg{display:inline-flex;background:var(--card);border:1px solid var(--line);border-radius:9px;padding:2px;gap:2px;flex-shrink:0}
.seg-opt{display:inline-flex;align-items:center;gap:5px;border:0;background:transparent;color:var(--sub);font:inherit;font-size:13px;padding:6px 10px;border-radius:7px;cursor:pointer;white-space:nowrap;min-height:32px}
.seg-opt svg{width:14px;height:14px;flex-shrink:0}
.seg-opt.on{background:var(--blue);color:var(--on-accent)}
.foot{flex-shrink:0;text-align:center;font-size:11px;color:var(--label-3,var(--sub));opacity:.6;padding:6px 0 2px}
.overlay{position:fixed;inset:0;background:rgba(0,0,0,.4);backdrop-filter:blur(12px);display:flex;align-items:center;justify-content:center;padding:20px;opacity:0;visibility:hidden;transition:opacity .18s,visibility .18s;z-index:10;overscroll-behavior:contain}
.overlay.open{opacity:1;visibility:visible}
html.modal-open,html.modal-open body{overflow:hidden;touch-action:none}
html.modal-open .overlay.open{touch-action:none}
html.modal-open .overlay.open .modal{touch-action:auto}
.modal{background:var(--card);border-radius:16px;padding:20px 22px;width:100%;max-width:480px;max-height:88vh;overflow:auto;overscroll-behavior:contain;-webkit-overflow-scrolling:touch;transform:scale(.96);transition:transform .2s cubic-bezier(.2,.8,.2,1)}
.overlay.open .modal{transform:scale(1)}
.modal.login-modal{position:relative;overflow-x:hidden}
.modal h2{font-size:18px;font-weight:700;margin:0 0 3px}
.modal .desc{font-size:13px;color:var(--sub);margin:0 0 12px}
.modal-head{display:flex;align-items:flex-start;justify-content:space-between;gap:12px}
#editOverlay .modal{padding:16px}
@media(max-width:640px){#editOverlay .modal,#histOverlay .modal{padding:16px}}
.edit-modal{padding:16px}
.ed-head{margin-bottom:12px}
.ed-head .desc{margin:2px 0 0}
.ed-card{background:var(--bg);border:1px solid var(--line);border-radius:12px;padding:10px 12px;margin-bottom:10px}
.ed-title{font-size:11px;color:var(--sub);margin-bottom:6px}
.ed-sub{font-size:11.5px;color:var(--sub);margin-bottom:5px}
.ed-sub label{margin:0;font-size:inherit;color:inherit}
.ed-kv{display:flex;align-items:center;gap:10px;padding:8px 0;border-bottom:1px solid var(--line)}
.ed-kv:last-of-type{border-bottom:0}
.ed-k{flex:0 0 72px;font-size:12px;color:var(--sub)}
.ed-v{flex:1;min-width:0}
.edit-modal .inline-field{border-bottom:0;padding:0;min-height:24px}
.edit-modal .inline-field:hover{border-bottom:0}
.edit-modal .inline-edit input{font-size:12.5px;padding:6px 8px}
.ed-urlbox{display:flex;align-items:center;gap:4px;background:var(--card);border:1px solid var(--line);border-radius:8px;padding:5px 6px 5px 9px;margin-bottom:10px}
.ed-urlbox .iconbtn{flex-shrink:0;margin:0}
.ed-urlbox .url-text{font-size:11.5px}
.edit-modal .twocol{gap:10px}
.edit-modal .twocol input{margin-top:0}
.edit-modal .twocol .lhint{margin-left:0;margin-top:3px}
.edit-modal .hb-head{margin:0 0 6px}
.edit-modal .hb-title{font-size:11.5px;color:var(--sub)}
.edit-modal .hb-code{margin:0}
.edit-modal .created-at{font-size:10px;color:var(--sub);margin-top:4px;padding-top:0}
.edit-modal .actions{margin-top:2px;padding-top:2px;justify-content:flex-start}
.ed-foot .btn{margin:0}
.modal-head>div{min-width:0}
.modal-head .iconbtn{flex-shrink:0;margin:-4px -6px 0 0}
.modal label{display:block;font-size:12px;color:var(--sub);margin:10px 0 4px}
.modal input{width:100%;padding:8px 10px;border:1px solid var(--line);border-radius:8px;background:var(--bg);color:var(--ink);font:inherit;font-size:12.5px;outline:none}
.modal input:focus{border-color:var(--blue);box-shadow:0 0 0 3px var(--blue-bg)}
.modal select{width:100%;padding:8px 10px;border:1px solid var(--line);border-radius:8px;background:var(--bg);color:var(--ink);font:inherit;font-size:12.5px;outline:none}
.set-pane select{padding:7px 9px;border:1px solid var(--line);border-radius:8px;background:var(--bg);color:var(--ink);font:inherit;font-size:12.5px}
.modal textarea{width:100%;padding:8px 10px;border:1px solid var(--line);border-radius:8px;background:var(--bg);color:var(--ink);font:inherit;font-size:12.5px;resize:vertical}
.url-text{flex:1;min-width:0;font-family:ui-monospace,Consolas,Menlo,monospace;font-size:12.5px;color:var(--sub);white-space:nowrap;overflow-x:auto;overflow-y:hidden;scrollbar-width:none;-ms-overflow-style:none;-webkit-overflow-scrolling:touch;user-select:text}
.modal .actions{display:flex;justify-content:flex-end;gap:8px;margin-top:14px;flex-wrap:wrap}
.urlrow{display:flex;gap:5px;align-items:center;margin-top:4px}
.linkbox{flex:1;background:var(--bg);border:1px solid var(--line);border-radius:8px;padding:8px 10px;font:12px/1.5 ui-monospace,Consolas,monospace;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;user-select:all;cursor:pointer}
.err{color:var(--red);font-size:12.5px;margin-top:8px}
.err:empty{display:none}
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
.hb-wrap{display:block;margin-top:12px}
.hb-head{display:flex;align-items:center;justify-content:space-between;gap:10px;margin-bottom:6px}
.hb-title{font-size:12.5px;font-weight:600;color:var(--ink)}
.hb-code{background:var(--bg);border:1px solid var(--line);border-radius:8px;padding:10px;margin:0;font:11.5px/1.55 ui-monospace,Consolas,Menlo,monospace;white-space:pre;overflow-x:auto;max-height:200px;overflow-y:auto;color:var(--ink)}
.req{color:var(--red);font-weight:700}
.hist-modal{max-width:620px;padding:0;display:flex;flex-direction:column;max-height:80vh}
.hist-head{padding:16px 16px 12px;border-bottom:1px solid var(--line);display:flex;align-items:center;justify-content:space-between}
.hist-head h2{font-size:18px;font-weight:700;margin:0;line-height:1.3}
.hist-head .desc{margin:2px 0 0}
.hist-body{display:flex;gap:16px;padding:16px 20px;overflow:hidden;min-height:0;flex:1}
.hist-cal{flex:0 0 auto;align-self:flex-start}
/* 右侧记录独立滚动：日历保持不动，日期标题 sticky 固定在顶部。
   高度按约 8 条记录设定，超出部分下滑查看，不再把弹窗撑大。 */
.hist-list{flex:1;min-width:0;min-height:0;overflow-y:auto;overscroll-behavior:contain;scrollbar-gutter:stable;max-height:min(220px,42vh)}
.hist-day-title{position:sticky;top:0;z-index:1;background:var(--card);padding:2px 0 6px;margin:0}
.cal-month{display:flex;align-items:center;justify-content:space-between;font-size:13px;font-weight:600;margin-bottom:6px}
.cal-nav{background:var(--bg);border:0;border-radius:6px;width:24px;height:24px;cursor:pointer;color:var(--ink);display:flex;align-items:center;justify-content:center}
.cal-nav:disabled{opacity:.3;cursor:default}
.cal-grid{display:grid;grid-template-columns:repeat(7,28px);gap:3px}
.cal-dow{font-size:10px;color:var(--sub);text-align:center}
.cal-day{width:28px;height:28px;border:0;background:transparent;color:var(--sub);border-radius:7px;font-size:12px;cursor:default;text-align:center;position:relative}
.cal-day.has{background:var(--blue-bg);color:var(--blue);font-weight:600;cursor:pointer}
.cal-day.has:hover{background:var(--blue);color:var(--on-accent)}
.cal-day.sel{background:var(--blue)!important;color:var(--on-accent)!important}
.hist-day-title{font-size:13px;font-weight:600;margin-bottom:8px}
.hist-err{font-size:12px;color:var(--sub);padding:12px 0}
.popconfirm{position:fixed;z-index:30;background:var(--card);border:1px solid var(--line);border-radius:12px;box-shadow:0 8px 28px rgba(0,0,0,.18);padding:14px 16px;width:280px;display:none}
.sort-bar{display:none;align-items:center;gap:8px;margin-bottom:8px;flex-shrink:0}
.sort-chip{background:var(--card);border:1px solid var(--line);border-radius:9px;padding:0 12px;min-height:36px;display:inline-flex;align-items:center;gap:7px;font:inherit;font-size:13px;color:var(--ink);cursor:pointer;flex-shrink:0}
.sort-chip .lbl{color:var(--sub)}
.sort-chip i{width:15px;height:15px}
.sort-bar .hint{font-size:12px;color:var(--sub);flex:1;min-width:0;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.sort-bar .btn{margin-left:auto;flex-shrink:0}
.sortmenu{position:fixed;z-index:31;background:var(--card);border:1px solid var(--line);border-radius:12px;box-shadow:0 8px 28px rgba(0,0,0,.18);padding:5px;min-width:186px;display:none}
.sortmenu.open{display:block}
.sort-row{display:flex;align-items:center;gap:2px}
.sort-row>button{flex:1;min-width:0;display:flex;align-items:center;gap:8px;background:none;border:0;border-radius:8px;padding:7px 8px;min-height:36px;font:inherit;font-size:13px;color:var(--ink);cursor:pointer;text-align:left}
.sort-row>button:hover{background:var(--bg)}
.sort-row>button[aria-checked="true"]{background:var(--blue-bg);color:var(--blue);font-weight:600}
.sort-row .mi{width:14px;height:14px;flex-shrink:0;color:var(--sub)}
.sort-row>button[aria-checked="true"] .mi{color:var(--blue)}
.sort-row .dirbtn{flex:0 0 auto;width:28px;height:28px;display:flex;align-items:center;justify-content:center;background:none;border:0;border-radius:6px;color:var(--sub);cursor:pointer;padding:0}
.sort-row .dirbtn:hover{background:var(--bg);color:var(--ink)}
.sort-row .dirbtn svg{width:14px;height:14px}
.sortmenu .sep{height:1px;background:var(--line);margin:5px 4px}
.cards.reorder .card-name{pointer-events:none;cursor:default}
.card-foot .iconbtn[disabled]{opacity:.28;cursor:default}
.popconfirm.open{display:block}
.popconfirm .pc-title{font-size:13.5px;font-weight:700;margin-bottom:4px}
.popconfirm .pc-body{font-size:12px;color:var(--sub);margin-bottom:12px;line-height:1.55}
.popconfirm .pc-actions{display:flex;justify-content:flex-end;gap:6px}
.settings-modal{max-width:760px;padding:0;display:flex;flex-direction:column;height:min(560px,86vh)}
.set-head{padding:14px 16px 12px;border-bottom:1px solid var(--line);display:flex;align-items:center}
.set-head h2{line-height:1.3;margin:0}
.modal-head h2{line-height:1.3;margin:0}
.set-head .iconbtn{width:28px;height:28px}
.set-head h2{font-size:18px;font-weight:700;margin:0}
.set-head .iconbtn{margin-left:auto;flex-shrink:0}
.set-body{display:flex;flex:1;min-height:0}
.set-nav{width:150px;flex-shrink:0;border-right:1px solid var(--line);padding:12px 10px;overflow:auto}
.set-nav-item{display:flex;align-items:center;gap:9px;padding:10px 11px;border:0;background:transparent;width:100%;text-align:left;border-radius:8px;cursor:pointer;font:inherit;font-size:13px;color:var(--sub);margin-bottom:2px}
.set-nav-item:hover{background:var(--bg)}
.set-nav-item.active{background:var(--blue);color:var(--on-accent);font-weight:600}
.set-pane{flex:1;padding:20px 24px;overflow:auto;min-width:0}
.set-pane h3{font-size:17px;font-weight:700;margin:0 0 4px}
.set-pane .hint{font-size:13px;color:var(--label-3,var(--sub));opacity:.85;margin:0 0 18px}
.set-row{display:flex;justify-content:space-between;align-items:center;gap:16px;padding:12px 0;border-bottom:1px solid var(--line)}
.set-row>div:first-child{flex:1 1 0;min-width:0}
.set-row.nowrap{flex-wrap:nowrap}
.set-row>.btn,.set-row>.iconbtn,.set-row>.sw,.set-row>.seg{flex-shrink:0}
.set-row .k{font-size:14px;font-weight:600}
.set-row .k{white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.set-row>div:first-child{min-width:0;flex:1 1 0}
.set-row .d{white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.set-row .seg{flex-shrink:0}
.set-row select,.set-row input:not([type=checkbox]){width:190px;flex:0 0 190px;max-width:190px;min-width:0}
.set-row input[type=number]{width:96px;flex:0 0 96px}
.set-row input.wide{width:290px;flex:0 1 290px;max-width:100%}
.sNew-wrap{display:flex;align-items:center;gap:10px;flex-shrink:0}
.sNew-wrap input{flex:0 0 190px;width:190px}
.sNew-wrap input.wide{flex:0 0 290px;width:290px}
.sNew-wrap .btn{margin-top:0;white-space:nowrap;flex-shrink:0}
.add-form .set-row{border-bottom:1px solid var(--line)}
.add-form .add-result{font-size:12px;line-height:1.6;padding:8px 0 2px}
.add-form .add-result.ok{color:var(--green)}
.add-form .add-result.bad{color:var(--red)}
.add-form .add-success{margin-top:10px;padding:12px;border:1px solid var(--green);border-left-width:4px;border-radius:10px;background:var(--green-bg)}
.add-success-head{display:flex;align-items:center;gap:8px;font-size:14px;font-weight:700;color:var(--green)}
.add-success-head svg{width:16px;height:16px;flex-shrink:0}
.add-success-name{margin:8px 0 6px;font-size:13px;color:var(--ink);word-break:break-all}
.add-success-url{display:block;box-sizing:border-box;width:100%;margin:0 0 10px;font:11px ui-monospace,Consolas,monospace;color:var(--sub);background:var(--bg);border:1px solid var(--line);border-radius:8px;padding:8px 10px;white-space:nowrap;overflow-x:auto}
.add-success-actions{display:flex;gap:8px;flex-wrap:wrap}
.add-success-actions .btn{margin-top:0}
.set-group .add-form .set-row:last-of-type{border-bottom:1px solid var(--line)}
.path-val{text-align:right;background:transparent;border:0;padding:2px 4px;border-radius:6px;cursor:pointer;color:inherit;font:11px ui-monospace,Consolas,monospace;color:var(--sub);white-space:nowrap;min-width:0;max-width:100%;overflow-x:auto;overflow-y:hidden;scrollbar-width:none;-ms-overflow-style:none;-webkit-overflow-scrolling:touch}
.path-val::-webkit-scrollbar{display:none}
.set-row.col .path-val{width:100%;text-align:left;display:block}
.set-group{border:1px solid var(--line);border-radius:12px;padding:12px 16px;margin-bottom:14px}
.set-group .sg-title{font-size:12px;font-weight:700;color:var(--sub);margin-bottom:4px}
.set-row.col{flex-direction:column;align-items:stretch;gap:8px}
.scheme-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(128px,1fr));gap:8px;width:100%}
.scheme-item{display:flex;flex-direction:column;gap:6px;align-items:stretch;padding:7px 8px;border:1px solid var(--line);border-radius:10px;background:var(--bg);color:var(--ink);cursor:pointer;text-align:left;font:inherit;min-height:44px}
.scheme-item.on{border-color:var(--blue);box-shadow:0 0 0 2px var(--blue-bg)}
.scheme-item:hover{border-color:var(--blue)}
.scheme-sw{display:grid;grid-template-columns:repeat(8,1fr);gap:2px;width:100%}
.scheme-sw i{display:block;height:9px;border-radius:2px}
.scheme-name{font-size:12px;font-weight:600;display:flex;align-items:center;justify-content:space-between;gap:6px;width:100%}
.scheme-title{white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.scheme-name .ck{width:14px;height:14px;color:var(--ck,var(--blue));opacity:0;flex-shrink:0}
.scheme-item.on .scheme-name .ck{opacity:1}
.set-group .set-row:last-child,.set-row.no-line{border-bottom:0}
.repo-link{display:inline-flex;align-items:center;justify-content:center;width:36px;height:36px;border-radius:9px;background:var(--bg);color:var(--ink);position:relative;margin-top:16px}
.repo-link:hover{opacity:.75}
.repo-link svg{width:20px;height:20px}
.set-actions{display:flex;justify-content:flex-end;gap:8px;margin-top:18px}
.about-card{background:var(--bg);border-radius:12px;padding:18px}
.about-hero{text-align:center;padding:8px 0 16px}
.about-icon{width:56px;height:56px;border-radius:14px;box-shadow:0 6px 18px rgba(0,0,0,.12)}
.about-title{font-size:22px;font-weight:700;letter-spacing:-.02em;margin-top:10px}
.about-ver{display:inline-block;font-size:12.5px;color:var(--sub);margin-top:3px}
.about-ver-link{text-decoration:none;padding:2px 9px;border-radius:999px;border:1px solid var(--line);background:var(--bg);cursor:pointer}
.about-ver-link:hover{border-color:var(--blue);color:var(--blue)}
.about-tagline{font-size:12px;color:var(--sub);opacity:.75;margin-top:4px}
.about-chips{display:flex;flex-wrap:wrap;justify-content:center;gap:6px;margin-top:10px}
.chip{font-size:11px;padding:3px 9px;border-radius:999px;background:var(--blue-bg);color:var(--blue);font-weight:600}
.about-stats{display:grid;grid-template-columns:repeat(3,1fr);gap:8px;margin-bottom:14px}
.about-stat{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:10px 8px;text-align:center}
.as-num{font-size:22px;font-weight:700;line-height:1.1;font-variant-numeric:tabular-nums}
.as-lbl{font-size:11.5px;color:var(--sub);margin-top:3px}
.about-list{display:flex;flex-direction:column;gap:9px;padding:4px 0}
.about-li{display:flex;align-items:flex-start;gap:9px;font-size:13px;line-height:1.5;color:var(--ink)}
.about-li svg{width:16px;height:16px;flex-shrink:0;color:var(--blue);margin-top:2px}
.about-repo{display:flex;align-items:center;justify-content:center;gap:8px;margin-top:12px;padding:10px;border-radius:10px;border:1px solid var(--line);color:var(--ink);text-decoration:none;font-size:13px;font-weight:600;background:var(--bg)}
.about-repo:hover{border-color:var(--blue);color:var(--blue)}
.about-repo svg{width:16px;height:16px;flex-shrink:0}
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
  .foot{margin-top:auto}
  .top{flex-wrap:wrap;gap:5px;row-gap:8px;margin-bottom:10px}
  .top>.spacer{display:none}
  .brand{flex-shrink:0;gap:6px;min-width:0}
  .brand h1{font-size:15px;white-space:nowrap;overflow:visible}
  .brand img{width:26px;height:26px}
  /* 移动端也显示设备统计：一行放下 3 组，字号压小以塞进 393px 宽度。
     放在 .top 第二行（flex-wrap 换行），不与品牌和按钮抢同一行。 */
  .stats{display:flex;order:9;flex-basis:100%;gap:5px;justify-content:flex-start}
  .stat{padding:3px 8px;border-radius:8px;gap:4px}
  .stat .num{font-size:15px}
  .stat .lbl{font-size:11px}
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
  .settings-modal{padding:0}
  .modal input,.modal textarea,.modal select,.set-pane select,.set-pane input{font-size:16px}
  .modal .inline-edit input,.inline-field,.url-text{font-size:16px}
  .modal .actions{gap:8px}
  .settings-modal{height:min(560px,90vh);height:min(560px,90dvh)}
  .set-body{flex-direction:column}
  .set-nav{width:100%;display:flex;gap:4px;padding:8px;overflow-x:auto;overflow-y:hidden;scrollbar-width:none;-ms-overflow-style:none;border-right:0;border-bottom:1px solid var(--line);flex-shrink:0}
  .set-nav::-webkit-scrollbar{display:none}
  .set-nav-item{width:auto;flex:1 1 0;min-width:0;justify-content:center;white-space:nowrap;padding:9px 6px;min-height:40px;margin-bottom:0;gap:5px;font-size:13px}
  .set-pane{padding:14px 16px}
  .set-row .d{white-space:normal}
  .set-row{flex-wrap:wrap;gap:8px}
  .set-row.nowrap{flex-wrap:nowrap}
  .set-row.nowrap .d{font-size:12px}
  .set-row.nowrap .btn{padding:6px 9px;font-size:12px}
  .set-row>input:not([type=checkbox]):not([type=number]){max-width:none;width:100%;flex-basis:100%}
  .set-row input.wide{width:100%;flex-basis:100%;max-width:none}
  .set-row select{width:100%;flex:0 0 100%;max-width:100%}
  .hist-modal{max-height:min(560px,90vh);max-height:min(560px,90dvh)}
  .hist-body{flex-direction:column;gap:12px;padding:12px 16px}
  .hist-cal{width:100%;display:flex;flex-direction:column;align-items:center}
  .cal-month{width:100%;max-width:336px;margin-bottom:8px}
  .cal-nav{width:40px;height:40px;border-radius:9px;font-size:16px}
  .cal-grid{grid-template-columns:repeat(7,1fr);max-width:336px;width:100%}
  .cal-day{width:auto;height:40px}
  .hist-list{width:100%}
  .about-grid{grid-template-columns:1fr}
  .popconfirm{width:min(280px,calc(100vw - 24px))}
  .top .theme-switch{display:none}
  .set-row .seg{width:100%;flex-basis:100%}
  .sNew-wrap{flex:1 1 100%;width:100%;gap:10px}
  .tagsearch{display:none}
  .sNew-wrap .btn{margin-top:0}
  .sNew-wrap input,.sNew-wrap input.wide{flex:1 1 auto!important;width:auto!important;min-width:0;max-width:none!important}
  .sNew-wrap .btn{flex-shrink:0}
  .seg-opt{flex:1}
  .sort-top{display:inline-flex}
  .sort-bar{display:none}
  .sort-bar.reorder{display:flex}
  .sort-bar.reorder .sort-chip{display:none}
  .sort-bar .hint{flex:1}
  .sort-chip{min-height:38px}
  .sortmenu{min-width:0;width:min(204px,calc(100vw - 24px))}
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
/* PC 卡片高度按内容实际所需取值：标题 28 + 标签 + 时间线 12 + 图例 14
   + 5 条动态（每条 17）+ 上下内边距 22 ≈ 162px。原先 276/312 是按 8 条动态估的，
   改为只显示 5 条后底部空出约 150px，这里收紧到刚好容纳 5 条。 */
@media(min-width:641px) and (min-height:481px){
  .cards,.cards[data-timeline="both"]{grid-auto-rows:max-content}
  .cards .card{min-height:148px}
  .cards[data-timeline="both"] .card{min-height:172px}
  .cards .card.collapsed{min-height:0}
}
@media(prefers-reduced-motion:reduce){*{transition:none!important}}
</style>
</head>
<body>
<!-- 系统类型图标：单色（跟随文字颜色），路径取自 Simple Icons（CC0-1.0），默认图标为自绘显示器 -->
<svg width="0" height="0" style="position:absolute" aria-hidden="true" focusable="false"><symbol id="os-windows" viewBox="0 0 24 24"><path transform="matrix(0.8333 0 0 0.8333 2.0 2.0)" d="M0,0H11.377V11.372H0ZM12.623,0H24V11.372H12.623ZM0,12.623H11.377V24H0Zm12.623,0H24V24H12.623"/></symbol><symbol id="os-macos" viewBox="0 0 24 24"><path transform="matrix(0.8333 0 0 0.8333 2.0 2.0)" d="M12.152 6.896c-.948 0-2.415-1.078-3.96-1.04-2.04.027-3.91 1.183-4.961 3.014-2.117 3.675-.546 9.103 1.519 12.09 1.013 1.454 2.208 3.09 3.792 3.039 1.52-.065 2.09-.987 3.935-.987 1.831 0 2.35.987 3.96.948 1.637-.026 2.676-1.48 3.676-2.948 1.156-1.688 1.636-3.325 1.662-3.415-.039-.013-3.182-1.221-3.22-4.857-.026-3.04 2.48-4.494 2.597-4.559-1.429-2.09-3.623-2.324-4.39-2.376-2-.156-3.675 1.09-4.61 1.09zM15.53 3.83c.843-1.012 1.4-2.427 1.245-3.83-1.207.052-2.662.805-3.532 1.818-.78.896-1.454 2.338-1.273 3.714 1.338.104 2.715-.688 3.559-1.701"/></symbol><symbol id="os-linux" viewBox="0 0 24 24"><path transform="matrix(0.8333 0 0 0.8333 2.0 2.0)" d="M12.504 0c-.155 0-.315.008-.48.021-4.226.333-3.105 4.807-3.17 6.298-.076 1.092-.3 1.953-1.05 3.02-.885 1.051-2.127 2.75-2.716 4.521-.278.832-.41 1.684-.287 2.489a.424.424 0 00-.11.135c-.26.268-.45.6-.663.839-.199.199-.485.267-.797.4-.313.136-.658.269-.864.68-.09.189-.136.394-.132.602 0 .199.027.4.055.536.058.399.116.728.04.97-.249.68-.28 1.145-.106 1.484.174.334.535.47.94.601.81.2 1.91.135 2.774.6.926.466 1.866.67 2.616.47.526-.116.97-.464 1.208-.946.587-.003 1.23-.269 2.26-.334.699-.058 1.574.267 2.577.2.025.134.063.198.114.333l.003.003c.391.778 1.113 1.132 1.884 1.071.771-.06 1.592-.536 2.257-1.306.631-.765 1.683-1.084 2.378-1.503.348-.199.629-.469.649-.853.023-.4-.2-.811-.714-1.376v-.097l-.003-.003c-.17-.2-.25-.535-.338-.926-.085-.401-.182-.786-.492-1.046h-.003c-.059-.054-.123-.067-.188-.135a.357.357 0 00-.19-.064c.431-1.278.264-2.55-.173-3.694-.533-1.41-1.465-2.638-2.175-3.483-.796-1.005-1.576-1.957-1.56-3.368.026-2.152.236-6.133-3.544-6.139zm.529 3.405h.013c.213 0 .396.062.584.198.19.135.33.332.438.533.105.259.158.459.166.724 0-.02.006-.04.006-.06v.105a.086.086 0 01-.004-.021l-.004-.024a1.807 1.807 0 01-.15.706.953.953 0 01-.213.335.71.71 0 00-.088-.042c-.104-.045-.198-.064-.284-.133a1.312 1.312 0 00-.22-.066c.05-.06.146-.133.183-.198.053-.128.082-.264.088-.402v-.02a1.21 1.21 0 00-.061-.4c-.045-.134-.101-.2-.183-.333-.084-.066-.167-.132-.267-.132h-.016c-.093 0-.176.03-.262.132a.8.8 0 00-.205.334 1.18 1.18 0 00-.09.4v.019c.002.089.008.179.02.267-.193-.067-.438-.135-.607-.202a1.635 1.635 0 01-.018-.2v-.02a1.772 1.772 0 01.15-.768c.082-.22.232-.406.43-.533a.985.985 0 01.594-.2zm-2.962.059h.036c.142 0 .27.048.399.135.146.129.264.288.344.465.09.199.14.4.153.667v.004c.007.134.006.2-.002.266v.08c-.03.007-.056.018-.083.024-.152.055-.274.135-.393.2.012-.09.013-.18.003-.267v-.015c-.012-.133-.04-.2-.082-.333a.613.613 0 00-.166-.267.248.248 0 00-.183-.064h-.021c-.071.006-.13.04-.186.132a.552.552 0 00-.12.27.944.944 0 00-.023.33v.015c.012.135.037.2.08.334.046.134.098.2.166.268.01.009.02.018.034.024-.07.057-.117.07-.176.136a.304.304 0 01-.131.068 2.62 2.62 0 01-.275-.402 1.772 1.772 0 01-.155-.667 1.759 1.759 0 01.08-.668 1.43 1.43 0 01.283-.535c.128-.133.26-.2.418-.2zm1.37 1.706c.332 0 .733.065 1.216.399.293.2.523.269 1.052.468h.003c.255.136.405.266.478.399v-.131a.571.571 0 01.016.47c-.123.31-.516.643-1.063.842v.002c-.268.135-.501.333-.775.465-.276.135-.588.292-1.012.267a1.139 1.139 0 01-.448-.067 3.566 3.566 0 01-.322-.198c-.195-.135-.363-.332-.612-.465v-.005h-.005c-.4-.246-.616-.512-.686-.71-.07-.268-.005-.47.193-.6.224-.135.38-.271.483-.336.104-.074.143-.102.176-.131h.002v-.003c.169-.202.436-.47.839-.601.139-.036.294-.065.466-.065zm2.8 2.142c.358 1.417 1.196 3.475 1.735 4.473.286.534.855 1.659 1.102 3.024.156-.005.33.018.513.064.646-1.671-.546-3.467-1.089-3.966-.22-.2-.232-.335-.123-.335.59.534 1.365 1.572 1.646 2.757.13.535.16 1.104.021 1.67.067.028.135.06.205.067 1.032.534 1.413.938 1.23 1.537v-.043c-.06-.003-.12 0-.18 0h-.016c.151-.467-.182-.825-1.065-1.224-.915-.4-1.646-.336-1.77.465-.008.043-.013.066-.018.135-.068.023-.139.053-.209.064-.43.268-.662.669-.793 1.187-.13.533-.17 1.156-.205 1.869v.003c-.02.334-.17.838-.319 1.35-1.5 1.072-3.58 1.538-5.348.334a2.645 2.645 0 00-.402-.533 1.45 1.45 0 00-.275-.333c.182 0 .338-.03.465-.067a.615.615 0 00.314-.334c.108-.267 0-.697-.345-1.163-.345-.467-.931-.995-1.788-1.521-.63-.4-.986-.87-1.15-1.396-.165-.534-.143-1.085-.015-1.645.245-1.07.873-2.11 1.274-2.763.107-.065.037.135-.408.974-.396.751-1.14 2.497-.122 3.854a8.123 8.123 0 01.647-2.876c.564-1.278 1.743-3.504 1.836-5.268.048.036.217.135.289.202.218.133.38.333.59.465.21.201.477.335.876.335.039.003.075.006.11.006.412 0 .73-.134.997-.268.29-.134.52-.334.74-.4h.005c.467-.135.835-.402 1.044-.7zm2.185 8.958c.037.6.343 1.245.882 1.377.588.134 1.434-.333 1.791-.765l.211-.01c.315-.007.577.01.847.268l.003.003c.208.199.305.53.391.876.085.4.154.78.409 1.066.486.527.645.906.636 1.14l.003-.007v.018l-.003-.012c-.015.262-.185.396-.498.595-.63.401-1.746.712-2.457 1.57-.618.737-1.37 1.14-2.036 1.191-.664.053-1.237-.2-1.574-.898l-.005-.003c-.21-.4-.12-1.025.056-1.69.176-.668.428-1.344.463-1.897.037-.714.076-1.335.195-1.814.12-.465.308-.797.641-.984l.045-.022zm-10.814.049h.01c.053 0 .105.005.157.014.376.055.706.333 1.023.752l.91 1.664.003.003c.243.533.754 1.064 1.189 1.637.434.598.77 1.131.729 1.57v.006c-.057.744-.48 1.148-1.125 1.294-.645.135-1.52.002-2.395-.464-.968-.536-2.118-.469-2.857-.602-.369-.066-.61-.2-.723-.4-.11-.2-.113-.602.123-1.23v-.004l.002-.003c.117-.334.03-.752-.027-1.118-.055-.401-.083-.71.043-.94.16-.334.396-.4.69-.533.294-.135.64-.202.915-.47h.002v-.002c.256-.268.445-.601.668-.838.19-.201.38-.336.663-.336zm7.159-9.074c-.435.201-.945.535-1.488.535-.542 0-.97-.267-1.28-.466-.154-.134-.28-.268-.373-.335-.164-.134-.144-.333-.074-.333.109.016.129.134.199.2.096.066.215.2.36.333.292.2.68.467 1.167.467.485 0 1.053-.267 1.398-.466.195-.135.445-.334.648-.467.156-.136.149-.267.279-.267.128.016.034.134-.147.332a8.097 8.097 0 01-.69.468zm-1.082-1.583V5.64c-.006-.02.013-.042.029-.05.074-.043.18-.027.26.004.063 0 .16.067.15.135-.006.049-.085.066-.135.066-.055 0-.092-.043-.141-.068-.052-.018-.146-.008-.163-.065zm-.551 0c-.02.058-.113.049-.166.066-.047.025-.086.068-.14.068-.05 0-.13-.02-.136-.068-.01-.066.088-.133.15-.133.08-.031.184-.047.259-.005.019.009.036.03.03.05v.02h.003z"/></symbol><symbol id="os-ubuntu" viewBox="0 0 24 24"><path transform="matrix(0.8333 0 0 0.8333 2.0 2.0)" d="M17.61.455a3.41 3.41 0 0 0-3.41 3.41 3.41 3.41 0 0 0 3.41 3.41 3.41 3.41 0 0 0 3.41-3.41 3.41 3.41 0 0 0-3.41-3.41zM12.92.8C8.923.777 5.137 2.941 3.148 6.451a4.5 4.5 0 0 1 .26-.007 4.92 4.92 0 0 1 2.585.737A8.316 8.316 0 0 1 12.688 3.6 4.944 4.944 0 0 1 13.723.834 11.008 11.008 0 0 0 12.92.8zm9.226 4.994a4.915 4.915 0 0 1-1.918 2.246 8.36 8.36 0 0 1-.273 8.303 4.89 4.89 0 0 1 1.632 2.54 11.156 11.156 0 0 0 .559-13.089zM3.41 7.932A3.41 3.41 0 0 0 0 11.342a3.41 3.41 0 0 0 3.41 3.409 3.41 3.41 0 0 0 3.41-3.41 3.41 3.41 0 0 0-3.41-3.41zm2.027 7.866a4.908 4.908 0 0 1-2.915.358 11.1 11.1 0 0 0 7.991 6.698 11.234 11.234 0 0 0 2.422.249 4.879 4.879 0 0 1-.999-2.85 8.484 8.484 0 0 1-.836-.136 8.304 8.304 0 0 1-5.663-4.32zm11.405.928a3.41 3.41 0 0 0-3.41 3.41 3.41 3.41 0 0 0 3.41 3.41 3.41 3.41 0 0 0 3.41-3.41 3.41 3.41 0 0 0-3.41-3.41z"/></symbol><symbol id="os-debian" viewBox="0 0 24 24"><path transform="matrix(0.8333 0 0 0.8333 2.0 2.0)" d="M13.88 12.685c-.4 0 .08.2.601.28.14-.1.27-.22.39-.33a3.001 3.001 0 01-.99.05m2.14-.53c.23-.33.4-.69.47-1.06-.06.27-.2.5-.33.73-.75.47-.07-.27 0-.56-.8 1.01-.11.6-.14.89m.781-2.05c.05-.721-.14-.501-.2-.221.07.04.13.5.2.22M12.38.31c.2.04.45.07.42.12.23-.05.28-.1-.43-.12m.43.12l-.15.03.14-.01V.43m6.633 9.944c.02.64-.2.95-.38 1.5l-.35.181c-.28.54.03.35-.17.78-.44.39-1.34 1.22-1.62 1.301-.201 0 .14-.25.19-.34-.591.4-.481.6-1.371.85l-.03-.06c-2.221 1.04-5.303-1.02-5.253-3.842-.03.17-.07.13-.12.2a3.551 3.552 0 012.001-3.501 3.361 3.362 0 013.732.48 3.341 3.342 0 00-2.721-1.3c-1.18.01-2.281.76-2.651 1.57-.6.38-.67 1.47-.93 1.661-.361 2.601.66 3.722 2.38 5.042.27.19.08.21.12.35a4.702 4.702 0 01-1.53-1.16c.23.33.47.66.8.91-.55-.18-1.27-1.3-1.48-1.35.93 1.66 3.78 2.921 5.261 2.3a6.203 6.203 0 01-2.33-.28c-.33-.16-.77-.51-.7-.57a5.802 5.803 0 005.902-.84c.44-.35.93-.94 1.07-.95-.2.32.04.16-.12.44.44-.72-.2-.3.46-1.24l.24.33c-.09-.6.74-1.321.66-2.262.19-.3.2.3 0 .97.29-.74.08-.85.15-1.46.08.2.18.42.23.63-.18-.7.2-1.2.28-1.6-.09-.05-.28.3-.32-.53 0-.37.1-.2.14-.28-.08-.05-.26-.32-.38-.861.08-.13.22.33.34.34-.08-.42-.2-.75-.2-1.08-.34-.68-.12.1-.4-.3-.34-1.091.3-.25.34-.74.54.77.84 1.96.981 2.46-.1-.6-.28-1.2-.49-1.76.16.07-.26-1.241.21-.37A7.823 7.824 0 0017.702 1.6c.18.17.42.39.33.42-.75-.45-.62-.48-.73-.67-.61-.25-.65.02-1.06 0C15.082.73 14.862.8 13.8.4l.05.23c-.77-.25-.9.1-1.73 0-.05-.04.27-.14.53-.18-.741.1-.701-.14-1.431.03.17-.13.36-.21.55-.32-.6.04-1.44.35-1.18.07C9.6.68 7.847 1.3 6.867 2.22L6.838 2c-.45.54-1.96 1.611-2.08 2.311l-.131.03c-.23.4-.38.85-.57 1.261-.3.52-.45.2-.4.28-.6 1.22-.9 2.251-1.16 3.102.18.27 0 1.65.07 2.76-.3 5.463 3.84 10.776 8.363 12.006.67.23 1.65.23 2.49.25-.99-.28-1.12-.15-2.08-.49-.7-.32-.85-.7-1.34-1.13l.2.35c-.971-.34-.57-.42-1.361-.67l.21-.27c-.31-.03-.83-.53-.97-.81l-.34.01c-.41-.501-.63-.871-.61-1.161l-.111.2c-.13-.21-1.52-1.901-.8-1.511-.13-.12-.31-.2-.5-.55l.14-.17c-.35-.44-.64-1.02-.62-1.2.2.24.32.3.45.33-.88-2.172-.93-.12-1.601-2.202l.15-.02c-.1-.16-.18-.34-.26-.51l.06-.6c-.63-.74-.18-3.102-.09-4.402.07-.54.53-1.1.88-1.981l-.21-.04c.4-.71 2.341-2.872 3.241-2.761.43-.55-.09 0-.18-.14.96-.991 1.26-.7 1.901-.88.7-.401-.6.16-.27-.151 1.2-.3.85-.7 2.421-.85.16.1-.39.14-.52.26 1-.49 3.151-.37 4.562.27 1.63.77 3.461 3.011 3.531 5.132l.08.02c-.04.85.13 1.821-.17 2.711l.2-.42M9.54 13.236l-.05.28c.26.35.47.73.8 1.01-.24-.47-.42-.66-.75-1.3m.62-.02c-.14-.15-.22-.34-.31-.52.08.32.26.6.43.88l-.12-.36m10.945-2.382l-.07.15c-.1.76-.34 1.511-.69 2.212.4-.73.65-1.541.75-2.362M12.45.12c.27-.1.66-.05.95-.12-.37.03-.74.05-1.1.1l.15.02M3.006 5.142c.07.57-.43.8.11.42.3-.66-.11-.18-.1-.42m-.64 2.661c.12-.39.15-.62.2-.84-.35.44-.17.53-.2.83"/></symbol><symbol id="os-centos" viewBox="0 0 24 24"><path transform="matrix(0.8333 0 0 0.8333 2.0 2.0)" d="M12.076.066L8.883 3.28H3.348v5.434L0 12.01l3.349 3.298v5.39h5.374l3.285 3.236 3.285-3.236h5.43v-5.374L24 12.026l-3.232-3.252V3.321H15.31zm0 .749l2.49 2.506h-1.69v6.441l-.8.805-.81-.815V3.28H9.627zm-8.2 2.991h4.483L6.485 5.692l4.253 4.279v.654H9.94L5.674 6.423l-1.798 1.77zm5.227 0h1.635v5.415l-3.509-3.53zm4.302.043h1.687l1.83 1.842-3.517 3.539zm2.431 0h4.404v4.394l-1.83-1.842-4.241 4.267h-.764v-.69l4.261-4.287zm2.574 3.3l1.83 1.843v1.676h-5.327zm-12.735.013l3.515 3.462H3.876v-1.69zM3.348 9.454v1.697h6.377l.871.858-.782.77H3.35v1.786L.753 12.01zm17.42.068l2.488 2.503-2.533 2.55v-1.796h-6.41l-.75-.754.825-.83h6.38zm-9.502.978l.81.815.186-.188.614-.618v.686h.768l-.825.83.75.754h-.719v.808l-.842-.83-.741.73v-.707h-.7l.781-.77-.188-.186-.682-.672h.788zm-7.39 2.807h5.402l-3.603 3.55-1.798-1.772zm6.154 0h.708v.7l-4.404 4.338 1.852 1.824h-4.31v-4.342l1.798 1.77zm3.348 0h.715l4.317 4.343.186-.187 1.599-1.61v4.316h-4.366l1.853-1.825-.188-.185-4.116-4.054zm1.46 0h5.357v1.798l-1.785 1.796zm-2.83.191l.842.829v6.37h1.691l-2.532 2.495-2.533-2.495h1.79V14.23zm-1.27 1.251v5.42H8.939l-1.852-1.823zm2.64.097l3.552 3.499-1.853 1.825h-1.7z"/></symbol><symbol id="os-android" viewBox="0 0 24 24"><path transform="matrix(0.8333 0 0 0.8333 2.0 2.001)" d="M18.4395 5.5586c-.675 1.1664-1.352 2.3318-2.0274 3.498-.0366-.0155-.0742-.0286-.1113-.043-1.8249-.6957-3.484-.8-4.42-.787-1.8551.0185-3.3544.4643-4.2597.8203-.084-.1494-1.7526-3.021-2.0215-3.4864a1.1451 1.1451 0 0 0-.1406-.1914c-.3312-.364-.9054-.4859-1.379-.203-.475.282-.7136.9361-.3886 1.5019 1.9466 3.3696-.0966-.2158 1.9473 3.3593.0172.031-.4946.2642-1.3926 1.0177C2.8987 12.176.452 14.772 0 18.9902h24c-.119-1.1108-.3686-2.099-.7461-3.0683-.7438-1.9118-1.8435-3.2928-2.7402-4.1836a12.1048 12.1048 0 0 0-2.1309-1.6875c.6594-1.122 1.312-2.2559 1.9649-3.3848.2077-.3615.1886-.7956-.0079-1.1191a1.1001 1.1001 0 0 0-.8515-.5332c-.5225-.0536-.9392.3128-1.0488.5449zm-.0391 8.461c.3944.5926.324 1.3306-.1563 1.6503-.4799.3197-1.188.0985-1.582-.4941-.3944-.5927-.324-1.3307.1563-1.6504.4727-.315 1.1812-.1086 1.582.4941zM7.207 13.5273c.4803.3197.5506 1.0577.1563 1.6504-.394.5926-1.1038.8138-1.584.4941-.48-.3197-.5503-1.0577-.1563-1.6504.4008-.6021 1.1087-.8106 1.584-.4941z"/></symbol><symbol id="os-default" viewBox="0 0 24 24"><path transform="matrix(1.0 0 0 1.0 0.0 0.2)" d="M3 4h18a1 1 0 0 1 1 1v10a1 1 0 0 1-1 1h-6.5v2H17a.8.8 0 0 1 0 1.6H7a.8.8 0 0 1 0-1.6h2.5v-2H3a1 1 0 0 1-1-1V5a1 1 0 0 1 1-1zm.9 1.8v8.4h16.2V5.8H3.9z"/></symbol></svg>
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
    <button class="iconbtn refresh-top" onclick="location.reload()" data-tip="刷新" aria-label="刷新"><i data-lucide="refresh-cw"></i></button>
    <button class="iconbtn" onclick="openSettings()" data-tip="设置" aria-label="设置" aria-haspopup="dialog"><i data-lucide="settings"></i></button>
    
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

<div class="overlay" id="editOverlay" role="presentation"><div class="modal edit-modal" role="dialog" aria-modal="true" aria-labelledby="editTitle">
  <div class="modal-head ed-head"><div><h2 id="editTitle">设备信息</h2><p class="desc" id="editName"></p></div><button class="iconbtn" onclick="closeModal('editOverlay')" data-tip="关闭" aria-label="关闭"><i data-lucide="x"></i></button></div>

  <div class="ed-card">
    <div class="ed-title">基本信息</div>
    <div class="ed-kv"><span class="ed-k">设备名称</span><div class="ed-v">
      <div class="inline-field" id="eNameView" onclick="beginEdit('name')"><span id="eNameText"></span><i data-lucide="pencil" aria-hidden="true"></i></div>
      <div class="inline-edit" id="eNameEdit" style="display:none"><input type="text" id="eName" maxlength="24" data-enter="endEdit('name')" oninput="onNameInput()" onblur="endEdit('name')"><div class="name-err" id="eNameErr"></div></div>
    </div></div>
    <div class="ed-kv"><span class="ed-k">设备描述</span><div class="ed-v">
      <div class="inline-field" id="eDescView" onclick="beginEdit('desc')"><span id="eDescText"></span><i data-lucide="pencil" aria-hidden="true"></i></div>
      <div class="inline-edit" id="eDescEdit" style="display:none"><div class="desc-wrap"><input type="text" id="eDesc" maxlength="100" placeholder="例如：办公室文件服务器" data-enter="endEdit('desc')" oninput="onDescInput()" onblur="endEdit('desc')"><span class="desc-count" id="eDescCount">0/100</span></div></div>
    </div></div>
    <div class="created-at" id="eCreated"></div>
  </div>

  <div class="ed-card" id="edConnCard">
    <div class="ed-title">连接配置</div>
    <div id="eRemoteOnly1">
      <div class="ed-sub">上报 URL</div>
      <div class="ed-urlbox"><span class="url-text" id="eUrl"></span><button class="iconbtn" onclick="copyText(document.getElementById('eUrl').textContent)" data-tip="复制 URL" aria-label="复制 URL"><i data-lucide="copy"></i></button><button class="iconbtn danger-icon" onclick="resetUrl()" data-tip="重设设备 ID（旧 ID 立即失效，需重新生成心跳脚本）" aria-label="重设设备 ID"><i data-lucide="refresh-cw"></i></button></div>
    </div>
    <div id="eRemoteOnly2" class="twocol">
      <div><div class="ed-sub"><label for="ePeriod">Period（秒）</label></div><input type="number" id="ePeriod" min="10" data-enter="savePgOnBlur()" onblur="savePgOnBlur()"><div class="lhint">期望心跳间隔</div></div>
      <div><div class="ed-sub"><label for="eGrace">Grace（秒）</label></div><input type="number" id="eGrace" min="0" data-enter="savePgOnBlur()" onblur="savePgOnBlur()"><div class="lhint">超过 Period+Grace 判离线</div></div>
    </div>
  </div>

  <div class="ed-card">
    <div class="ed-title"><span id="eTagsLabel">标签</span> <span class="lhint" id="eTagCount">0/10</span></div>
    <div class="tagpicker" id="eTagsSel" style="margin-bottom:8px;padding-bottom:8px;border-bottom:1px solid var(--line)"></div>
    <div class="tagsearch"><input type="text" id="eTagSearch" placeholder="输入文字检索标签，按 Tab 填充" oninput="onTagSearch()" onkeydown="onTagSearchKey(event)" autocomplete="off" spellcheck="false"><span class="tag-hint" id="eTagHint" aria-live="polite"></span></div>
    <div class="tagpicker" id="eTags"></div>
  </div>

  <div class="ed-card" id="eRemoteOnly3">
    <div class="ed-title">心跳任务脚本</div>
    <div class="hb-head">
      <span class="hb-title" id="eHbTitle">安装与运行命令</span>
      <button class="iconbtn" id="eHbCopyBtn" type="button" onclick="copyHeartbeatScript()" data-tip="复制脚本" aria-label="复制脚本"><i data-lucide="copy"></i></button>
    </div>
    <pre class="hb-code" id="eHbCode" tabindex="0"></pre>
  </div>

  <div class="err" id="eErr"></div>
  <div class="actions ed-foot">
    <button class="btn danger-soft sm" id="eDeleteBtn" onclick="askDelete(this)" aria-label="删除设备"><i data-lucide="trash-2" aria-hidden="true"></i><span>删除设备</span></button>
    <button class="btn ghost sm" id="eHideBtn" onclick="hideLocal()" style="display:none"><i data-lucide="eye-off"></i>隐藏服务端</button>
    <span style="flex:1"></span>
  </div>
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
  <div class="sort-row" data-row="added"><button type="button" role="menuitemradio" data-mode="added" onclick="setSortMode('added')"><i data-lucide="clock" class="mi" aria-hidden="true"></i><span>添加时间</span></button><button type="button" class="dirbtn" id="dirAdded" onclick="toggleSortDir('added')" data-tip="切换升序/降序" aria-label="切换添加时间升降序"><i data-lucide="arrow-down" aria-hidden="true"></i></button></div>
  <div class="sort-row" data-row="status"><button type="button" role="menuitemradio" data-mode="status" onclick="setSortMode('status')"><i data-lucide="activity" class="mi" aria-hidden="true"></i><span>设备状态</span></button><button type="button" class="dirbtn" id="dirStatus" onclick="toggleSortDir('status')" data-tip="切换在线/离线在前" aria-label="切换在线或离线在前"><i data-lucide="circle-check" aria-hidden="true"></i></button></div>
  <div class="sort-row" data-row="name"><button type="button" role="menuitemradio" data-mode="name" onclick="setSortMode('name')"><i data-lucide="arrow-down-a-z" class="mi" aria-hidden="true"></i><span>设备名称</span></button><button type="button" class="dirbtn" id="dirName" onclick="toggleSortDir('name')" data-tip="切换字母升序/降序" aria-label="切换名称升降序"><i data-lucide="arrow-down-a-z" aria-hidden="true"></i></button></div>
  <div class="sort-row" data-row="custom"><button type="button" role="menuitemradio" data-mode="custom" onclick="setSortMode('custom')"><i data-lucide="grip-vertical" class="mi" aria-hidden="true"></i><span>自定义排序</span></button><button type="button" class="dirbtn" onclick="enterReorder()" data-tip="编辑排序" aria-label="编辑自定义排序"><i data-lucide="pencil" aria-hidden="true"></i></button></div>
</div>
<div class="tip-float" id="tipFloat" role="tooltip"></div>
<div class="toast" id="toast" role="status" aria-live="polite"></div>
<script>
const $=s=>document.querySelector(s);
const NAME_RE=/^[\w\u4e00-\u9fff .()·-]{1,24}$/;
function esc(s){return String(s==null?'':s).replace(/[&<>"']/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c];});}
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
        for(var si=segs.length-1;si>=0;si--){
          var sr=segs[si].getBoundingClientRect();
          if(e.clientX>=sr.left&&e.clientX<=sr.right){best=segs[si];break;}
        }
        if(!best)segs.forEach(function(s){var r=s.getBoundingClientRect();var d=Math.abs((r.left+r.right)/2-e.clientX);if(d<bd){bd=d;best=s;}});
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
function tagStyle(t){return PDS.tagStyle(t);}
function baseUrl(){return (CFG&&CFG.base_url)?CFG.base_url.replace(/\/$/,''):location.origin;}
// 上报 URL 只带唯一 ID，不带设备名：改名不会影响已配置的客户端。
// 旧格式 /ping/<名>/<ID> 仍被服务端兼容，老客户端无需改动。
function reportUrl(d){return baseUrl()+'/ping/'+d.token;}
function copyText(t){if(navigator.clipboard&&navigator.clipboard.writeText){return navigator.clipboard.writeText(t).then(function(){toast('复制成功');return true;},function(){return fallbackCopy(t);});}return Promise.resolve(fallbackCopy(t));}
function fallbackCopy(t){var a=document.createElement('textarea');a.value=t;a.style.position='fixed';a.style.opacity='0';document.body.appendChild(a);a.select();a.setSelectionRange(0,t.length);var ok=false;try{ok=document.execCommand('copy');}catch(e){ok=false;}document.body.removeChild(a);toast(ok?'复制成功':'复制失败，请手动选择');return ok;}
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
  var total=Math.max(1,now-start);
  return '<div class="timeline">'+segs.map(function(g,idx){
    var dur=Math.max(0,g.e-g.s);
    var k=g.k, inferred=false;
    // 结尾这一段一直延伸到「现在」，以当前状态为准，避免与右上角状态徽标不一致
    if(g.e>=now-1&&nowKind&&k!==null&&k!==nowKind){k=nowKind;}
    if(k===null&&nowKind&&g.e>=now-1){k=nowKind;inferred=true;}
    var tip=fmtStamp(g.s)+' - '+fmtStamp(g.e)+(inferred?'（无历史记录，按当前状态显示）':'')+(dur<1?'（瞬时）':'');
    // 按真实时间占比绝对定位；min-width:1px 时由后画的下一段覆盖多出的 1px，不推挤后续段、不溢出
    var left=((g.s-start)/total*100).toFixed(5);
    var st='z-index:'+(segs.length-idx)+';'+(idx===segs.length-1
      ? 'left:min('+left+'%,calc(100% - 1px));right:0'
      : 'left:'+left+'%;width:'+(dur/total*100).toFixed(5)+'%');
    return '<span class="tl-seg '+(k||'unknown')+(inferred?' inferred':'')+'" style="'+st+'" data-tip="'+tip+'" data-tip-tap="1"></span>';
  }).join('')+'</div><div class="tl-legend"><span>'+label+'前</span><span>现在</span></div>';
}
function cardTimelines(d,allEvs){
  var mode=timelineMode();
  var st=statusOf(d);
  var cur=(st==='up'||st==='late')?'up':(st==='new'?null:'down');
  if(mode==='none')return '';
  return(mode!=='1h'?renderTimeline(allEvs,86400,'24小时',cur,d.baseline):'')+(mode!=='24h'?renderTimeline(allEvs,3600,'1小时',cur,d.baseline):'');
}
/* 状态语义：age<=period 在线；period<age<=period+grace 迟到（宽限期内，不通知）；
   超过 period+grace 即离线（与服务端 watchdog 判定一致，不再出现「已过阈值却显示迟到」） */
function statusOf(d){
  if(d.status==='down')return'down';
  if(d.age_seconds==null)return'new';
  if(d.age_seconds>d.period+d.grace)return'down';
  if(d.age_seconds>d.period)return'late';
  return'up';
}
var OS_ICON={windows:'os-windows',macos:'os-macos',linux:'os-linux',ubuntu:'os-ubuntu',debian:'os-debian',centos:'os-centos',android:'os-android',other:'os-default'};
/* 按标签识别系统：按优先级从高到低匹配，命中即返回；标签统一小写并去掉空格/连字符/下划线后精确匹配 */
var OS_TAG_MAP=[
  ['windows',['windows','win','win7','win8','win10','win11','winxp','winserver','windowsserver','microsoft']],
  ['macos',['macos','mac','osx','macosx','apple','macbook','imac','macmini','macstudio']],
  ['android',['android','安卓']],
  /* Armbian 没有专属图标，它基于 Debian，单独排在 Ubuntu 之前，避免被 Ubuntu 标签抢先匹配 */
  ['debian',['armbian']],
  ['ubuntu',['ubuntu','乌班图']],
  ['debian',['debian','raspbian','树莓派']],
  ['centos',['centos','rhel','redhat','redhatlinux','tencentos','alinux','rockylinux','almalinux','openeuler','anolis','lifsea']],
  ['linux',['linux','armbian','openwrt','archlinux','arch','fedora','opensuse','suse','gentoo','kali','alpine','nixos','manjaro','linuxmint','synology','群晖','fnos','飞牛','truenas','unraid','proxmox','pve']]
];
function normTag(t){return String(t||'').toLowerCase().replace(/[\s\-_]/g,'');}
function osFromTags(tags){
  var list=(tags||[]).map(normTag);
  for(var i=0;i<OS_TAG_MAP.length;i++){
    var keys=OS_TAG_MAP[i][1];
    for(var j=0;j<list.length;j++){if(keys.indexOf(list[j])>=0)return OS_TAG_MAP[i][0];}
  }
  return '';
}
function osOf(d){return osFromTags(d&&d.tags);}
/* ---- 心跳任务脚本生成 ---- */
var HB_OS_OPTS=[['windows','Windows（计划任务）'],['linux','Linux（cron）'],['macos','macOS（launchd）']];
function hbGuessOs(d){
  var o=osFromTags(d&&d.tags);
  if(o==='windows')return 'windows';
  if(o==='macos')return 'macos';
  if(o==='linux'||o==='ubuntu'||o==='debian'||o==='centos'||o==='android')return 'linux';
  return 'windows';
}
function hbScript(os,url,period,grace,name){
  var p=Math.max(10,parseInt(period,10)||60);
  if(os==='windows'){
    // 要点：1) wscript 静默调用 PowerShell，不闪黑窗；2) VBS 写 $ps1 的绝对路径；
    //       3) 上报失败写日志，不再静默吞掉；4) 末尾只做一次「首次验证」，不冒充任务成功
    return [
      '# 在 PowerShell 里执行（建议「以管理员身份运行」，避免注册任务时弹权限框）',
      '# 作用：每 ' + p + ' 秒向 PulseDeck 上报一次心跳，全程不显示任何黑色窗口',
      '',
      '$url      = "' + url + '"',
      '$taskName = "PulseDeck-' + name + '"',
      '$workDir  = Join-Path $env:ProgramData "PulseDeck"',
      'New-Item -ItemType Directory -Force -Path $workDir | Out-Null',
      '',
      '# 上报脚本：失败时把原因写进同目录的 .log，不再静默丢弃',
      '$ps1 = Join-Path $workDir "' + name + '.ps1"',
      'Set-Content -Path $ps1 -Encoding UTF8 -Value @\'',
      '$ErrorActionPreference = "Stop"',
      '$log = Join-Path $PSScriptRoot "' + name + '.log"',
      'if ((Test-Path $log) -and ((Get-Item $log).Length -gt 262144)) { Clear-Content $log }',
      'try {',
      '  Invoke-WebRequest -Uri "' + url + '" -UseBasicParsing -TimeoutSec 10 | Out-Null',
      '} catch {',
      '  Add-Content -Path $log -Value ("{0} {1}" -f (Get-Date -Format "s"), $_.Exception.Message)',
      '}',
      '\'@',
      '',
      '# 用 wscript 静默调用（0 = 不显示窗口），彻底避免闪黑框',
      '# VBS 正文必须用绝对路径：任务从 System32 启动，相对路径会找不到脚本而静默失败',
      '$vbs = Join-Path $workDir "' + name + '.vbs"',
      '$vbsBody = @\'',
      'Set sh = CreateObject("WScript.Shell")',
      'sh.Run "powershell.exe -NoProfile -ExecutionPolicy Bypass -WindowStyle Hidden -File " & Chr(34) & "__PS1__" & Chr(34), 0, False',
      '\'@',
      'Set-Content -Path $vbs -Encoding ASCII -Value $vbsBody.Replace("__PS1__", $ps1)',
      '',
      '$action  = New-ScheduledTaskAction -Execute "wscript.exe" -Argument "`"$vbs`""',
      '# 以 SYSTEM / ServiceAccount 运行：开机后无需登录就能自动上报，',
      '# 否则默认是 InteractiveToken，停在登录界面时任务不会启动。',
      '$principal = New-ScheduledTaskPrincipal -UserId "SYSTEM" -LogonType ServiceAccount -RunLevel Highest',
      '# 显式给出 RepetitionDuration：省略时 XML 里只有 StopAtDurationEnd 而没有 Duration',
      '#（零时长），语义不明确。写足 10 年可避免任何时长相关的边界行为。',
      '$trigger = New-ScheduledTaskTrigger -Once -At (Get-Date) -RepetitionInterval (New-TimeSpan -Seconds ' + p + ') -RepetitionDuration (New-TimeSpan -Days 3650)',
      '$settings= New-ScheduledTaskSettingsSet -StartWhenAvailable -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries -Hidden',
      '',
      'Register-ScheduledTask -TaskName $taskName -Action $action -Trigger $trigger -Settings $settings -Principal $principal -Force | Out-Null',
      'Start-ScheduledTask -TaskName $taskName',
      'Write-Host "心跳任务已注册并启动，每 ' + p + ' 秒上报一次。"',
      '# 核对：NextRunTime 必须有值，空值说明重复未生效',
      '$info = Get-ScheduledTaskInfo -TaskName $taskName',
      'if (-not $info.NextRunTime) {',
      '  Write-Host "警告：NextRunTime 为空，任务不会自动重复，请检查触发器设置。"',
      '} else {',
      '  Write-Host ("下次自动运行：{0}" -f $info.NextRunTime)',
      '}',
      '',
      '# —— 以下仅用于首次验证，不属于定时任务，可整段删除 ——',
      'Write-Host ("运行账户：{0}（{1}），开机未登录也会自动运行。" -f (Get-ScheduledTask -TaskName $taskName).Principal.UserId, (Get-ScheduledTask -TaskName $taskName).Principal.LogonType)',
      'Write-Host "稍后到 PulseDeck 面板确认该设备已上线；若未上线，查看错误日志："',
      'Write-Host "  Get-Content C:\\ProgramData\\PulseDeck\\' + name + '.log -Tail 20"',
      '',
      '# 查看任务：  Get-ScheduledTask -TaskName $taskName | Get-ScheduledTaskInfo',
      '# 查看失败日志：  Get-Content (Join-Path $workDir "' + name + '.log") -Tail 20',
      '# 删除任务：  Unregister-ScheduledTask -TaskName $taskName -Confirm:$false'
    ].join('\n');
  }
  if(os==='macos'){
    var label='com.pulsedeck.'+name.toLowerCase();
    return [
      '# 在终端执行，生成并加载 launchd 任务（每 '+p+' 秒上报一次）',
      'cat > ~/Library/LaunchAgents/'+label+'.plist <<\'EOF\'',
      '<?xml version="1.0" encoding="UTF-8"?>',
      '<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">',
      '<plist version="1.0"><dict>',
      '  <key>Label</key><string>'+label+'</string>',
      '  <key>ProgramArguments</key>',
      '  <array><string>/usr/bin/curl</string><string>-s</string><string>-m</string><string>10</string><string>'+url+'</string></array>',
      '  <key>StartInterval</key><integer>'+p+'</integer>',
      '  <key>RunAtLoad</key><true/>',
      '</dict></plist>',
      'EOF',
      '',
      'launchctl bootout gui/$(id -u)/'+label+' 2>/dev/null',
      'launchctl bootstrap gui/$(id -u) ~/Library/LaunchAgents/'+label+'.plist',
      '',
      '# 查看状态：  launchctl print gui/$(id -u)/'+label+' | head -20',
      '# 停止并删除： launchctl bootout gui/$(id -u)/'+label+' && rm ~/Library/LaunchAgents/'+label+'.plist'
    ].join('\n');
  }
  // cron 最小粒度是分钟。p 能被 60 整除 → 用 */N；否则（小于 60 或除不尽）
  // 交给 flock 包住的单实例 sleep 循环：cron 每分钟拉一次，已在跑就立刻退出，
  // 既保证真实间隔是 p 秒，又不会叠加常驻进程；循环意外退出后一分钟内自动拉起。
  var every=(p>=60&&p%60===0)?(p/60):0;
  var cron=(!every||every===1)?'* * * * *':('*/'+every+' * * * *');
  var line;
  if(every){
    line=cron+' curl -fsS -m 10 \''+url+'\' >/dev/null 2>&1';
  }else{
    line='* * * * * flock -n /var/tmp/pulsedeck-'+name+'.lock sh -c "while true; do curl -fsS -m 10 \''+url+'\' >/dev/null 2>&1; sleep '+p+'; done"';
  }
  var head=every
    ?'# 在终端执行，把任务写进当前用户的 crontab（每 '+p+' 秒上报一次）'
    :'# 在终端执行，把任务写进当前用户的 crontab（每 '+p+' 秒上报一次）\n'
     +'# '+p+' 秒无法用 cron 直接表达，改由 flock 单实例循环实现：cron 每分钟检查一次，\n'
     +'# 已在跑就跳过，所以不会叠加进程；循环意外退出后一分钟内自动恢复。';
  return [
    head,
    '# 重复执行本段不会产生重复任务：追加前先按上报 URL 清掉旧行',
    '',
    '{ crontab -l 2>/dev/null | grep -vF \''+url+'\' || true; cat <<\'EOF\'',
    line,
    'EOF',
    '} | crontab -',
    '',
    '# 查看任务：  crontab -l',
    '# 查看循环：  pgrep -af pulsedeck-'+name+'.lock',
    '# 删除任务：  crontab -l | grep -vF \''+url+'\' | crontab -; pkill -f pulsedeck-'+name+'.lock'
  ].join('\n');
}
var HB_TYPE={windows:'Windows PowerShell 脚本',linux:'Linux cron 定时任务',macos:'macOS launchd 脚本'};
function hbDesc(os,period){
  var p=Math.max(10,parseInt(period,10)||60);
  if(os==='windows')return '点击右上角复制，在目标 Windows 设备上以管理员身份运行 PowerShell 粘贴执行；任务以 SYSTEM 运行，开机未登录也会每 '+p+' 秒自动上报，全程无黑窗。';
  if(os==='macos')return '点击右上角复制，在目标 Mac 上打开终端粘贴执行；任务会每 '+p+' 秒自动上报，登录后自动启动。';
  if(p%60===0)return '点击右上角复制，在目标 Linux 设备上打开终端粘贴执行；任务会每 '+p+' 秒自动上报，开机即生效，重复执行不会产生重复任务。';
  return '点击右上角复制，在目标 Linux 设备上打开终端粘贴执行；'+p+' 秒无法用 cron 直接表达，由 flock 单实例循环实现，开机即生效，重复执行不会叠加进程。';
}
function commentLines(text,width){
  var lines=[],cur='';
  String(text).split('；').forEach(function(seg){
    seg=seg.trim();if(!seg)return;
    if(cur&&(cur.length+seg.length+1)>width){lines.push(cur);cur=seg;}
    else cur=cur?(cur+'；'+seg):seg;
  });
  if(cur)lines.push(cur);
  return lines.map(function(l){return '# '+l;}).join('\n');
}
function renderHeartbeatScript(){
  var d=DATA&&DATA.devices?DATA.devices.find(function(x){return x.token===EDIT_TOKEN;}):null;
  var detected=typeof SEL_TAGS!=='undefined'?osFromTags(SEL_TAGS):(d?osFromTags(d.tags||[]):'');
  var os=detected==='windows'?'windows':(detected==='macos'?'macos':(detected==='linux'||detected==='ubuntu'||detected==='debian'||detected==='centos'||detected==='android'?'linux':''));
  var title=$('#eHbTitle'),c=$('#eHbCode'),btn=$('#eHbCopyBtn');
  if(!os){
    if(title)title.textContent='心跳任务脚本';
    if(c)c.textContent='# 无法识别操作系统类型\n# 请先在上方「标签」中选择 Windows、Linux 或 macOS 标签，再生成心跳脚本。';
    if(btn)btn.style.display='none';
    return;
  }
  var url=$('#eUrl')?$('#eUrl').textContent:'';
  var pe=$('#ePeriod'),gr=$('#eGrace');
  var period=pe&&parseInt(pe.value,10)>=10?parseInt(pe.value,10):(d?d.period:60);
  var grace=gr&&parseInt(gr.value,10)>=0?parseInt(gr.value,10):(d?d.grace:90);
  var id=d?d.token:'device';
  if(title)title.textContent='心跳任务脚本 · '+(HB_TYPE[os]||os);
  var head=commentLines(hbDesc(os,period),70);
  if(c)c.textContent=head+'\n'+hbScript(os,url,period,grace,id);
  if(btn)btn.style.display='';
}
document.addEventListener('input',function(e){
  var id=e.target&&e.target.id;
  if(id==='ePeriod'||id==='eGrace')renderHeartbeatScript();
},true);
function copyHeartbeatScript(){
  var c=$('#eHbCode');if(c&&c.textContent)copyText(c.textContent);
}
function osIcon(t){var id=OS_ICON[t]||'os-default';
  return '<span class="os-ic" aria-hidden="true"><svg viewBox="0 0 24 24"><use href="#'+id+'"></use></svg></span>';}
function render(){
  if(!DATA)return;
  var cards=$('#cards');
  if(cards){cards.setAttribute('data-timeline',timelineMode());cards.classList.toggle('reorder',REORDER);}
  var keepTags={};
  document.querySelectorAll('#cards .tags').forEach(function(el){var tk=el.getAttribute('data-token');if(tk&&el.scrollLeft)keepTags[tk]=el.scrollLeft;});
  var devs=sortedDevices(DATA.devices).filter(function(d){return !d.hidden;});
  var up=devs.filter(function(d){return statusOf(d)==='up';}).length;
  // 「未上报」也算离线：设备从未说话，本质上就是不在线。
  // 卡片徽标仍单独显示「未上报」，只是统计归入离线，避免设备总数与在线+离线对不上。
  var down=devs.filter(function(d){return['down','late','new'].indexOf(statusOf(d))>=0;}).length;
  $('#stats').innerHTML='<div class="stat"><span class="num" style="color:var(--blue)">'+devs.length+'</span><span class="lbl">设备</span></div><div class="stat"><span class="num" style="color:var(--green)">'+up+'</span><span class="lbl">在线</span></div><div class="stat"><span class="num" style="color:var(--red)">'+down+'</span><span class="lbl">离线</span></div>';
  var v=(CFG&&CFG.version)?CFG.version:'?';
  $('#foot').innerHTML='© 2026 PulseDeck · v'+v;
  $('#cards').innerHTML=devs.map(function(d,i){
    var st=statusOf(d);var allEvs=d.events||[];var evs=allEvs.slice(-5).reverse();
    var tags=(d.tags||[]).map(function(t){return '<span class="tag" style="'+tagStyle(t)+'">'+t+'</span>';}).join('');
    var bars='<div class="nohistory">暂无动态</div>';
    if(evs.length){
      bars='<div class="bars">'+evs.map(function(e,i){
        var isReg=(e.kind==='register'); var isUp=(e.kind==='up'||isReg); var old=(i>0);
        var evLabel=isReg?'注册':(isUp?'上线':'离线');
        var kc=isReg?'reg':(isUp?'up':'down');
        var durTxt = fmtDurFull(e.duration!=null ? e.duration : Date.now()/1000-e.ts);
        var cls='bar '+kc+(old?' old':'')+(i>=2?' e2':'')+(i>=3?' e3':'');
        var dcls='d'+(e.duration==null?' ongoing tick':'');
        var attr=e.duration==null?' data-ts="'+e.ts+'"':'';
        return'<div class="'+cls+'" aria-label="'+fmtTime(e.ts)+' '+evLabel+' '+durTxt+'"><span class="dot '+kc+'" aria-hidden="true"></span><span class="t">'+fmtTime(e.ts)+'</span><span class="ev">'+evLabel+'</span><span class="'+dcls+'"'+attr+'>'+durTxt+'</span></div>';
      }).join('')+'</div>';
    }else if(d.baseline&&d.baseline.ts){
      var bUp=d.baseline.kind==='up', bDur=fmtDurFull(Date.now()/1000-d.baseline.ts);
      bars='<div class="bars"><div class="bar '+(bUp?'up':'down')+'" aria-label="'+fmtTime(d.baseline.ts)+' '+(bUp?'上线':'离线')+' '+bDur+'"><span class="dot '+(bUp?'up':'down')+'" aria-hidden="true"></span><span class="t">'+fmtTime(d.baseline.ts)+'</span><span class="ev">'+(bUp?'上线':'离线')+'</span><span class="d ongoing tick" data-ts="'+d.baseline.ts+'">'+bDur+'</span></div></div>';
    }
    var stText=(d.is_local?'服务端':(st==='up'?'在线':st==='down'?'离线':st==='late'?'迟到':'未上报'));
    var stDesc=(d.is_local?'服务运行中':(st==='up'?'设备在线':st==='down'?'设备离线':st==='late'?'心跳迟到':'尚未上报'));
    var stIcon=(d.is_local?'server':(st==='up'?'circle-check':st==='down'?'circle-x':st==='late'?'clock':'circle-help'));
    var folded=isFolded(d.token);
    var ipTxt=(CFG&&CFG.show_ip!==false&&d.last_ip)?'<span class="fold-ip">'+esc(d.last_ip)+'</span>':'';
    return'<article class="card'+(folded?' collapsed':'')+'" data-token="'+d.token+'" data-st="'+(d.is_local?'up':st)+'" role="article" aria-label="设备 '+esc(d.name)+'，状态 '+stDesc+'"><div class="card-head">'+osIcon(osOf(d))+'<span class="card-name" data-tip="编辑设备信息" onclick="openEdit(\''+d.token+'\')" role="button" aria-label="编辑 '+esc(d.name)+'">'+esc(d.name)+'</span><button class="card-fold" onclick="toggleFold(\''+d.token+'\')" data-tip="'+(folded?'展开':'折叠')+'" aria-expanded="'+(folded?'false':'true')+'" aria-label="'+(folded?'展开':'折叠')+' '+esc(d.name)+'">'+ipTxt+'</button><button type="button" class="badge '+st+'" onclick="openHistory(\''+d.token+'\')" data-tip="'+stDesc+' · 点击查看全部动态" aria-label="'+esc(d.name)+' 状态：'+stDesc+'，点击查看全部动态"><i data-lucide="'+stIcon+'" aria-hidden="true"></i><span class="bt">'+stText+'</span></button></div><div class="tags" data-token="'+d.token+'">'+tags+'</div>'+cardTimelines(d,allEvs)+bars+cardFoot(d,i,devs.length)+'</article>';
  }).join('');
  icons();
  document.querySelectorAll('#cards .tags').forEach(function(el){var v=keepTags[el.getAttribute('data-token')];if(v)el.scrollLeft=v;});
  if(REORDER)bindCardDrag();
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
var SORT_MODES=['added','status','name','custom'];
var SORT_LABEL={added:'添加时间',status:'设备状态',name:'设备名称',custom:'自定义排序'};
var SORT_DIR_DEFAULT={added:'desc',status:'online',name:'asc'};
var REORDER=false;
function sortMode(){var m=CFG&&CFG.sort_mode;return SORT_MODES.indexOf(m)>=0?m:'added';}
function sortDir(mode){
  var sd=(CFG&&CFG.sort_dir)||{};
  return sd[mode]||SORT_DIR_DEFAULT[mode]||'asc';
}
function byName(a,b){return a.name<b.name?-1:(a.name>b.name?1:0);}
function sortedDevices(list){
  var m=sortMode(),arr=(list||[]).slice();
  if(m==='status'){
    var rank=sortDir('status')==='online'?{up:0,late:1,new:2,down:3}:{down:0,new:1,late:2,up:3};
    arr.sort(function(a,b){var ra=rank[statusOf(a)],rb=rank[statusOf(b)];return ra!==rb?ra-rb:byName(a,b);});
  }else if(m==='name'){
    var sgn=sortDir('name')==='desc'?-1:1;
    arr.sort(function(a,b){return sgn*a.name.localeCompare(b.name,undefined,{numeric:true,sensitivity:'base'});});
  }else if(m==='added'){
    var sgn2=sortDir('added')==='desc'?1:-1;
    arr.sort(function(a,b){var d=sgn2*((b.created_at||0)-(a.created_at||0));return d||(sgn2*((b.added_seq||0)-(a.added_seq||0)))||byName(a,b);});
  }else if(m==='custom'){
    arr.sort(function(a,b){var d=(a.sort_order||0)-(b.sort_order||0);return d||byName(a,b);});
  }else{
    arr.sort(function(a,b){var d=(b.created_at||0)-(a.created_at||0);return d||byName(a,b);});
  }
  return arr;
}
function cardFoot(d,i,total){
  if(REORDER){
    return '<div class="card-foot"><span class="drag-handle" aria-hidden="true"><i data-lucide="grip-vertical"></i></span><button class="iconbtn" onclick="pinDevice(\''+d.token+'\')" data-tip="置顶" aria-label="置顶 '+esc(d.name)+'"'+(i===0?' disabled':'')+'><i data-lucide="arrow-up-to-line" aria-hidden="true"></i></button></div>';
  }
  return '';
}
function updateSortBar(){
  var lb=$('#sortLabel');if(lb)lb.textContent=SORT_LABEL[sortMode()];
  var bar=$('#sortBar');if(bar)bar.classList.toggle('reorder',REORDER);
  var hint=$('#sortHint');if(hint)hint.textContent=REORDER?'拖动卡片调整顺序，或点 ⬆ 置顶':' ';
  var done=$('#sortDone');if(done)done.style.display=REORDER?'':'none';
}
function closeSortMenu(){var m=$('#sortMenu');if(m)m.classList.remove('open');}
function updateSortDirBtns(){
  function setIcon(id,icon,tip){
    var b=document.getElementById(id);if(!b)return;
    if(b.dataset.icon!==icon){
      b.innerHTML='<i data-lucide="'+icon+'" aria-hidden="true"></i>';
      b.dataset.icon=icon;
      if(window.lucide)lucide.createIcons({node:b});
    }
    b.setAttribute('data-tip',tip);b.setAttribute('aria-label',tip);
  }
  setIcon('dirAdded',sortDir('added')==='desc'?'arrow-down':'arrow-up',sortDir('added')==='desc'?'最新在前（点击改最早在前）':'最早在前（点击改最新在前）');
  setIcon('dirStatus',sortDir('status')==='online'?'circle-check':'circle-x',sortDir('status')==='online'?'在线在前（点击改离线在前）':'离线在前（点击改在线在前）');
  setIcon('dirName',sortDir('name')==='desc'?'arrow-up-a-z':'arrow-down-a-z',sortDir('name')==='desc'?'Z→A（点击改 A→Z）':'A→Z（点击改 Z→A）');
}
function syncSortMenuCheck(){
  var m=$('#sortMenu');if(!m)return;
  var cur=sortMode();
  m.querySelectorAll('button[data-mode]').forEach(function(b){
    b.setAttribute('aria-checked',b.getAttribute('data-mode')===cur?'true':'false');
  });
  updateSortBar();
}
function openSortMenu(btn){
  if(!AUTH){showLogin();return;}
  hideTip();
  var m=$('#sortMenu');
  syncSortMenuCheck();
  updateSortDirBtns();
  m.classList.add('open');
  if(window.lucide)lucide.createIcons();
  var r=btn.getBoundingClientRect(),mw=m.offsetWidth,mh=m.offsetHeight;
  var left=Math.max(8,Math.min(r.right-mw,window.innerWidth-mw-8));
  var top=r.bottom+6;
  if(top+mh>window.innerHeight-8)top=Math.max(8,r.top-mh-6);
  m.style.left=left+'px';m.style.top=top+'px';
}
async function saveSortCfg(body){
  try{
    var r=await api('/api/config',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(body)});
    var j=await r.json();
    if(!j.ok){toast(j.error||'保存失败');return false;}
    return true;
  }catch(e){toast('网络错误');return false;}
}
async function setSortMode(mode){
  closeSortMenu();
  if(!AUTH){showLogin();return;}
  if(SORT_MODES.indexOf(mode)<0)return;
  if(mode!==sortMode()){
    if(!await saveSortCfg({sort_mode:mode}))return;
    if(CFG)CFG.sort_mode=mode;
  }
  REORDER=false;
  if(DATA)render();
  toast('排序方式：'+SORT_LABEL[mode]);
}
async function toggleSortDir(mode){
  var next={};
  if(mode==='added')next.added=sortDir('added')==='desc'?'asc':'desc';
  else if(mode==='status')next.status=sortDir('status')==='online'?'offline':'online';
  else if(mode==='name')next.name=sortDir('name')==='desc'?'asc':'desc';
  if(!await saveSortCfg({sort_dir:next,sort_mode:mode}))return;
  if(CFG){CFG.sort_dir=Object.assign({},CFG.sort_dir||{},next);CFG.sort_mode=mode;}
  REORDER=false;
  updateSortDirBtns();
  syncSortMenuCheck();
  if(window.lucide)lucide.createIcons();
  if(DATA)render();
  toast(SORT_LABEL[mode]+'：'+(mode==='status'?(next.status==='online'?'在线在前':'离线在前'):(next[mode]==='desc'?'降序':'升序')));
}
async function enterReorder(){
  closeSortMenu();
  if(!AUTH){showLogin();return;}
  if(sortMode()!=='custom'){
    if(!await saveSortCfg({sort_mode:'custom'}))return;
    if(CFG)CFG.sort_mode='custom';
  }
  syncSortMenuCheck();
  REORDER=true;if(DATA)render();
  toast('拖动卡片调整顺序，或点 ⬆ 置顶');
}
function exitReorder(){REORDER=false;if(DATA)render();toast('顺序已保存');}
async function pinDevice(token){
  if(!AUTH||!DATA)return;
  var all=sortedDevices(DATA.devices);
  var vis=all.filter(function(d){return !d.hidden;});
  var i=vis.findIndex(function(d){return d.token===token;});
  if(i<=0)return;   // 已是最前则无动作
  var moved=vis.slice();
  var item=moved.splice(i,1)[0];
  moved.unshift(item);
  await applyReorder(moved);
}
/* 把「可见设备的期望顺序」写回数据并提交。隐藏设备保持原槽位不动。 */
async function applyReorder(moved){
  if(!AUTH||!DATA)return;
  var all=sortedDevices(DATA.devices);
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
/* 自定义排序：整卡拖拽。
   拖到目标卡片的「上半区」= 插到它前面，「下半区」= 插到它后面。
   要点（这些是「有时候拖不动」的根因，别改回去）：
   1) 拖拽身份以 dataTransfer 为准（DRAG_TOKEN 只做兜底）：drop 后 applyReorder 会 render()
      重建 DOM，旧节点上的 dragend 不再触发，全局变量会残留上一次的值；
   2) dragenter 也要 preventDefault，Firefox/Safari 只有先接受 dragenter 才会派发 drop；
   3) 拖到卡片之间的空隙时没有目标卡，在 .cards 容器上兜底：按坐标找最近的卡片；
   4) drop 之后立刻清状态，不依赖 dragend。 */
var DRAG_TOKEN=null;
function dragTokenOf(e){
  try{
    var v=e.dataTransfer&&e.dataTransfer.getData('text/plain');
    if(v)return v;
  }catch(_){}
  return DRAG_TOKEN;
}
function clearDragState(){
  var cs=document.querySelectorAll('#cards .card.dragging, #cards .card.drag-over');
  for(var i=0;i<cs.length;i++)cs[i].classList.remove('dragging','drag-over');
  DRAG_TOKEN=null;
}
function reorderByDrop(draggedTok,targetTok,after){
  var vs=sortedDevices(DATA.devices).filter(function(d){return !d.hidden;});
  var from=vs.findIndex(function(d){return d.token===draggedTok;});
  if(from<0)return;
  if(!targetTok){                       // 落在空隙：按坐标找最近的卡片
    var hit=targetFromPoint(lastDragX,lastDragY,draggedTok);
    if(!hit)return;
    targetTok=hit.tok;after=hit.after;
  }
  if(draggedTok===targetTok)return;
  // 先把被拖的元素摘掉，再在剩余数组里找目标位置插入（避免下标偏移校正出错）
  var item=vs.splice(from,1)[0];
  var ti=vs.findIndex(function(d){return d.token===targetTok;});
  if(ti<0)return;
  vs.splice(after?ti+1:ti,0,item);
  applyReorder(vs);
}
var lastDragX=0,lastDragY=0;
function targetFromPoint(x,y,skipTok){
  var list=document.querySelectorAll('#cards .card');
  var best=null,bestD=1e9;
  for(var i=0;i<list.length;i++){
    var c=list[i];
    if(c.getAttribute('data-token')===skipTok)continue;
    var r=c.getBoundingClientRect();
    if(x<r.left||x>r.right||y<r.top||y>r.bottom)continue;
    return {tok:c.getAttribute('data-token'),after:y>r.top+r.height/2};
  }
  // 不在任何卡片内：找水平/垂直距离最近的那张，按其中心判断前后
  for(var i=0;i<list.length;i++){
    var c=list[i];
    if(c.getAttribute('data-token')===skipTok)continue;
    var r=c.getBoundingClientRect();
    var dx=Math.max(r.left-x,0,x-r.right), dy=Math.max(r.top-y,0,y-r.bottom);
    var d=dx*dx+dy*dy;
    if(d<bestD){bestD=d;best={tok:c.getAttribute('data-token'),after:y>r.top+r.height/2};}
  }
  return best;
}
function bindCardDrag(){
  var cards=$('#cards');if(!cards)return;
  cards.querySelectorAll('.card').forEach(function(c){
    c.setAttribute('draggable','true');
    c.addEventListener('dragstart',function(e){
      DRAG_TOKEN=c.getAttribute('data-token');
      c.classList.add('dragging');
      try{e.dataTransfer.effectAllowed='move';e.dataTransfer.setData('text/plain',DRAG_TOKEN);}catch(_){}
    });
    c.addEventListener('dragend',clearDragState);
    // 所有拖拽经过的卡片都声明接受，避免间隙/子元素导致 drop 被浏览器拒收
    c.addEventListener('dragenter',function(e){if(dragTokenOf(e))e.preventDefault();});
    c.addEventListener('dragover',function(e){
      var d=dragTokenOf(e);if(!d)return;
      e.preventDefault();
      try{e.dataTransfer.dropEffect='move';}catch(_){}
      lastDragX=e.clientX;lastDragY=e.clientY;
      if(d===c.getAttribute('data-token')){c.classList.remove('drag-over');return;}
      cards.querySelectorAll('.card.drag-over').forEach(function(x){if(x!==c)x.classList.remove('drag-over');});
      c.classList.add('drag-over');
    });
    c.addEventListener('drop',function(e){
      var d=dragTokenOf(e);if(!d)return;
      e.preventDefault();
      lastDragX=e.clientX;lastDragY=e.clientY;
      var target=c.getAttribute('data-token');
      var r=c.getBoundingClientRect();
      clearDragState();
      reorderByDrop(d,target,(e.clientY||0)>r.top+r.height/2);
    });
  });
  // 容器兜底：拖到卡片之间的空隙松手，drop 落在 .cards 上。
  // #cards 容器不会被 innerHTML 替换，只能绑一次，否则每次 render 都会叠加监听。
  if(cards.getAttribute('data-drag-bound')==='1')return;
  cards.setAttribute('data-drag-bound','1');
  cards.addEventListener('dragenter',function(e){
    if(!dragTokenOf(e))return;
    e.preventDefault();   // 间隙上必须也接受 dragenter，否则浏览器不派发 drop
  });
  cards.addEventListener('dragover',function(e){
    if(!dragTokenOf(e))return;
    e.preventDefault();
    lastDragX=e.clientX;lastDragY=e.clientY;
  });
  cards.addEventListener('drop',function(e){
    if(e.target&&e.target.closest&&e.target.closest('.card'))return;  // 卡片自己已处理
    var d=dragTokenOf(e);if(!d)return;
    e.preventDefault();
    lastDragX=e.clientX;lastDragY=e.clientY;
    clearDragState();
    reorderByDrop(d,null,false);
  });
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
function syncModalLock(){document.documentElement.classList.toggle('modal-open',!!document.querySelector('.overlay.open'));}
function openModal(id,noFocus){if(!AUTH&&id!=='loginOverlay'){showLogin();return;}hideTip();var el=$('#'+id);var m=el&&el.querySelector('.modal');if(m)m.scrollTop=0;var pane=el&&el.querySelector('#setPane');if(pane)pane.scrollTop=0;el.classList.add('open');syncModalLock();icons();if(noFocus||TOUCH_UI)return;var f=el.querySelector('input:not([readonly]):not([type=hidden]),textarea,select')||el.querySelector('button:not([aria-label="关闭"])');if(f)setTimeout(function(){try{f.focus({preventScroll:true});}catch(e){try{f.focus();}catch(e2){}}},50);}
function hideModal(id){$('#'+id).classList.remove('open');syncModalLock();}
function closeEdit(){hideModal('editOverlay');}
function closeModal(id){
  if(id==='loginOverlay')return;
  if(id==='setOverlay'&&NEW_TOKEN&&!NEW_TOKEN_COPIED){toast('请先复制新令牌，否则将无法再次登录');return;}
  if(id==='setOverlay'&&SET_DIRTY){(function(){discardConfirm(function(){SET_DIRTY=false;closeModal('setOverlay');});})();return;}
  $('#'+id).classList.remove('open');syncModalLock();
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
const TAG_GROUPS=__TAG_GROUPS__;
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
  var cnt=$('#eTagCount');if(cnt)cnt.textContent=SEL_TAGS.length+'/10';
  var lib=(CFG&&CFG.tag_library)||[];
  sel.innerHTML=SEL_TAGS.length?SEL_TAGS.map(function(t,i){
    var esc=t.replace(/'/g,"\\'");
    return'<span class="tagopt on sel-tag" draggable="true" data-i="'+i+'" style="'+tagStyle(t)+'" onclick="toggleTag(\''+esc+'\')" ondragstart="tagDragStart(event,'+i+')" ondragover="event.preventDefault()" ondrop="tagDrop(event,'+i+')">'+
      t+'<span class="tag-x">×</span></span>';
  }).join(''):'<span style="font-size:12px;color:var(--sub)">未选择</span>';
  box.innerHTML=lib.filter(function(t){return SEL_TAGS.indexOf(t)<0&&!tagDisabled(t);})
    .map(function(t){return'<span class="tagopt" data-tag="'+t.replace(/"/g,'&quot;')+'" style="'+tagStyle(t)+'" onclick="toggleTag(\''+t.replace(/'/g,"\\'")+'\')">+ '+t+'</span>';}).join('');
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
function timelineMode(){var m=localStorage.getItem('pd_timeline');return (m==='24h'||m==='1h'||m==='none')?m:'both';}
var TAG_DRAG_FROM=null;
function tagDragStart(e,i){TAG_DRAG_FROM=i;e.dataTransfer.effectAllowed='move';e.dataTransfer.setData('text/plain',String(i));}
function tagDrop(e,i){
  e.preventDefault();
  if(TAG_DRAG_FROM===null||TAG_DRAG_FROM===i)return;
  moveTag(TAG_DRAG_FROM,i);TAG_DRAG_FROM=null;
}
function moveTag(from,to){
  if(to<0||to>=SEL_TAGS.length)return;
  var t=SEL_TAGS.splice(from,1)[0];SEL_TAGS.splice(to,0,t);renderTags();persistTags();
}
var TAG_SAVE_Q=Promise.resolve();
function persistTags(){
  var d=DATA&&DATA.devices?DATA.devices.find(function(x){return x.token===EDIT_TOKEN;}):null;
  if(!d||!AUTH)return;
  var pe=$('#ePeriod'),gr=$('#eGrace');
  var p=pe&&parseInt(pe.value,10)>=10?parseInt(pe.value,10):d.period;
  var g=gr&&parseInt(gr.value,10)>=0?parseInt(gr.value,10):d.grace;
  TAG_SAVE_Q=TAG_SAVE_Q.catch(function(){}).then(async function(){
    var snap=SEL_TAGS.slice();
    var r=await api('/api/settings',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({token:EDIT_TOKEN,period:p,grace:g,tags:snap})});
    var j=await r.json();
    if(!j.ok)throw new Error(j.error||'保存失败');
    d.tags=snap;d.period=p;d.grace=g;
    if(typeof render==='function')render();
  }).catch(function(e){
    SEL_TAGS=(d.tags||[]).slice();
    renderTags();renderHeartbeatScript();
    toast('标签保存失败：'+(e.message||'网络错误'));
  });
}
function toggleTag(t){
  var i=SEL_TAGS.indexOf(t);
  if(i>=0){SEL_TAGS.splice(i,1);}
  else{
    if(tagDisabled(t))return;
    if(SEL_TAGS.length>=10){toast('最多 10 个标签');return;}
    SEL_TAGS.push(t);
  }
  renderTags();renderHeartbeatScript();persistTags();
}
const BARK_SOUNDS=['mute','silence','alarm','anticipate','bell','birdsong','bloom','calypso','chime','choo','descent','electronic','fanfare','glass','gotosleep','healthnotification','horn','ladder','mailsent','minuet','multiwayinvitation','newmail','newsflash','noir','paymentsuccess','shake','sherwoodforest','spell','suspense','telegraph','tiptoes','typewriters','update'];
function soundOptions(){var cur=(CFG&&CFG.bark_sound)||'';return '<option value=""'+(cur?'':' selected')+'>跟随 App 默认</option>'+BARK_SOUNDS.map(function(s){return '<option value="'+s+'"'+(cur===s?' selected':'')+'>'+s+'</option>';}).join('');}
function setScheme(id){PDS.setScheme(id);markTheme(localStorage.getItem('pd_theme')||'system');}
function schemePicker(){
  var cur=PDS.cur().sc.id;
  return '<div class="scheme-grid">'+PDS.SCHEMES.map(function(s){
    // 每张卡片用自己的原生背景/文字色渲染，深色方案就是深色卡片、浅色方案就是浅色卡片
    var nat=PDS.native(s), nv=PDS.nativeVars(s);
    // 色块展示该主题实际会用到的颜色：背景、卡片、以及在线/主色/离线/警告色。
    // preset 主题用其浅色变量，这样「夏日森林绿」一眼就能看出是绿色系。
    var v=nv, palette=[v.bg,v.card,v.green,v.blue,v.red,v.orange,v.ink];
    var sw=palette.map(function(c){return '<i style="background:'+c+'"></i>';}).join('');
    var on=(s.id===cur);
    return '<button type="button" class="scheme-item'+(on?' on':'')+'" data-scheme-id="'+s.id+'" data-tone="'+nat+'" aria-pressed="'+(on?'true':'false')+'" style="background:'+nv.bg+';color:'+nv.ink+';--ck:'+nv.blue+'" onclick="setScheme(\''+s.id+'\')"><span class="scheme-sw" aria-hidden="true">'+sw+'</span><span class="scheme-name"><span class="scheme-title">'+s.name+'</span><i data-lucide="check" class="ck" aria-hidden="true"></i></span></button>';
  }).join('')+'</div>';
}
function updateSchemePicker(){
  var cur=PDS.cur().sc.id;
  document.querySelectorAll('.scheme-item').forEach(function(b){
    var on=b.getAttribute('data-scheme-id')===cur;
    b.classList.toggle('on',on);b.setAttribute('aria-pressed',on?'true':'false');
  });
}
window.PD_onScheme=function(){if(DATA)render();updateSchemePicker();};
const THEMES=['system','light','dark'];
function markTheme(t){
  document.querySelectorAll('[data-theme-opt]').forEach(function(b){
    var on=b.getAttribute('data-theme-opt')===t;
    b.classList.toggle('on',on);
    b.setAttribute('aria-pressed',on?'true':'false');
  });
}
function applyTheme(t){
  if(!THEMES.includes(t))t='system';
  document.documentElement.setAttribute('data-theme',t);
  localStorage.setItem('pd_theme',t);
  if(window.PDS)PDS.apply();
  var m=$('#themeMeta');
  if(m&&!window.PDS)m.setAttribute('content',t==='dark'?'#181818':(t==='light'?'#2f7cf6':(window.matchMedia&&window.matchMedia('(prefers-color-scheme: dark)').matches?'#181818':'#2f7cf6')));
  markTheme(t);
  if(window.lucide)lucide.createIcons();
}
if(window.matchMedia){var _mq=window.matchMedia('(prefers-color-scheme: dark)');var _onMq=function(){if((localStorage.getItem('pd_theme')||'system')==='system')applyTheme('system');else if(window.PDS)PDS.apply();};if(_mq.addEventListener)_mq.addEventListener('change',_onMq);else if(_mq.addListener)_mq.addListener(_onMq);}
function setTheme(t){applyTheme(t);}
var HIST={token:'',all:[],wk:'',mo:'',selDay:''};
function histIsMobile(){return window.matchMedia('(max-width: 640px)').matches;}
function histMonthKey(ts){var d=new Date(ts*1000);return d.getFullYear()+'-'+String(d.getMonth()+1).padStart(2,'0');}
function histMonthDays(mo){
  var parts=mo.split('-').map(Number),y=parts[0],m=parts[1],first=new Date(y,m-1,1);
  var lead=(first.getDay()+6)%7,total=new Date(y,m,0).getDate(),out=[];
  for(var i=0;i<lead;i++)out.push(null);
  for(var d=1;d<=total;d++)out.push(y+'/'+String(m).padStart(2,'0')+'/'+String(d).padStart(2,'0'));
  return out;
}
function histKey(ts){var d=new Date(ts*1000);return d.getFullYear()+'/'+String(d.getMonth()+1).padStart(2,'0')+'/'+String(d.getDate()).padStart(2,'0');}
function histWeekKey(ts){
  var d=new Date(ts*1000);d.setHours(0,0,0,0);
  d.setDate(d.getDate()-((d.getDay()+6)%7)); // 周一为一周起点
  return d.getFullYear()+'-'+String(d.getMonth()+1).padStart(2,'0')+'-'+String(d.getDate()).padStart(2,'0');
}
function histWeekDays(wk){
  var [y,m,d]=wk.split('-').map(Number),first=new Date(y,m-1,d),out=[];
  for(var i=0;i<7;i++){
    var dt=new Date(first.getFullYear(),first.getMonth(),first.getDate()+i);
    out.push(dt.getFullYear()+'/'+String(dt.getMonth()+1).padStart(2,'0')+'/'+String(dt.getDate()).padStart(2,'0'));
  }
  return out;
}
async function openHistory(token){
  if(!AUTH||!DATA){showLogin();return;}
  HIST.token=token;HIST.all=[];HIST.selDay='';
  var dev=DATA.devices.find(function(x){return x.token===token;});
  $('#histName').textContent=(dev?dev.name:'');
  try{
    var r=await api('/api/events?token2='+encodeURIComponent(token));
    HIST.all=await r.json();
  }catch(e){HIST.all=[];}
  var now=Date.now()/1000, curWk=histWeekKey(now), curMo=histMonthKey(now);
  // 默认当前周/月；若当前范围无动态但有历史，定位到最近一次动态所在范围
  var inCurWk=HIST.all.some(function(e){return histWeekKey(e.ts)===curWk;});
  var inCurMo=HIST.all.some(function(e){return histMonthKey(e.ts)===curMo;});
  HIST.wk=(!inCurWk&&HIST.all.length)?histWeekKey(HIST.all[HIST.all.length-1].ts):curWk;
  HIST.mo=(!inCurMo&&HIST.all.length)?histMonthKey(HIST.all[HIST.all.length-1].ts):curMo;
  renderHistory();
  openModal('histOverlay');
}
function renderHistory(){
  var all=HIST.all;
  var days={}; all.forEach(function(e){var k=histKey(e.ts);(days[k]=days[k]||[]).push(e);});
  var mob=histIsMobile();
  var viewDays=mob?histWeekDays(HIST.wk):histMonthDays(HIST.mo);
  var hasView=viewDays.some(function(k){return k&&days[k];});
  // 默认选当前视图最近一天有动态的记录：在写列表前算好，避免重写列表导致闪烁
  if(hasView&&!HIST.selDay){
    for(var di=viewDays.length-1;di>=0;di--){if(viewDays[di]&&days[viewDays[di]]){HIST.selDay=viewDays[di];break;}}
  }
  var cells='<div class="cal-grid">';
  ['一','二','三','四','五','六','日'].forEach(function(w){cells+='<div class="cal-dow">'+w+'</div>';});
  viewDays.forEach(function(k){
    if(!k){cells+='<span class="cal-day empty"></span>';return;}
    var has=!!days[k], dd=parseInt(k.slice(8),10);
    var parts=k.split('/'),aria=parts[0]+'年'+(+parts[1])+'月'+dd+'日';
    cells+='<button class="cal-day'+(has?' has':'')+(k===HIST.selDay?' sel':'')+'"'+(has?' onclick="selHistDay(\''+k+'\')"':' disabled')+' aria-label="'+aria+(has?'，有动态':'，无动态')+'"'+(k===HIST.selDay?' aria-pressed="true"':'')+'>'+dd+'</button>';
  });
  cells+='</div>';
  var title,canNext,unit;
  if(mob){
    var [wy,wm,wd]=HIST.wk.split('-').map(Number);
    var startDt=new Date(wy,wm-1,wd),endDt=new Date(wy,wm-1,wd+6);
    var f=function(dt){return (dt.getFullYear()!==startDt.getFullYear()?dt.getFullYear()+'/':'')+(dt.getMonth()+1)+'月'+dt.getDate()+'日';};
    title=f(startDt)+' - '+f(endDt);
    canNext=HIST.wk<histWeekKey(Date.now()/1000);
    unit='周';
  }else{
    var [my,mm]=HIST.mo.split('-').map(Number);
    title=my+'年'+mm+'月';
    canNext=HIST.mo<histMonthKey(Date.now()/1000);
    unit='月';
  }
  $('#histCal').innerHTML='<div class="cal-month"><button class="cal-nav" onclick="histNav(-1)" aria-label="上一'+unit+'" title="上一'+unit+'">‹</button><span>'+title+'</span><button class="cal-nav" onclick="histNav(1)" aria-label="下一'+unit+'" title="下一'+unit+'" '+(canNext?'':'disabled')+'>›</button></div>'+cells;
  var list=$('#histList');
  if(HIST.selDay&&days[HIST.selDay]){
    var evs=days[HIST.selDay].slice().reverse();
    list.innerHTML='<div class="hist-day-title">'+HIST.selDay+'</div>'+evs.map(function(e){
      var isReg=(e.kind==='register'),isUp=(e.kind==='up'||isReg);
      var kc=isReg?'reg':(isUp?'up':'down');
      var dur=fmtDurFull(e.duration!=null?e.duration:Date.now()/1000-e.ts);
      var label=isReg?'注册':(isUp?'上线':'离线');
      return '<div class="bar '+kc+'" style="font-size:12px"><span class="dot '+kc+'"></span><span class="t">'+fmtTime(e.ts)+'</span><span class="ev">'+label+'</span><span class="d">'+dur+'</span></div>';
    }).join('');
  }else{
    list.innerHTML='<div class="hist-err">'+(all.length?'选择左侧有颜色的日期':'暂无动态记录')+'</div>';
  }
  icons();
}
function histNav(delta){
  if(histIsMobile()){
    var [y,m,d]=HIST.wk.split('-').map(Number);
    var next=new Date(y,m-1,d+delta*7);
    HIST.wk=next.getFullYear()+'-'+String(next.getMonth()+1).padStart(2,'0')+'-'+String(next.getDate()).padStart(2,'0');
  }else{
    var [my,mm]=HIST.mo.split('-').map(Number);
    var nm=new Date(my,mm-1+delta,1);
    HIST.mo=nm.getFullYear()+'-'+String(nm.getMonth()+1).padStart(2,'0');
  }
  HIST.selDay='';
  renderHistory();
}
var _histWasMobile=histIsMobile();
window.addEventListener('resize',function(){
  if(!HIST.token||!HIST.all)return;
  var nowMobile=histIsMobile();
  if(nowMobile!==_histWasMobile){_histWasMobile=nowMobile;HIST.selDay='';}
  renderHistory();
});
function selHistDay(k){HIST.selDay=k;renderHistory();}
function onDescInput(){
  var v=$('#eDesc').value, c=$('#eDescCount');
  c.textContent=v.length+'/100';
  c.classList.toggle('over',v.length>100);
}
/* 设备描述无副作用，失焦即保存，不必点「保存并关闭」。
   保存后同步 DATA，避免再次打开弹窗读到旧值，也避免脏判断误判。 */
function syncEditView(){
  var d=DATA&&DATA.devices?DATA.devices.find(function(x){return x.token===EDIT_TOKEN;}):null;
  var nt=$('#eNameText');if(nt&&d){nt.textContent=d.name;nt.classList.remove('empty');}
  var dt=$('#eDescText');if(dt&&d){var s=d.description||'';dt.textContent=s||'点击填写设备描述';dt.classList.toggle('empty',!s);}
}
function beginEdit(kind){
  var view=$('#'+(kind==='name'?'eNameView':'eDescView')),edit=$('#'+(kind==='name'?'eNameEdit':'eDescEdit'));
  var inp=$('#'+(kind==='name'?'eName':'eDesc'));
  if(!view||!edit||!inp)return;
  view.style.display='none';edit.style.display='';
  if(kind==='desc'){onDescInput();}
  try{inp.focus();var n=inp.value.length;if(inp.setSelectionRange)inp.setSelectionRange(n,n);}catch(e){}
}
function endEdit(kind){
  var view=$('#'+(kind==='name'?'eNameView':'eDescView')),edit=$('#'+(kind==='name'?'eNameEdit':'eDescEdit'));
  if(!view||!edit||edit.style.display==='none')return;
  if(kind==='name'){
    onNameInput();
    if($('#eNameErr').textContent){try{$('#eName').focus();}catch(e){}return;}
    saveNameOnBlur();
  }else saveDescOnBlur();
  view.style.display='';edit.style.display='none';
  syncEditView();
}
async function saveDescOnBlur(){
  if(!AUTH||!EDIT_TOKEN||!DATA)return;
  var d=DATA.devices.find(function(x){return x.token===EDIT_TOKEN;});
  if(!d)return;
  var desc=$('#eDesc').value.trim();
  if(desc===(d.description||''))return;
  try{
    var r=await api('/api/description',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({token:EDIT_TOKEN,description:desc})});
    var j=await r.json();
    if(j.ok){d.description=desc;toast('描述已保存');syncEditView();render();}
    else toast(j.error||'描述保存失败');
  }catch(e){toast('描述保存失败：网络错误');}
}
function onNameInput(){
  var nm=$('#eName').value.trim();
  var err=$('#eNameErr');
  if(!nm){err.textContent='设备名称不能为空';return;}
  if(!NAME_RE.test(nm)){
    err.textContent='1-24 位，支持中文、字母、数字、空格、点、括号、下划线、连字符';
  }else{
    err.textContent='';
  }
}
/* 上报 URL 只带 ID，改名不再影响客户端，也不需要二次确认；失焦即保存。 */
async function saveNameOnBlur(){
  if(!AUTH||!EDIT_TOKEN||!DATA)return;
  var d=DATA.devices.find(function(x){return x.token===EDIT_TOKEN;});
  if(!d||d.is_local)return;
  var nm=$('#eName').value.trim();
  if(!NAME_RE.test(nm)||nm===d.name)return;
  try{
    var r=await api('/api/rename',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({token:EDIT_TOKEN,name:nm})});
    var j=await r.json();
    if(j.ok){d.name=nm;toast('名称已保存');syncEditView();renderHeartbeatScript();render();}
    else $('#eNameErr').textContent=j.error||'名称保存失败';
  }catch(e){$('#eNameErr').textContent='名称保存失败：网络错误';}
}
function renderNotifyList(){
  var box=$('#notifyDevs');if(!box||!DATA)return;
  var allOn=DATA.devices.length>0&&DATA.devices.every(function(d){return d.notify!==0;});
  var allOff=DATA.devices.every(function(d){return d.notify===0;});
  $('#swAll').checked=allOn; $('#swAll').indeterminate=!(allOn||allOff); $('#swAll').setAttribute('aria-checked', allOn?'true':(allOff?'false':'mixed'));
  box.innerHTML=DATA.devices.map(function(d){
    var on=(d.notify!==0);
    return'<div class="set-row"><div><div class="k">'+esc(d.name)+'</div></div><label class="sw"><input type="checkbox" role="switch" aria-checked="'+(on?'true':'false')+'" aria-label="'+esc(d.name)+' 通知开关" '+(on?'checked':'')+' onchange="toggleNotify(\''+d.token+'\',this.checked)"><span class="sw-track"><span class="sw-thumb"></span></span></label></div>';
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
  $('#editName').innerHTML='ID: <span class="dev-id">'+d.token+'</span>';
  $('#eName').value=d.name;
  $('#eNameView').style.display='';$('#eNameEdit').style.display='none';
  $('#eDescView').style.display='';$('#eDescEdit').style.display='none';
  $('#eDesc').value=d.description||'';onDescInput();syncEditView();
  var hb=$('#eRemoteOnly3');if(hb)hb.style.display=d.is_local?'none':'';
  var ro1=$('#eRemoteOnly1'),ro2=$('#eRemoteOnly2'),del=$('#eDeleteBtn'),hb=$('#eHideBtn'),conn=$('#edConnCard');
  if(conn)conn.style.display=d.is_local?'none':'';
  if(ro1)ro1.style.display=d.is_local?'none':'';
  if(ro2)ro2.style.display=d.is_local?'none':'';
  if(del)del.style.display=d.is_local?'none':'';
  if(hb)hb.style.display=d.is_local?'':'none';
  $('#eCreated').textContent=d.created_at?'添加于 '+fmtTime(d.created_at):'';
  $('#eUrl').textContent=reportUrl(d);
  $('#ePeriod').value=d.period;$('#eGrace').value=d.grace;$('#eErr').textContent='';$('#eNameErr').textContent='';
  $('#eTagSearch').value='';
  renderTags();renderHeartbeatScript();openModal('editOverlay');
}
async function savePgOnBlur(){
  var d=DATA&&DATA.devices?DATA.devices.find(function(x){return x.token===EDIT_TOKEN;}):null;
  if(!d||d.is_local||!AUTH)return;
  var p=parseInt($('#ePeriod').value,10),g=parseInt($('#eGrace').value,10);
  if(!(p>=10)||!(g>=0)){$('#eErr').textContent='Period 至少 10，Grace 不能为负';return;}
  if(p===d.period&&g===d.grace){$('#eErr').textContent='';return;}
  try{
    var r=await api('/api/settings',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({token:EDIT_TOKEN,period:p,grace:g,tags:SEL_TAGS})});
    var j=await r.json();
    if(!j.ok){$('#eErr').textContent=j.error||'保存失败';return;}
    d.period=p;d.grace=g;$('#eErr').textContent='';
    renderHeartbeatScript();
    toast('已保存');
  }catch(e){$('#eErr').textContent='网络错误';}
}
function renderHeartbeatScriptSoon(){setTimeout(renderHeartbeatScript,60);}
async function resetUrl(){
  if(!await askConfirm('重设设备 ID','重设后设备 ID 与上报 URL 立即失效，旧心跳脚本会停止上报。必须在目标设备上重新复制执行下方心跳脚本。确定继续？','确认重设 ID',{danger:true}))return;
  var r=await api('/api/reset-token',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({token:EDIT_TOKEN})});
  var j=await r.json();
  if(j.ok){EDIT_TOKEN=j.token;var d=DATA.devices.find(function(x){return x.token===j.token;});$('#eUrl').textContent=d?reportUrl(d):'';$('#editName').innerHTML='ID: <span class="dev-id">'+EDIT_TOKEN+'</span>';toast('已生成新设备 ID');renderHeartbeatScript();await load();}
  else toast(j.error||'失败');
}
async function hideLocal(){  var r=await api('/api/hide',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({token:EDIT_TOKEN,hidden:true})});
  if(r.ok){hideModal('editOverlay');toast('已隐藏服务端，可在设置→常规重新显示');await load();}else toast('失败');
}
document.addEventListener('click',function(e){
  var t=e.target&&e.target.closest?e.target.closest('[data-copy],[data-copy-path]'):null;
  if(!t)return;
  if(t.hasAttribute('data-copy-path')){
    var p=t.getAttribute('data-copy-path');
    if(p)copyText(p);
    return;
  }
  var el=document.getElementById(t.getAttribute('data-copy'));
  if(el&&el.value)copyText(el.value);
});
var LAST_ADDED=null;
function addResult(msg,ok){
  var el=$('#aResult');if(!el)return;
  if(!msg){el.textContent='';el.style.display='none';return;}
  el.textContent=msg;el.className='add-result '+(ok?'ok':'bad');el.style.display='block';
}
function renderAddSuccess(){
  var el=$('#aSuccess');if(!el)return;
  if(!LAST_ADDED){el.style.display='none';return;}
  var n=$('#aSuccessName');if(n)n.textContent='设备「'+LAST_ADDED.name+'」已添加，复制上报 URL 即可配置心跳任务。';
  var u=$('#aSuccessUrl');if(u)u.value=reportUrl(LAST_ADDED);
  el.style.display='block';
}
function showAddSuccess(d){LAST_ADDED=d;renderAddSuccess();}
function openAddedDevice(){
  if(!LAST_ADDED)return;
  var d=DATA&&DATA.devices?DATA.devices.find(function(x){return x.token===LAST_ADDED.token;}):null;
  if(!d){toast('设备信息尚未刷新，请稍后再试');return;}
  closeModal('setOverlay');openEdit(d.token);
}
async function addDevice(){
  var el=$('#aName');if(!el)return;
  var name=el.value.trim();
  if(!NAME_RE.test(name)){toast('设备名 1-24 位，支持中文、字母、数字、空格、点、括号、下划线、连字符');return;}
  var dup=(DATA&&DATA.devices||[]).some(function(d){return d.name.trim().toLowerCase()===name.toLowerCase();});
  if(dup){toast('设备名「'+name+'」已存在，换一个');return;}
  LAST_ADDED=null;renderAddSuccess();
  var btn=$('#aSubmit');if(btn)btn.disabled=true;
  try{
    var r=await api('/api/register',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({name:name})});
    var j=await r.json();
    if(j.ok){
      el.value='';addResult('',true);showAddSuccess({name:name,token:j.token});
      // 提交成功后输入框已清空，不该再算「未保存修改」
      delete SET_VALUES.aName;
      if(!Object.keys(SET_VALUES).length)SET_DIRTY=false;
      await load();
    }else{addResult('',false);toast('新增失败：'+(j.error||('HTTP '+r.status)));}
  }catch(e){addResult('',false);toast('新增失败：网络错误');}
  if(btn)btn.disabled=false;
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
  try{var r=await api('/api/config');CFG=await r.json();}catch(e){CFG={version:'?',check_interval:10,bark_url:'',tag_library:[]};}
  SET_DIRTY=false;SET_VALUES={};SET_BASE={};LAST_ADDED=null;
  showSec('general');openModal('setOverlay',true);var p=$('#setPane');if(p)p.scrollTop=0;render();
}
function nav(sec){document.querySelectorAll('.set-nav-item').forEach(function(x){var on=x.dataset.sec===sec;x.classList.toggle('active',on);x.setAttribute('aria-selected',on?'true':'false');});}
var SET_DIRTY=false,SET_SEC='general',SET_VALUES={},SET_BASE={};
function setTimelineMode(m){
  localStorage.setItem('pd_timeline',m);
  document.querySelectorAll('[data-tl-opt]').forEach(function(b){
    var on=b.getAttribute('data-tl-opt')===m;
    b.classList.toggle('on',on);b.setAttribute('aria-pressed',on?'true':'false');
  });
  if(DATA)render();
  toast(m==='none'?'已隐藏状态时间线':'已切换时间线显示');
}
async function setFoldDefault(v){
  var r=await api('/api/config',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({card_fold:v})});
  var j=await r.json();if(!j.ok){toast(j.error||'保存失败');return;}
  if(CFG)CFG.card_fold=v;
  try{localStorage.removeItem('pd_fold');}catch(e){}
  document.querySelectorAll('[data-fold-opt]').forEach(function(b){
    var on=b.getAttribute('data-fold-opt')===v;
    b.classList.toggle('on',on);b.setAttribute('aria-pressed',on?'true':'false');
  });
  if(DATA)render();
}
function foldState(){try{var m=JSON.parse(localStorage.getItem('pd_fold')||'{}');return (m&&typeof m==='object')?m:{};}catch(e){return {};}}
function foldDefault(){return (CFG&&CFG.card_fold==='collapsed')?'collapsed':'expanded';}
function neverReported(token){
  var d=DATA&&DATA.devices?DATA.devices.find(function(x){return x.token===token;}):null;
  return !!(d&&!d.is_local&&d.age_seconds==null);
}
function isFolded(token){
  var m=foldState();
  if(Object.prototype.hasOwnProperty.call(m,token))return !!m[token];
  if(neverReported(token))return true;   // 从未上报过：默认折叠
  return foldDefault()==='collapsed';
}
function toggleFold(token){
  var m=foldState();var next=!isFolded(token);m[token]=next;
  try{localStorage.setItem('pd_fold',JSON.stringify(m));}catch(e){}
  // 只切换这一张卡片的类名，避免整页重绘造成文字跳动与闪烁
  var card=null;
  try{card=document.querySelector('#cards .card[data-token="'+CSS.escape(token)+'"]');}catch(e){}
  if(!card){if(DATA)render();return;}
  card.classList.toggle('collapsed',next);
  var btn=card.querySelector('.card-fold');
  if(btn){
    btn.setAttribute('aria-expanded',next?'false':'true');
    btn.setAttribute('data-tip',next?'展开':'折叠');
    var nm=card.querySelector('.card-name');
    btn.setAttribute('aria-label',(next?'展开':'折叠')+' '+(nm?nm.textContent:''));
  }
}
var SAVE_FIELDS=['gCi','gBase','nBark','nLevel','nSound','nGroup','nIconOff','nIconOn','nClick','nVolume','nCall','aName'];
function fieldVal(el){return el.type==='checkbox'?el.checked:el.value;}
function stashValues(){
  // 只记当前分区实际存在的字段，避免切分区时把别的分区的旧值算进来
  SAVE_FIELDS.forEach(function(id){var el=document.getElementById(id);if(el)SET_VALUES[id]=fieldVal(el);});
  // 值回到初始值的不算脏
  Object.keys(SET_VALUES).forEach(function(id){
    if(SET_BASE[id]!==undefined&&String(SET_VALUES[id])===String(SET_BASE[id]))delete SET_VALUES[id];
  });
  SET_DIRTY=Object.keys(SET_VALUES).length>0;
}
function restoreValues(){
  SAVE_FIELDS.forEach(function(id){
    var el=document.getElementById(id);
    if(el&&Object.prototype.hasOwnProperty.call(SET_VALUES,id)){
      if(el.type==='checkbox')el.checked=SET_VALUES[id];else el.value=SET_VALUES[id];
    }
  });
  var lv=document.getElementById('nLevel');
  if(lv&&document.getElementById('criticalOpts'))document.getElementById('criticalOpts').style.display=(lv.value==='critical')?'block':'none';
}
function watchDirty(){
  var p=$('#setPane');if(!p)return;
  p.oninput=p.onchange=function(e){
    var el=e.target;if(!el||!el.id||SAVE_FIELDS.indexOf(el.id)<0)return;
    SET_VALUES[el.id]=fieldVal(el);
    // 值与进入设置时一致就撤销脏标记（比如新增成功后输入框被清空）
    var base=SET_BASE[el.id];
    if(base!==undefined&&String(SET_VALUES[el.id])===String(base))delete SET_VALUES[el.id];
    SET_DIRTY=Object.keys(SET_VALUES).length>0;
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
  // 换分区后以新分区的初始值为准，脏状态重新计算
  SET_BASE={};
  SAVE_FIELDS.forEach(function(id){var el=document.getElementById(id);if(el)SET_BASE[id]=fieldVal(el);});
  Object.keys(SET_VALUES).forEach(function(id){
    if(SET_BASE[id]===undefined||String(SET_VALUES[id])===String(SET_BASE[id]))delete SET_VALUES[id];
  });
  SET_DIRTY=Object.keys(SET_VALUES).length>0;
}
function closeSettings(){
  if(NEW_TOKEN&&!NEW_TOKEN_COPIED){toast('请先复制新令牌，否则将无法再次登录');return;}
  discardConfirm(function(){closeModal('setOverlay');});
}
async function showSec(sec){
  if(NEW_TOKEN&&!NEW_TOKEN_COPIED&&sec!=='security'){toast('请先复制新令牌，否则将无法再次登录');return;}
  SET_SEC=sec;
  nav(sec);var p=$('#setPane');
  p.scrollTop=0;
  if(sec==='general'){
    var curT=localStorage.getItem('pd_theme')||'system';
    p.innerHTML='<p class="hint">外观与显示，修改后立即生效。</p>'+
      '<div class="set-group"><div class="sg-title">外观</div>'+
      '<div class="set-row"><div><div class="k">主题</div><div class="d">跟随系统或指定深浅色，仅本机保存</div></div><div class="seg" role="group" aria-label="主题"><button type="button" class="seg-opt'+(curT==='system'?' on':'')+'" data-theme-opt="system" aria-pressed="'+(curT==='system'?'true':'false')+'" onclick="setTheme(\'system\')"><i data-lucide="monitor" aria-hidden="true"></i>跟随系统</button><button type="button" class="seg-opt'+(curT==='light'?' on':'')+'" data-theme-opt="light" aria-pressed="'+(curT==='light'?'true':'false')+'" onclick="setTheme(\'light\')"><i data-lucide="sun" aria-hidden="true"></i>浅色</button><button type="button" class="seg-opt'+(curT==='dark'?' on':'')+'" data-theme-opt="dark" aria-pressed="'+(curT==='dark'?'true':'false')+'" onclick="setTheme(\'dark\')"><i data-lucide="moon" aria-hidden="true"></i>深色</button></div></div>'+
      '<div class="set-row col"><div><div class="k">配色方案</div><div class="d">切换本站的主题色</div></div>'+schemePicker()+'</div>'+
      '</div>'+
      '<div class="set-group"><div class="sg-title">显示</div>'+
      '<div class="set-row col"><div><div class="k">状态时间线</div><div class="d">时间线范围</div></div><div class="seg" role="group" aria-label="状态时间线">'+[['both','全部'],['24h','24h'],['1h','1h'],['none','关闭']].map(function(o){return '<button type="button" class="seg-opt'+(timelineMode()===o[0]?' on':'')+'" data-tl-opt="'+o[0]+'" aria-pressed="'+(timelineMode()===o[0]?'true':'false')+'" onclick="setTimelineMode(\''+o[0]+'\')">'+o[1]+'</button>';}).join('')+'</div></div>'+
      '<div class="set-row col"><div><div class="k">卡片默认显示</div><div class="d">默认展开或折叠</div></div><div class="seg" role="group" aria-label="卡片默认显示">'+[['expanded','展开'],['collapsed','折叠']].map(function(o){return '<button type="button" class="seg-opt'+(foldDefault()===o[0]?' on':'')+'" data-fold-opt="'+o[0]+'" aria-pressed="'+(foldDefault()===o[0]?'true':'false')+'" onclick="setFoldDefault(\''+o[0]+'\')">'+o[1]+'</button>';}).join('')+'</div></div>'+
      '<div class="set-row"><div><div class="k">显示服务端设备</div><div class="d">隐藏后仅不在面板显示</div></div><label class="sw"><input type="checkbox" role="switch" aria-checked="false" id="gShowLocal" aria-label="显示服务端设备" onchange="toggleShowLocal(this.checked)"'+((DATA&&DATA.devices.some(function(d){return d.is_local&&!d.hidden;}))?' checked':'')+'><span class="sw-track"><span class="sw-thumb"></span></span></label></div>'+
      '<div class="set-row"><div><div class="k">显示来源 IP</div><div class="d">在设备名后显示最近上报的 IPv4</div></div><label class="sw"><input type="checkbox" role="switch" aria-checked="'+(CFG.show_ip!==false?'true':'false')+'" id="gShowIp" aria-label="显示来源 IP" onchange="toggleShowIp(this.checked)"'+(CFG.show_ip!==false?' checked':'')+'><span class="sw-track"><span class="sw-thumb"></span></span></label></div>'+
      '</div>'+
      '<div class="set-group"><div class="sg-title">运行参数</div>'+
      '<div class="set-row"><div><div class="k">基础 URL</div><div class="d">上报地址的域名前缀，留空用当前地址</div></div><input type="text" id="gBase" data-enter="saveGeneral()" value="'+((CFG.base_url||'').replace(/"/g,'&quot;'))+'" placeholder="https://你的域名"></div>'+
      '<div class="set-row"><div><div class="k">超时检查间隔</div><div class="d">服务端检查超时的周期（秒）</div></div><input type="number" id="gCi" min="10" data-enter="saveGeneral()" onblur="generalAuto()" value="'+(CFG.check_interval||10)+'"></div>'+
      '</div>'+
      '';
  }else if(sec==='notify'){
    p.innerHTML='<p class="hint">设备离线或恢复时通过 Bark 推送到手机。</p>'+
      '<div class="set-group"><div class="sg-title">设备通知开关</div><p class="hint">关闭后不再推送，状态照常记录。</p>'+
      '<div class="set-row"><div><div class="k">全部设备</div><div class="d">一键开启或关闭</div></div><label class="sw"><input type="checkbox" role="switch" aria-checked="true" id="swAll" aria-label="全部设备通知开关" onchange="toggleAll(this.checked)"><span class="sw-track"><span class="sw-thumb"></span></span></label></div>'+
      '<div id="notifyDevs"></div></div>'+
      '<div class="set-group"><div class="sg-title">推送目标</div>'+
      '<div class="set-row"><div><div class="k">Bark URL</div><div class="d">包含设备 key 的完整地址</div></div>'+
      '<div class="sNew-wrap"><input type="text" id="nBark" onblur="barkAuto()" value="'+(CFG.bark_url||'').replace(/"/g,'&quot;')+'" placeholder="https://push.example.com/yourkey" data-enter="saveBark()" class="wide" autocomplete="off" spellcheck="false"><button class="btn sm" id="nTestBtn" onclick="testNotify()">测试</button></div></div>'+
      '</div>'+
      '<div class="set-group"><div class="sg-title">提醒方式</div>'+
      '<div class="set-row col"><div><div class="k">通知级别</div><div class="d">离线通知的送达级别</div></div><input type="hidden" id="nLevel" value="'+(CFG.bark_level||'timeSensitive')+'"><div class="seg" role="group" aria-label="通知级别">'+[['timeSensitive','时效'],['active','普通'],['passive','静默'],['critical','重要']].map(function(o){var on=(CFG.bark_level||'timeSensitive')===o[0];return '<button type="button" class="seg-opt'+(on?' on':'')+'" data-level-opt="'+o[0]+'" aria-pressed="'+(on?'true':'false')+'" onclick="setNotifyLevel(\''+o[0]+'\')">'+o[1]+'</button>';}).join('')+'</div></div>'+
      '<div id="criticalOpts" style="display:'+(CFG.bark_level==='critical'?'block':'none')+'">'+
      '<div class="set-row"><div><div class="k">重要警告音量</div><div class="d">0-10，仅 critical 生效</div></div><select id="nVolume" onchange="barkAuto()">'+Array.from({length:11},function(_,i){return '<option value="'+i+'"'+(i===(CFG.bark_volume!=null?CFG.bark_volume:5)?' selected':'')+'>'+i+'</option>';}).join('')+'</select></div>'+
      '<div class="set-row"><div><div class="k">循环响铃</div><div class="d">响铃 30 秒，仅 critical 生效</div></div><label class="sw"><input type="checkbox" role="switch" aria-checked="'+(CFG.bark_call==='1'?'true':'false')+'" id="nCall" onchange="barkAuto()" aria-label="循环响铃"'+(CFG.bark_call==='1'?' checked':'')+'><span class="sw-track"><span class="sw-thumb"></span></span></label></div>'+
      '</div>'+
      '<div class="set-row"><div><div class="k">提示音</div><div class="d">通知铃声，留空用 App 默认</div></div><select id="nSound" onchange="barkAuto()">'+soundOptions()+'</select></div>'+
      '<div class="set-row"><div><div class="k">通知分组</div><div class="d">通知中心的折叠分组</div></div><input type="text" id="nGroup" maxlength="40" onblur="barkAuto()" value="'+(CFG.bark_group||'').replace(/"/g,'&quot;')+'" placeholder="pulsesdeck"></div>'+
      '</div>'+
      '<div class="set-group"><div class="sg-title">可选增强</div>'+
      '<div class="set-row"><div><div class="k">离线图标</div><div class="d">离线通知的图标 URL，可留空</div></div><input type="text" id="nIconOff" class="wide" onblur="barkAuto()" placeholder="https://..." value="'+(CFG.bark_icon_offline||'').replace(/"/g,'&quot;')+'"></div>'+
      '<div class="set-row"><div><div class="k">在线图标</div><div class="d">恢复通知的图标 URL，可留空</div></div><input type="text" id="nIconOn" class="wide" onblur="barkAuto()" placeholder="https://..." value="'+(CFG.bark_icon_online||'').replace(/"/g,'&quot;')+'"></div>'+
      '<div class="set-row"><div><div class="k">点击跳转</div><div class="d">点击通知打开的页面，可空</div></div><input type="text" id="nClick" class="wide" onblur="barkAuto()" value="'+(CFG.bark_click_url||'').replace(/"/g,'&quot;')+'" placeholder="https://..."></div>'+
      '</div>'+
      '';
    renderNotifyList();
    }else if(sec==='data'){
    var allDevs=(DATA&&DATA.devices)||[];
    var devCount=allDevs.length;
    var evCount=allDevs.reduce(function(n,d){return n+((d.events||[]).length);},0);
    var upDevs=allDevs.filter(function(d){return (d.events||[]).some(function(e){return e.kind==='up'||e.kind==='register';});}).length;
    p.innerHTML='<p class="hint">管理设备与历史数据。</p>'+
      '<div class="set-group"><div class="sg-title">新增设备</div>'+
      '<div class="add-form">'+
      '<div class="set-row"><div><div class="k">设备名称</div><div class="d">1-24 位，支持中文、字母、数字、空格、. () - _</div></div>'+
      '<div class="sNew-wrap"><input type="text" id="aName" maxlength="24" placeholder="如 书房 NAS" data-enter="addDevice()" autocomplete="off" autocapitalize="off" autocorrect="off" spellcheck="false" name="pd-new-device"><button class="btn" id="aSubmit" onclick="addDevice()">新增</button></div></div>'+
      '<div class="add-result" id="aResult" style="display:none"></div>'+
      '<div class="add-success" id="aSuccess" style="display:none">'+
        '<div class="add-success-head"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M22 11.08V12a10 10 0 1 1-5.93-9.14"></path><polyline points="22 4 12 14.01 9 11.01"></polyline></svg><span>新增成功</span></div>'+
        '<div class="add-success-name" id="aSuccessName"></div>'+
        '<input type="text" class="add-success-url" id="aSuccessUrl" readonly aria-label="上报 URL">'+
        '<div class="add-success-actions"><button type="button" class="btn sm" onclick="copyText($(\'#aSuccessUrl\').value)">复制上报 URL</button><button type="button" class="btn ghost sm" onclick="openAddedDevice()">去设备信息页</button></div>'+
      '</div>'+
      '</div></div>'+
      '<p class="hint" style="margin-top:18px">清空操作不可撤销。</p>'+
      '<div class="set-group"><div class="sg-title">历史数据</div>'+
      '<div class="set-row"><div><div class="k">掉线事件</div><div class="d">所有设备的上下线记录，不可恢复</div></div><button class="btn danger sm" onclick="clearEvents()">清空</button></div>'+
      '<div class="set-row"><div><div class="k">事件记录</div><div class="d">当前保存的上线/离线记录条数</div></div><div style="font-size:16px;font-weight:700;font-variant-numeric:tabular-nums">'+evCount+'</div></div>'+
      '<div class="set-row"><div><div class="k">累计上线设备</div><div class="d">有过上线记录的设备数（含已隐藏）</div></div><div style="font-size:16px;font-weight:700;font-variant-numeric:tabular-nums">'+upDevs+'</div></div>'+
      '<div class="set-row"><div><div class="k">当前设备</div><div class="d">面板中在管的设备数量</div></div><div style="font-size:16px;font-weight:700;font-variant-numeric:tabular-nums">'+devCount+'</div></div>'+
      '</div>'+
      '<div class="set-group" style="margin-top:24px"><div class="sg-title">运行信息</div>'+
      '<div class="set-row col"><div><div class="k">配置文件</div><div class="d">服务级设置存放位置</div></div><button type="button" class="path-val" data-copy-path="'+(CFG.config_path||'').replace(/"/g,'&quot;')+'" data-tip="点击复制" aria-label="复制配置文件路径">'+(CFG.config_path||'')+'</button></div>'+
      '<div class="set-row col"><div><div class="k">数据库</div><div class="d">设备与事件数据</div></div><button type="button" class="path-val" data-copy-path="'+(CFG.db_path||'').replace(/"/g,'&quot;')+'" data-tip="点击复制" aria-label="复制数据库路径">'+(CFG.db_path||'')+'</button></div>'+
      '<div class="set-row col"><div><div class="k">日志</div><div class="d">按系统自动选择</div></div><button type="button" class="path-val" data-copy-path="'+(CFG.log_path||'').replace(/"/g,'&quot;')+'" data-tip="点击复制" aria-label="复制日志路径">'+(CFG.log_path||'')+'</button></div>'+
      '</div>';
    var ar=$('#aResult');if(ar){ar.style.display='none';ar.textContent='';}
    renderAddSuccess();
    var an=$('#aName');if(an)an.value='';
    delete SET_VALUES.aName;
    }else if(sec==='security'){
    p.innerHTML='<p class="hint">管理令牌用于访问控制面板与所有设置接口。</p>'+
      '<div class="set-group" id="sTokenGroup"><div class="sg-title" id="sTokenTitle">'+(NEW_TOKEN?'新令牌待保存':'管理令牌')+'</div>'+
      '<div class="set-row nowrap no-line" id="sResetRow"'+(NEW_TOKEN?' style="display:none"':'')+'><div><div class="k">重置令牌</div><div class="d">自动生成 24 位随机串，旧令牌立即失效</div></div><button type="button" class="btn danger sm" id="sResetBtn" onclick="resetToken()">重置令牌</button></div>'+
      '<div id="sNewResult" style="display:none;margin-top:10px;padding:12px;border:1px solid var(--red);border-radius:10px;background:var(--red-bg)">'+
        '<div style="font-size:13px;font-weight:600;color:var(--red);margin-bottom:4px">新令牌已生效，请立即复制保存</div>'+
        '<div style="font-size:11.5px;color:var(--sub);margin-bottom:8px">当前登录已自动切换为新令牌，不会踢出。请先点「复制新令牌」，确认已保存后再点「前往登录页」或「退出登录」。离开或刷新后此令牌不再显示，但仍可在服务端 config.json 中找到。</div>'+
        '<div style="font-family:ui-monospace,Consolas,Menlo,monospace;font-size:13px;word-break:break-all;user-select:all;background:var(--card);border:1px solid var(--line);border-radius:7px;padding:8px 10px" id="sNewToken"></div>'+
        '<div style="display:flex;gap:8px;margin-top:10px;flex-wrap:wrap">'+
          '<button type="button" class="btn sm" id="sCopyBtn" onclick="copyNewToken()">复制新令牌</button>'+
          '<button type="button" class="btn success sm" id="sGotoLoginBtn" onclick="logout()" disabled>前往登录页</button>'+
          '<button type="button" class="btn ghost sm" id="sManualBtn" onclick="manualTokenSaved()" style="display:none">我已手动保存</button>'+
        '</div>'+
      '</div>'+
      '<div class="err" id="sErr"></div>'+
      '</div>'+
      '<div class="set-group"><div class="sg-title">会话</div>'+
      '<div class="set-row nowrap"><div><div class="k">退出登录</div><div class="d">清除本机令牌，下次需重新输入</div></div><button class="btn danger-soft sm" id="sLogoutBtn" onclick="logout()"'+(NEW_TOKEN&&!NEW_TOKEN_COPIED?' disabled':'')+'>退出登录</button></div></div>';
  }else if(sec==='about'){
    var repo=(CFG.repo_url||'').replace(/"/g,'&quot;');
    p.innerHTML=
      '<div class="about-hero">'+
        '<img class="about-icon" src="/icon.svg" alt="">'+
        '<div class="about-title">PulseDeck</div>'+
        (repo?'<a class="about-ver about-ver-link" href="'+repo+'" target="_blank" rel="noopener" data-tip="点击打开项目 GitHub 页面" aria-label="v'+(CFG.version||'?')+'，点击打开项目 GitHub 页面">v'+(CFG.version||'?')+'</a>':'<div class="about-ver">v'+(CFG.version||'?')+'</div>')+
        '<div class="about-tagline">设备在线脉搏台</div>'+
        '<div class="about-chips"><span class="chip">Python 3 标准库</span><span class="chip">SQLite</span><span class="chip">Bark 推送</span><span class="chip">PWA</span></div>'+
      '</div>'+
      '<div class="set-group"><div class="sg-title">它做什么</div>'+
        '<div class="about-list">'+
          '<div class="about-li"><i data-lucide="activity" aria-hidden="true"></i><span>设备按固定周期向服务端上报心跳</span></div>'+
          '<div class="about-li"><i data-lucide="bell-ring" aria-hidden="true"></i><span>超时未上报即判离线并推送通知</span></div>'+
          '<div class="about-li"><i data-lucide="history" aria-hidden="true"></i><span>记录每次上下线，卡片上显示状态时间线</span></div>'+
          '<div class="about-li"><i data-lucide="smartphone" aria-hidden="true"></i><span>可装成手机桌面应用，支持深浅色与多套配色</span></div>'+
        '</div>'+
      '</div>'+
      '';
  }
  restoreValues();
  SET_BASE={};
  SAVE_FIELDS.forEach(function(id){var el=document.getElementById(id);if(el)SET_BASE[id]=fieldVal(el);});
  watchDirty();
  if(sec==='security'){var nr=$('#sNewResult');if(nr&&NEW_TOKEN){nr.style.display='';$('#sNewToken').textContent=NEW_TOKEN;}syncTokenGate();}
  icons();
}
async function persistGeneral(close){
  var ci=parseInt($('#gCi').value);
  if(!(ci>=10)){toast('探测间隔至少 10 秒');return;}
  var base=$('#gBase')?$('#gBase').value.trim():'';
  var oldBase=CFG.base_url||'';
  var body={check_interval:ci};
  if(base||oldBase) body.base_url=base;
  var r=await api('/api/config',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(body)});
  var j=await r.json();
  if(!j.ok){toast(j.error||'失败');return;}
  CFG.check_interval=ci;CFG.base_url=base;
  if(DATA)render();
  var baseChanged=(base!==oldBase);
  if(close){
    toast('已保存');
    if(baseChanged){
      await askConfirm('基础 URL 已更新','所有设备的上报 URL 前缀已变化，设备端定时任务里的地址需要同步更新，否则会停止上报。请到每台设备编辑弹窗复制新的上报 URL。','我知道了');
    }
    SET_DIRTY=false;SET_VALUES={};
    closeModal('setOverlay');
  }else{
    ['gCi','gBase'].forEach(function(id){delete SET_VALUES[id];SET_BASE[id]=fieldVal(document.getElementById(id));});
    SET_DIRTY=Object.keys(SET_VALUES).length>0;
    toast('已保存');
    if(baseChanged){
      await askConfirm('基础 URL 已更新','所有设备的上报 URL 前缀已变化，设备端定时任务里的地址需要同步更新，否则会停止上报。请到每台设备编辑弹窗复制新的上报 URL。','我知道了');
    }
  }
}
function saveGeneral(){return persistGeneral(true);}
function generalAuto(){return persistGeneral(false);}
function toggleShowLocal(on){
  var loc=(DATA&&DATA.devices||[]).find(function(d){return d.is_local;});
  if(!loc)return;
  api('/api/hide',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({token:loc.token,hidden:!on})}).then(function(r){if(r.ok){load();toast(on?'已显示服务端':'已隐藏服务端');}});
}
async function toggleShowIp(on){
  var r=await api('/api/config',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({show_ip:on})});
  if(r.ok){if(CFG)CFG.show_ip=on;render();toast(on?'已显示来源 IP':'已隐藏来源 IP');}
  else toast('保存失败');
}
function setNotifyLevel(v){
  $('#nLevel').value=v;
  document.querySelectorAll('[data-level-opt]').forEach(function(b){
    var on=b.getAttribute('data-level-opt')===v;
    b.classList.toggle('on',on);b.setAttribute('aria-pressed',on?'true':'false');
  });
  $('#criticalOpts').style.display=(v==='critical')?'block':'none';
  barkAuto();
}
/* 通知设置里的字段都没有副作用，失焦即保存，不必点「保存并关闭」。
   select/checkbox 用 onchange，文本框用 onblur；close=true 是「保存并关闭」按钮。 */
async function persistBark(close){
  if(!AUTH||!$('#nBark'))return;
  var u=$('#nBark').value.trim();
  var body={bark_url:u,bark_level:$('#nLevel').value,bark_sound:$('#nSound').value.trim(),bark_group:$('#nGroup').value.trim(),bark_icon_offline:$('#nIconOff').value.trim(),bark_icon_online:$('#nIconOn').value.trim(),bark_click_url:$('#nClick').value.trim(),bark_volume:parseInt($('#nVolume').value),bark_call:$('#nCall').checked?'1':''};
  var r=await api('/api/config',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(body)});
  var j=await r.json();
  if(j.ok){
    Object.assign(CFG,body);
    if(close){SET_DIRTY=false;SET_VALUES={};closeModal('setOverlay');}
    else{
      // 自动保存后清掉这些字段的脏标记，避免关闭设置时弹「放弃未保存」
      ['nBark','nLevel','nSound','nGroup','nIconOff','nIconOn','nClick','nVolume','nCall'].forEach(function(id){
        delete SET_VALUES[id];
        SET_BASE[id]=fieldVal(document.getElementById(id));
      });
      SET_DIRTY=Object.keys(SET_VALUES).length>0;
      toast('已保存');
    }
  }else toast(j.error||'失败');
}
function saveBark(){return persistBark(true);}
function barkAuto(){return persistBark(false);}
async function testNotify(){
  var b=$('#nTestBtn');if(b)b.disabled=true;
  try{
    var r=await api('/api/test-notify',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({})});
    toast(r.ok?'发送测试通知成功，请检查设备端有没有收到通知':'发送测试通知失败，请检查 Bark URL 是否正确');
  }catch(e){toast('发送测试通知失败：网络错误');}
  if(b)b.disabled=false;
}
async function clearEvents(){
  if(!await askConfirm('清空掉线事件','将删除所有设备的上线与离线记录，状态时间线与历史动态会一并清空。此操作不可撤销，设备及其配置不受影响。','确认清空',{cancelText:'取消',danger:true}))return;
  var r=await api('/api/clear-events',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({})});
  if(r.ok){toast('已清空全部掉线事件');load();}else toast('失败');
}
var NEW_TOKEN='',NEW_TOKEN_COPIED=false;
function syncTokenGate(){
  var ready=!NEW_TOKEN||NEW_TOKEN_COPIED;
  var cb=$('#sCopyBtn'),gl=$('#sGotoLoginBtn'),lo=$('#sLogoutBtn'),rb=$('#sResetBtn'),row=$('#sResetRow'),title=$('#sTokenTitle');
  if(cb){cb.disabled=NEW_TOKEN_COPIED;cb.textContent=NEW_TOKEN_COPIED?'已复制':'复制新令牌';cb.className=NEW_TOKEN_COPIED?'btn muted sm':'btn sm';}
  if(gl)gl.disabled=!ready;
  if(lo)lo.disabled=!ready;
  if(row)row.style.display=NEW_TOKEN?'none':'';
  if(rb)rb.disabled=!!NEW_TOKEN;
  if(title)title.textContent=NEW_TOKEN?'新令牌待保存':'管理令牌';
}
function genRandomToken(n){
  var chars='0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz';
  var arr=new Uint32Array(n),out='';
  if(window.crypto&&crypto.getRandomValues)crypto.getRandomValues(arr);
  else for(var k=0;k<n;k++)arr[k]=Math.floor(Math.random()*0x100000000);
  for(var i=0;i<n;i++)out+=chars[arr[i]%chars.length];
  return out;
}
async function resetToken(){
  if(NEW_TOKEN){toast('请先完成当前新令牌的保存');return;}
  var n=genRandomToken(24);
  if(!await askConfirm('重置管理令牌','将生成新的 24 位随机令牌，旧令牌立即失效。新令牌生成后会显示一次，请务必复制保存。','确认重置',{cancelText:'取消',danger:true}))return;
  var r=await api('/api/change-token',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({new_token:n})});
  var j=await r.json();
  if(!j.ok){$('#sErr').textContent=j.error||'重置失败';return;}
  AUTH=n;
  localStorage.setItem('pd_token',n);
  NEW_TOKEN=n;NEW_TOKEN_COPIED=false;
  $('#sErr').textContent='';
  $('#sNewToken').textContent=n;
  $('#sNewResult').style.display='';
  var mb=$('#sManualBtn');if(mb)mb.style.display='none';
  syncTokenGate();
  toast('新令牌已生成，请复制保存');
}
async function copyNewToken(){
  if(!NEW_TOKEN||NEW_TOKEN_COPIED)return;
  var ok=await copyText(NEW_TOKEN);
  if(!ok){var mb=$('#sManualBtn');if(mb)mb.style.display='';toast('自动复制失败，请长按上方令牌手动复制后点「我已手动保存」');return;}
  NEW_TOKEN_COPIED=true;
  syncTokenGate();
  toast('已复制新令牌，请妥善保存');
}
function manualTokenSaved(){
  if(!NEW_TOKEN)return;
  NEW_TOKEN_COPIED=true;
  syncTokenGate();
  toast('已确认保存新令牌');
}
function logout(){AUTH='';localStorage.removeItem('pd_token');NEW_TOKEN='';NEW_TOKEN_COPIED=false;showLogin();}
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
  $('#loginOverlay').classList.add('open');syncModalLock();
  $('#loginToken').value=''; $('#loginErr').textContent='';
  if(!TOUCH_UI)setTimeout(function(){try{$('#loginToken').focus();}catch(e){}},50);
}
async function doLogin(){
  var t=$('#loginToken').value.trim();
  if(!t){$('#loginErr').textContent='请输入令牌';return;}
  var prev=localStorage.getItem('pd_token')||'';
  AUTH=t;
  try{
    var r=await api('/api/dashboard');
    if(r.status===401){AUTH='';$('#loginErr').textContent='令牌错误';return;}
    localStorage.setItem('pd_token',t);
    DATA=await r.json();
    document.body.classList.remove('locked');
    var app=$('.app');if(app)app.inert=false;
    $('#loginOverlay').classList.remove('open');syncModalLock();
    render();
    await boot();
    // 令牌更新后主动重载一次，让 iOS Safari 重新评估登录表单并弹出「更新密码」
    // 用令牌值做标记：每次新令牌只刷一次，避免死循环，也不会因旧标记阻止后续新令牌
    if(t!==prev&&sessionStorage.getItem('pd_pw_reloaded_token')!==t){
      sessionStorage.setItem('pd_pw_reloaded_token',t);
      setTimeout(function(){location.reload();},300);
    }
  }catch(e){AUTH='';$('#loginErr').textContent='网络错误';}
}
async function boot(){
  if(!AUTH){showLogin();return;}
  try{var r=await api('/api/config');if(r.status===401){showLogin();return;}CFG=await r.json();}catch(e){CFG={version:'?',check_interval:10,bark_url:'',tag_library:[],repo_url:''};}
  await load();
}
if('serviceWorker' in navigator){navigator.serviceWorker.register('/sw.js').catch(function(){});}
boot();setInterval(function(){if(!REORDER)load();},10000);
setInterval(function(){
  document.querySelectorAll('.tick[data-ts]').forEach(function(el){
    var ts=parseFloat(el.getAttribute('data-ts'));
    if(!isNaN(ts))el.textContent=fmtDurFull(Date.now()/1000-ts);
  });
},1000);
</script>
</body>
</html>"""
PAGE = PAGE.replace("__TAG_GROUPS__", _json.dumps(DEFAULT_TAG_GROUPS, ensure_ascii=False))

