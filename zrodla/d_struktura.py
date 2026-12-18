"""Wariant D – Rulity MODERN, język „Panele” (jasne tło, granatowy panel, białe karty)."""
from wspolne import *

S = 'modern'

CSS = r'''
:root{--ink:#1a3c58;--ink-2:#214c70;--navy-accent:#1e3a8a;--blue:#2563eb;--muted:#4a6278;--white:#fff;--paper:#f3f8fc;--paper-2:#e8f1f9;--ice:#d7e6f3;--kicker:#93b9f5;
--red:#B3261E;--grey:#62778b;--grey-ring:#9fb3c6;--gold:#9A6B12;--gold-dot:#C99A3B;--r-panel:40px;--r-card:24px;--r-photo:8px;--gap:28px;--f:"Archivo",system-ui,sans-serif}
*{box-sizing:border-box;margin:0;padding:0}
html{scroll-behavior:smooth;scroll-padding-top:24px}
body{font:400 17px/1.5 var(--f);color:var(--ink);background:linear-gradient(180deg,var(--paper),var(--paper-2)) fixed;-webkit-font-smoothing:antialiased}
img{display:block;max-width:100%;height:auto}
a{color:inherit}
a[aria-disabled]{text-decoration:none;cursor:default}
b,strong{font-weight:700}
:focus-visible{outline:3px solid var(--blue);outline-offset:3px}
.skip{position:absolute;left:-9999px;top:0}.skip:focus{left:16px;top:16px;z-index:99;background:#fff;padding:10px 16px;border-radius:999px}
.wrap{max-width:1216px;margin:0 auto;padding:0 64px}
.kick{font:700 13px/1.2 var(--f);letter-spacing:.14em;text-transform:uppercase;color:var(--blue)}
.on-ink .kick{color:var(--kicker)}
h1,h2,h3{font-weight:700;letter-spacing:-.02em;line-height:1.08}
h2{font-size:clamp(32px,3.6vw,46px);margin-top:12px}
.sec{padding:96px 0 0}
.sec-head{display:grid;grid-template-columns:1fr 1fr;gap:48px;align-items:end;margin-bottom:40px}
.sec-head p{color:var(--muted);font-size:18px;max-width:34em}
.card{background:#fff;border:1px solid var(--ice);border-radius:var(--r-card);padding:36px}
.mk{display:inline-block;width:10px;height:10px;border-radius:2px;background:var(--blue);flex:none}
.pill{display:inline-flex;align-items:center;gap:8px;border-radius:999px;padding:12px 22px;font:600 15px/1 var(--f);text-decoration:none;white-space:nowrap}
.pill-blue{background:var(--blue);color:#fff}.pill-blue:hover{background:var(--navy-accent)}
.pill-tag{border:1px solid rgba(255,255,255,.35);color:#fff;padding:7px 14px;font-weight:500;font-size:13px}
.pill-ink{background:var(--ink);color:#fff}
.pill-line{border:1px solid rgba(255,255,255,.6);color:#fff}.pill-line:hover{background:rgba(255,255,255,.08)}
.pill-out{border:1px solid var(--ice);color:var(--ink);background:#fff}.pill-out:hover{border-color:var(--blue)}

/* ---- panel nagłówka ---- */
.panel{position:relative;overflow:hidden;background:linear-gradient(180deg,var(--ink),var(--ink-2));color:#fff;border-radius:0 0 var(--r-panel) var(--r-panel);padding:28px 0 112px}
.sygnet{position:absolute;right:-170px;top:-60px;width:560px;opacity:.75;transform:rotate(14.88deg);filter:blur(2.5px);pointer-events:none}
.topbar{position:relative;display:flex;align-items:center;gap:28px}
.topbar .logo{flex:none}
.topbar .logo img{height:46px;width:auto;max-width:none}
.topbar nav{display:flex;gap:26px;margin-left:auto;font-size:15px;font-weight:500}
.topbar nav a{color:#fff;opacity:.92}
.menu-btn{display:none;margin-left:auto;background:none;border:1px solid rgba(255,255,255,.35);color:#fff;border-radius:999px;padding:9px 16px;font:600 14px/1 var(--f);cursor:pointer}
.hero{position:relative;display:grid;grid-template-columns:7fr 5fr;gap:56px;margin-top:72px;align-items:start}
.hero h1{font-size:clamp(44px,5.4vw,72px);line-height:1.04;margin:18px 0 22px}
.hero .lead{font-size:20px;line-height:1.5;color:var(--ice);max-width:32em}
.hero .lead b{color:#fff}
.hero .acts{display:flex;gap:12px;flex-wrap:wrap;margin-top:32px}
.tagrow{display:flex;gap:10px;flex-wrap:wrap}

/* kalkulator pakietu w panelu */
.picker{background:#fff;color:var(--ink);border-radius:var(--r-card);padding:30px 30px 26px}
.picker h2{font-size:23px;margin:0 0 6px}
.picker>p{font-size:15px;color:var(--muted);margin-bottom:18px}
.picker fieldset{border:0;margin-bottom:16px}
.picker legend{font-size:12px;font-weight:700;letter-spacing:.14em;text-transform:uppercase;color:var(--muted);margin-bottom:8px}
.seg{display:grid;grid-template-columns:repeat(3,1fr);gap:6px}
.seg label{position:relative;cursor:pointer}
.seg input{position:absolute;inset:0;opacity:0;cursor:pointer}
.seg span{display:block;text-align:center;padding:11px 6px;border:1px solid var(--ice);border-radius:999px;font-size:14px;font-weight:600;transition:background-color .15s,color .15s,border-color .15s}
.seg input:checked+span{background:var(--ink);border-color:var(--ink);color:#fff}
.seg input:focus-visible+span{outline:3px solid var(--blue);outline-offset:2px}
.res{margin-top:6px;border-top:1px solid var(--ice);padding-top:18px}
.res .row{display:flex;justify-content:space-between;align-items:baseline}
.res .pkg{font-size:46px;font-weight:700;letter-spacing:-.02em;line-height:1}
.res .resp{font-size:14px;color:var(--muted)}
.res ul{list-style:none;margin:12px 0 16px;font-size:15px}
.res li{display:flex;gap:10px;align-items:center;padding:4px 0}
.res li::before{content:"";width:8px;height:8px;border-radius:2px;background:var(--blue)}
.res .pill{width:100%;justify-content:center}
.res .why{font-size:13px;color:var(--muted);margin-top:10px}

/* ---- rząd KPI ---- */
.kpis{position:relative;display:grid;grid-template-columns:1.2fr 1fr 1fr 1fr;gap:var(--gap);margin-top:-40px}
.kpi{border-radius:var(--r-card);padding:26px 28px;display:flex;align-items:center;justify-content:space-between;gap:16px;background:#fff;border:1px solid var(--ice)}
.kpi span{font-size:12px;font-weight:700;letter-spacing:.14em;text-transform:uppercase;color:var(--muted);line-height:1.35}
.kpi b{font-size:46px;letter-spacing:-.02em;line-height:1;white-space:nowrap}
.kpi.first{background:var(--blue);border-color:var(--blue);color:#fff}.kpi.first span{color:#fff}

/* ---- obszary ---- */
.areas{display:grid;grid-template-columns:repeat(3,1fr);gap:var(--gap)}
.area{display:flex;flex-direction:column}
.area h3{font-size:25px;margin:20px 0 10px}
.area .l{color:var(--muted);font-size:16px}
.area h4{font-size:12px;font-weight:700;letter-spacing:.14em;text-transform:uppercase;color:var(--muted);margin:22px 0 8px}
.area ul{list-style:none;flex:1}
.area li{display:flex;gap:10px;padding:7px 0;border-top:1px solid var(--ice);font-size:15px;line-height:1.45}
.area li .mk{margin-top:6px;width:8px;height:8px}
.area .more{margin-top:22px;font-weight:600;font-size:15px;color:var(--blue)}

/* ---- sytuacje (karty z ikoną) ---- */
.sit{display:grid;grid-template-columns:repeat(3,1fr);gap:var(--gap)}
.sit .card{padding:30px}
.sit h3{font-size:21px;margin:16px 0 8px}
.sit p{color:var(--muted);font-size:15.5px}

/* ---- pakiety: tabela statusów ---- */
.pk-cards{display:grid;grid-template-columns:repeat(3,1fr);gap:var(--gap);margin-bottom:var(--gap)}
.pk{position:relative}
.pk .tag{position:absolute;top:-14px;left:28px}
.pk h3{font-size:40px;letter-spacing:.02em}
.pk .aud{color:var(--muted);margin-top:6px}
.pk .resp{margin-top:18px;padding-top:16px;border-top:1px solid var(--ice);display:flex;justify-content:space-between;font-size:15px;color:var(--muted)}
.pk .resp b{color:var(--ink);font-size:20px}
.pk.hl,.pk.wyr{border-color:var(--blue);box-shadow:inset 0 0 0 1px var(--blue)}
.tbl{overflow-x:auto}
.tbl table{width:100%;min-width:820px;border-collapse:collapse;font-size:15px}
.tbl th,.tbl td{text-align:left;padding:14px 16px;border-bottom:1px solid var(--ice);vertical-align:top}
.tbl thead th{font-size:12px;font-weight:700;letter-spacing:.14em;color:var(--muted);text-transform:uppercase}
.tbl col.c{width:17%}
.tbl td.s b{display:block}
.tbl td.s span{display:block;color:var(--muted);font-size:14px;margin-top:3px;line-height:1.45}
.tbl tr.grp td{font-size:12px;font-weight:700;letter-spacing:.14em;text-transform:uppercase;color:var(--ink);padding-top:26px}
.tbl .hl{background:#eef4fe}
.st{display:inline-flex;align-items:center;gap:8px;font-weight:600}
.st i{width:9px;height:9px;border-radius:50%;background:var(--blue)}
.st.no{color:var(--grey);font-weight:500}.st.no i{background:none;border:1.5px solid var(--grey-ring)}
.note{color:var(--muted);font-size:14px;margin-top:16px}

/* ---- NIS2 ---- */
.nis{display:grid;grid-template-columns:5fr 7fr;gap:var(--gap)}
.nav-card{background:linear-gradient(180deg,var(--ink),var(--ink-2));color:#fff;border-radius:var(--r-card);padding:40px}
.nav-card h2{font-size:clamp(30px,3vw,40px)}
.nav-card p{color:var(--ice);margin-top:14px}
.nav-card .date{margin-top:30px;padding-top:24px;border-top:1px solid rgba(215,230,243,.25);display:flex;align-items:baseline;gap:16px}
.nav-card .date b{font-size:52px;letter-spacing:-.02em;line-height:1}
.nav-card .date span{color:var(--ice);font-size:15px}
.ent{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin-top:26px}
.ent div{border:1px solid rgba(255,255,255,.35);border-radius:18px;padding:16px 18px}
.ent b{display:block;font-size:17px}
.ent span{font-size:14px;color:var(--ice)}
.nis-right{display:grid;gap:var(--gap)}
.nis-kpi{display:grid;grid-template-columns:repeat(3,1fr);gap:var(--gap)}
.nis-kpi .card{padding:26px}
.nis-kpi b{display:block;white-space:nowrap;font-size:34px;letter-spacing:-.02em;line-height:1;margin:14px 0 8px}
.nis-kpi b.red{color:var(--red)}
.nis-kpi p{color:var(--muted);font-size:14.5px}
.check{display:grid;grid-template-columns:1fr 1fr;gap:18px 24px;align-items:start}
.check h3{grid-column:1/-1;font-size:22px}
.check .f label,.check legend{display:block;font-size:12px;font-weight:700;letter-spacing:.14em;text-transform:uppercase;color:var(--muted);margin-bottom:8px}
.check fieldset{border:0;grid-column:1/-1}
.check input[type=number]{width:100%;border:1px solid var(--ice);border-radius:14px;padding:13px 16px;font:600 17px var(--f);color:var(--ink)}
.verdict{grid-column:1/-1;border:1px solid var(--ice);border-left:10px solid var(--blue);border-radius:20px;padding:18px 22px}
.verdict small{display:block;font-size:12px;font-weight:700;letter-spacing:.14em;text-transform:uppercase;margin-bottom:4px}
.verdict b{font-size:20px}
.verdict p{color:var(--muted);font-size:15px;margin-top:4px}
.verdict[data-k=kluczowy]{border-left-color:var(--red)}.verdict[data-k=kluczowy] small{color:var(--red)}
.verdict[data-k=wazny]{border-left-color:var(--gold)}.verdict[data-k=wazny] small{color:var(--gold)}
.verdict[data-k=ponizej]{border-left-color:var(--blue)}.verdict[data-k=ponizej] small{color:var(--blue)}
.legal{grid-column:1/-1;font-size:13px;color:var(--muted)}
.steps3{display:grid;grid-template-columns:repeat(3,1fr);gap:var(--gap);margin-top:var(--gap)}
.steps3 .card{padding:28px;display:flex;gap:16px;align-items:flex-start}
.steps3 .n{flex:none;width:40px;height:40px;border-radius:50%;background:var(--blue);color:#fff;display:grid;place-items:center;font-weight:700}
.steps3 h3{font-size:19px;margin-bottom:6px}
.steps3 p{color:var(--muted);font-size:15px}

/* ---- rynki: mapa + KM3 ---- */
.atlas{display:grid;grid-template-columns:6fr 6fr;gap:var(--gap);align-items:start}
.map-card{padding:24px}
.eumap{display:block;width:100%;height:auto}
.eumap path{stroke:#fff;stroke-width:1.3;transition:fill .15s}
.eumap .m-x{fill:#e4edf6}.eumap .m-eu{fill:#c9dcee;cursor:pointer}.eumap .m-reg{fill:rgba(37,99,235,.28);cursor:pointer}
.eumap .m-dot{fill:#c9dcee;stroke:#fff;stroke-width:2;cursor:pointer}
.eumap .on{fill:var(--blue)!important}
.eumap path:focus{outline:none;fill:var(--blue);stroke:var(--ink);stroke-width:2}
.legend{display:flex;gap:22px;flex-wrap:wrap;font-size:14px;color:var(--muted);margin-top:14px}
.legend span{display:flex;gap:8px;align-items:center}.legend i{width:16px;height:16px;border-radius:3px}
.sel{display:flex;gap:16px;align-items:center;border-top:1px solid var(--ice);margin-top:18px;padding-top:18px}
.sel img{width:44px;height:44px}
.sel b{font-size:22px;display:block}
.sel span{color:var(--muted);font-size:14px}
.sel ul{list-style:none;margin-left:auto;font-size:14px;color:var(--muted)}
.sel li::before{content:"";display:inline-block;width:7px;height:7px;border-radius:2px;background:var(--blue);margin-right:8px;vertical-align:1px}
.pills{display:grid;grid-template-columns:repeat(3,1fr);gap:10px}
.pills button{all:unset;box-sizing:border-box;cursor:pointer;display:flex;align-items:center;gap:10px;background:#fff;border:1px solid var(--ice);border-radius:999px;padding:7px 14px 7px 7px;font-size:14.5px;font-weight:700;transition:border-color .15s,background-color .15s}
.pills button img{width:30px;height:30px}
.pills button.reg{border-style:dashed;background:var(--paper);font-weight:600;color:var(--muted)}
.pills button:hover,.pills button.on{border-color:var(--blue);background:#eef4fe}
.pills button:focus-visible{outline:3px solid var(--blue);outline-offset:2px}
.pills .noflag{width:30px;height:30px;border-radius:50%;background:var(--ice);display:grid;place-items:center;font-size:11px;color:var(--muted)}

/* ---- oś procesu ---- */
.axis{position:relative;padding-left:52px}
.axis::before{content:"";position:absolute;left:15px;top:20px;bottom:20px;width:6px;border-radius:3px;background:var(--ice)}
.axis .it{position:relative;margin-bottom:16px}
.axis .it::before{content:"";position:absolute;left:-52px;top:26px;width:36px;height:36px;border-radius:50%;background:var(--blue)}
.axis .it:last-child::before{background:var(--ink)}
.axis .card{padding:22px 28px;display:flex;gap:24px;align-items:baseline}
.axis b{font-size:20px;min-width:220px}
.axis p{color:var(--muted);font-size:15.5px}

/* ---- klienci + cytat ---- */
.logos{display:grid;grid-template-columns:repeat(8,1fr);gap:12px}
.logos div{background:#fff;border:1px solid var(--ice);border-radius:18px;height:86px;display:grid;place-items:center;padding:14px}
.logos img{max-height:32px;width:auto;filter:grayscale(1);opacity:.75;mix-blend-mode:multiply}
.quotes{display:grid;grid-template-columns:7fr 5fr;gap:var(--gap);margin-top:var(--gap)}
.q{padding:40px 40px 34px}
.q .mark{font:700 140px/.6 var(--f);color:var(--blue);height:54px}
.q blockquote{font-size:28px;line-height:1.32;font-weight:700;margin:10px 0 26px}
.who{display:flex;gap:16px;align-items:center}
.who .av{width:56px;height:56px;border-radius:50%;background:var(--ice);display:grid;place-items:center;font-weight:700;color:var(--ink);flex:none}
.who b{display:block}.who span{color:var(--muted);font-size:15px}
.bubble{background:linear-gradient(180deg,var(--ink),var(--ink-2));color:#fff;border-radius:28px 28px 28px 6px;padding:30px 32px;font-size:21px;font-weight:600;line-height:1.4}
.qs{display:grid;gap:18px;align-content:start}

/* ---- publikacje, faq ---- */
.two{display:grid;grid-template-columns:1fr 1fr;gap:var(--gap)}
.list{list-style:none}
.list li{padding:18px 0;border-top:1px solid var(--ice)}
.list li:first-child{border-top:0;padding-top:0}
.list time{font-size:13px;font-weight:700;letter-spacing:.14em;text-transform:uppercase;color:var(--blue)}
.list a{display:block;font-size:18px;font-weight:700;margin:6px 0 4px;line-height:1.3}
.list p{color:var(--muted);font-size:15px}
.faq details{border-top:1px solid var(--ice)}
.faq details:first-of-type{border-top:0}
.faq summary{list-style:none;cursor:pointer;padding:18px 40px 18px 0;position:relative;font-weight:700;font-size:17px}
.faq summary::-webkit-details-marker{display:none}
.faq summary::after{content:"+";position:absolute;right:0;top:12px;width:30px;height:30px;border-radius:50%;background:var(--paper);display:grid;place-items:center;color:var(--blue);font-size:20px;line-height:30px;text-align:center}
.faq details[open] summary::after{content:"−"}
.faq details p{color:var(--muted);padding:0 40px 18px 0;font-size:15.5px}

/* ---- ekosystem ---- */
.eco{display:grid;grid-template-columns:5fr 7fr;gap:var(--gap)}
.eco dl div{display:grid;grid-template-columns:150px 1fr;gap:12px;padding:12px 0;border-top:1px solid var(--ice);font-size:15.5px}
.eco dl div:first-child{border-top:0}
.eco dt{font-size:12px;font-weight:700;letter-spacing:.14em;text-transform:uppercase;color:var(--muted);padding-top:3px}
.eco ul{list-style:none;margin:16px 0 22px}
.eco-l li{display:flex;gap:10px;align-items:center;padding:7px 0;color:var(--ice);break-inside:avoid}
.eco-l li::before{content:"";flex:none;width:8px;height:8px;border-radius:2px;background:var(--kicker)}
.eco li{display:flex;gap:10px;align-items:center;padding:7px 0;color:var(--ice)}
.eco li::before{content:"";width:8px;height:8px;border-radius:2px;background:var(--kicker)}

/* ---- stopka CTA ---- */
.cta{display:grid;grid-template-columns:5fr 7fr;gap:var(--gap)}
.contact b.n{font-size:24px;display:block}
.contact .r{color:var(--muted);margin-bottom:18px}
.contact .row{display:flex;gap:12px;align-items:center;padding:10px 0;border-top:1px solid var(--ice);font-size:16px}
.contact .row img{width:28px;height:28px}
.contact a{text-decoration:none}
.ctacard{display:grid;grid-template-columns:1fr auto;gap:28px;align-items:center}
.ctacard h2{font-size:clamp(28px,2.8vw,38px);margin-top:10px}
.ctacard p{color:var(--ice);margin:12px 0 22px}
.ctacard .pills2{display:flex;gap:10px;flex-wrap:wrap}
.qr{background:#fff;border-radius:16px;padding:14px;width:168px;text-align:center;color:var(--muted);font-size:12px;line-height:1.3}
.qr img{width:140px;height:140px;margin-bottom:8px}
.form{margin-top:var(--gap)}
.form .grid{display:grid;grid-template-columns:repeat(4,1fr);gap:16px 18px}
.form .full{grid-column:1/-1}.form .half{grid-column:span 2}
.form label{display:block;font-size:12px;font-weight:700;letter-spacing:.14em;text-transform:uppercase;color:var(--muted);margin-bottom:8px}
.form input,.form select,.form textarea{width:100%;border:1px solid var(--ice);border-radius:14px;padding:13px 16px;font:500 16px var(--f);color:var(--ink);background:#fff}
.form textarea{min-height:110px;resize:vertical}
.form .foot{display:flex;gap:18px;align-items:center;flex-wrap:wrap;margin-top:18px}
.form .foot p{color:var(--muted);font-size:14px;flex:1;min-width:240px}
.form button{border:0;cursor:pointer}

/* ---- stopka ---- */
footer{margin-top:96px;background:linear-gradient(180deg,var(--ink),var(--ink-2));color:var(--ice);border-radius:var(--r-panel) var(--r-panel) 0 0;padding:56px 0 34px;font-size:15px}
footer .cols{display:grid;grid-template-columns:4fr 2fr 3fr 3fr;gap:40px}
footer img{height:42px;width:auto;margin-bottom:18px}
footer h4{color:var(--kicker);font-size:12px;letter-spacing:.14em;text-transform:uppercase;margin-bottom:12px}
footer ul{list-style:none}footer li{padding:3px 0}
footer a{color:#fff}
footer .reg{margin-top:40px;padding-top:20px;border-top:1px solid rgba(215,230,243,.2);font-size:13px;color:var(--ice);opacity:.85}

.nis>*,.atlas>*,.cta>*,.eco>*,.two>*,.quotes>*,.hero>*,.check>*{min-width:0}
input,select,textarea{min-width:0}
@media (max-width:1100px){
 .wrap{padding:0 40px}
 .topbar nav,.topbar .pill-blue{display:none}.menu-btn{display:block}
 header.open .topbar nav{display:flex;flex-direction:column;position:absolute;top:62px;left:0;right:0;gap:0;background:var(--ink);border-radius:20px;padding:8px 20px;z-index:5}
 header.open .topbar nav a{padding:12px 0;border-bottom:1px solid rgba(215,230,243,.2)}
 .hero,.sec-head,.nis,.atlas,.quotes,.two,.eco,.cta{grid-template-columns:1fr}
 .kpis{grid-template-columns:1fr 1fr}
 .areas,.sit,.pk-cards,.steps3,.nis-kpi{grid-template-columns:1fr}
 .logos{grid-template-columns:repeat(4,1fr)}
 footer .cols{grid-template-columns:1fr 1fr}
}
@media (max-width:640px){
 .wrap{padding:0 20px}
 .topbar .pill-tag{display:none}
 .sygnet{top:auto;bottom:-120px;right:-150px;width:360px;opacity:.5}
 .kpis{gap:14px}
 .kpis{grid-template-columns:1fr}
 .kpi b{font-size:34px}
 .pills{grid-template-columns:1fr 1fr}
 .check{grid-template-columns:1fr}
 .ent{grid-template-columns:1fr}
 .axis b{min-width:0}.axis .card{flex-direction:column;gap:6px}
 .ctacard{grid-template-columns:1fr}.qr{display:none}
 .form .grid{grid-template-columns:1fr}.form .half{grid-column:auto}
 .logos{grid-template-columns:repeat(2,1fr)}
 .card{padding:26px}
 .sel{flex-wrap:wrap}.sel ul{margin-left:0}
 .eco dl div{grid-template-columns:1fr;gap:2px}
 footer .cols{grid-template-columns:1fr}
}

/* ---- lista kontrolna EPR ---- */
.lk{display:grid;grid-template-columns:5fr 7fr;gap:var(--gap)}
.lk>*{min-width:0}
.chk{list-style:none;margin:8px 0 18px}
.chk li{border-top:1px solid var(--ice)}
.chk li:first-child{border-top:0}
.chk label{display:flex;gap:18px;align-items:center;padding:14px 0;cursor:pointer;font-size:17px;font-weight:600}
.chk input{position:absolute;opacity:0;width:1px;height:1px}
.chk .bx{flex:none;width:40px;height:40px;border-radius:10px;border:2px solid var(--ice);display:grid;place-items:center;transition:background-color .15s,border-color .15s}
.chk .bx::after{content:"";width:14px;height:8px;border-left:3px solid #fff;border-bottom:3px solid #fff;transform:rotate(-45deg) translate(1px,-2px);opacity:0}
.chk input:checked+.bx{background:var(--blue);border-color:var(--blue)}
.chk input:checked+.bx::after{opacity:1}
.chk input:focus-visible+.bx{outline:3px solid var(--blue);outline-offset:2px}
#epr-out{border:1px solid var(--ice);border-left:10px solid var(--ice);border-radius:20px;padding:18px 22px}
#epr-out small{display:block;font-size:12px;font-weight:700;letter-spacing:.14em;text-transform:uppercase;color:var(--muted);margin-bottom:4px}
#epr-out b{font-size:19px;display:block}
#epr-out p{color:var(--muted);font-size:15px;margin-top:4px}
#epr-out[data-k=tak]{border-left-color:var(--blue)}#epr-out[data-k=tak] small{color:var(--blue)}
#epr-out[data-k=moze]{border-left-color:var(--gold)}#epr-out[data-k=moze] small{color:var(--gold)}
.lk .nav-card .acts{display:flex;gap:10px;flex-wrap:wrap;margin-top:26px}
.sel .rg{display:block;font-size:14px;color:var(--muted);margin-top:4px}
.sel .rg b{display:inline;font-size:14px;color:var(--ink)}
/* ---- partnerzy z logo ---- */
.fin{display:grid;grid-template-columns:5fr 7fr;gap:40px;align-items:center}
.fin ul{columns:2}
.ptn{display:grid;grid-template-columns:repeat(5,1fr);gap:16px;margin-top:var(--gap)}
.pt{display:flex;flex-direction:column;background:#fff;border:1px solid var(--ice);border-radius:20px;overflow:hidden;text-decoration:none;transition:border-color .15s}
a.pt:hover{border-color:var(--blue)}
.pt .lg{height:92px;display:grid;place-items:center;padding:18px}
.pt .lg img{max-height:36px;max-width:100%;width:auto}
.pt .tx{padding:14px 16px 16px;border-top:1px solid var(--ice);flex:1}
.pt b{display:block;font-size:15px}
.pt em{display:block;font-style:normal;font-size:11px;font-weight:700;letter-spacing:.14em;text-transform:uppercase;color:var(--blue);margin:2px 0 6px}
.pt span{font-size:13px;color:var(--muted);line-height:1.4;display:block}
/* ---- rekomendacje PDF ---- */
.pdfs{display:flex;flex-wrap:wrap;gap:10px;margin-top:var(--gap)}
.pdfs a{display:inline-flex;align-items:center;gap:10px;background:#fff;border:1px solid var(--ice);border-radius:999px;padding:6px 16px 6px 6px;text-decoration:none;font-size:14px;font-weight:600}
.pdfs a:hover{border-color:var(--blue)}
.pdfs a img{width:30px;height:30px}
.pdfs a span{font-weight:400;color:var(--muted)}
.pdf{display:inline-block;margin-top:10px;font-weight:600;font-size:14px;color:var(--blue)}
.who .pdf{margin-top:2px}
/* ---- zespół ---- */
.person{display:flex;gap:16px;padding:16px 0;border-top:1px solid var(--ice)}
.person:first-of-type{border-top:0;padding-top:6px}
.person .av{flex:none;width:52px;height:52px;border-radius:50%;background:var(--ice);display:grid;place-items:center;font-weight:700}
.person b{display:block;font-size:19px}
.person .ro{color:var(--muted);font-size:14.5px}
.person .ct{font-size:15px;margin-top:6px}
.person .ct a{text-decoration:none;border-bottom:1px solid var(--ice)}
@media (max-width:1100px){.lk,.fin{grid-template-columns:1fr}.ptn{grid-template-columns:repeat(3,1fr)}}
@media (max-width:640px){.ptn{grid-template-columns:1fr 1fr}.fin ul{columns:1}}
@media (prefers-reduced-motion:reduce){html{scroll-behavior:auto}*{transition:none!important}}
'''

def build():
    i = lambda n,s=56,b=False: ikona(n,S,b,s)
    areas = ''.join(f'''
   <article class="card area">{i(a['ikona'])}<h3>{a['n']}</h3><p class="l">{a['lead']}</p>'''+''.join(
       f'<h4>{g}</h4><ul>'+''.join(f'<li><span class="mk"></span>{x}</li>' for x in it)+'</ul>' for g,it in a['grupy'])+
       f'<a class="more" {OFF}>Szczegóły obszaru</a></article>' for a in OBSZARY)
    sit = ''.join(f'<div class="card">{i(ic,48)}<h3>{t}</h3><p>{d}</p></div>' for ic,t,d in SYTUACJE)
    pk = ''.join(f'''<article class="card pk{' wyr' if p.get('wyr') else ''}" data-c="{n}">{'<span class="pill pill-ink tag">Najczęściej wybierany</span>' if p.get('wyr') else ''}
     <h3>{p['n']}</h3><p class="aud">{p['aud']}</p><p class="resp">Odpowiedź merytoryczna <b>{p['resp']}</b></p></article>''' for n,p in enumerate(PAKIETY))
    rows=''; g0=None
    for g,u,o,*v in TABELA:
        if g!=g0: rows+=f'<tr class="grp"><td>{g}</td>'+''.join(f'<td data-c="{k}"></td>' for k in range(3))+'</tr>'; g0=g
        rows+=f'<tr><td class="s"><b>{u}</b><span>{o}</span></td>'+''.join(
            f'<td data-c="{k}">'+(f'<span class="st"><i></i>{x}</span>' if x else '<span class="st no"><i></i>Brak</span>')+'</td>' for k,x in enumerate(v))+'</tr>'
    pills = ''.join(f'<button type="button" data-pick="{k}">{flaga(k,S,30)}{n}</button>' for k,n,_ in KRAJE)
    pills += ''.join(f'<button type="button" class="reg" data-pick="{k}">'+(flaga(k,S,30) or '<span class="noflag">UA</span>')+f'{n}</button>' for k,n,_ in KRAJE_REG)
    axis = ''.join(f'<div class="it"><div class="card"><b>{n+1}. {t}</b><p>{d}</p></div></div>' for n,(t,d) in enumerate(KROKI))
    logos = ''.join(f'<div><img src="assets/klienci/{f}.webp" alt="{a}" loading="lazy"></div>' for f,a in KLIENCI)
    c0 = CYTATY[0]
    ini = lambda s: ''.join(w[0] for w in s.split()[:2])
    qs = ''.join(f'''<div><div class="bubble">{c['t']}</div><div class="who" style="margin-top:12px"><span class="av">{ini(c['osoba'])}</span><div><b>{c['osoba']}</b><span>{c['rola']}, {c['firma']}</span></div></div></div>''' for c in CYTATY[1:3])
    pubs = ''.join(f'<li><time datetime="{iso}">{d} · {cat}</time><a {OFF}>{t}</a><p>{ex}</p></li>' for iso,d,cat,t,ex in PUBLIKACJE[:4])
    faq = ''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q,a in FAQ)
    partn = ''.join(f'<div><dt>{k}</dt><dd>{v}</dd></div>' for k,v in PARTNERZY)
    tiles = ''.join((f'<a class="pt" href="{h}" target="_blank" rel="noopener">' if h else '<div class="pt">')+
        f'<span class="lg" style="background:{c}"><img src="assets/partnerzy/{lg}" alt="{n}" loading="lazy"></span><span class="tx"><b>{n}</b><em>{k}</em><span>{d}</span></span>'+
        ('</a>' if h else '</div>') for n,k,lg,c,h,d in PARTNERZY_PEŁNI)
    pdfs = ''.join(f'<a href="assets/rekomendacje/{f}" target="_blank" rel="noopener">{i("podpis",30)}{fi}<span>· {d}</span></a>' for fi,d,_,f in REKOMENDACJE)
    chk = ''.join(f'<li><label><input type="checkbox" name="{k}"><span class="bx" aria-hidden="true"></span>{t}</label></li>' for k,t in EPR_CHECK)
    people = ''.join(f'''<div class="person"><span class="av">{z['ini']}</span><div><b>{z['n']}</b><span class="ro">{z['r']} · {z['o']}</span>
      <p class="ct"><a href="mailto:{z['email']}">{z['email']}</a>{''.join(f' · <a href="{tel_href(t)}">{t}</a>' for t in z['tel'])}</p></div></div>''' for z in ZESPOL)

    return f'''<!DOCTYPE html>
<html lang="pl">
<head>
{head('Rulity Consulting – kancelaria prawna dla e-commerce','d-struktura','#1a3c58',S)}
<style>
{font_css(S)}
{CSS}
</style>
</head>
<body>
{SKIP}
<header class="panel on-ink" data-header>
  <img class="sygnet" src="assets/sygnet-white.svg" alt="" aria-hidden="true">
  <div class="wrap">
    <div class="topbar">
      <a class="logo" {OFF}><img src="assets/logo-white.png" alt="Rulity Consulting" width="167" height="46"></a>
      <span class="pill pill-tag">Kancelaria prawna dla e-commerce</span>
      <button class="menu-btn" type="button" data-menu aria-expanded="false">Menu</button>
      <nav aria-label="Menu główne">
        <a {OFF}>Oferta</a><a {OFF}>Pakiety</a><a {OFF}>NIS2</a><a {OFF}>Rynki</a><a {OFF}>Klienci</a><a {OFF}>Kontakt</a>
      </nav>
      <a class="pill pill-blue" href="{CAL}" target="_blank" rel="noopener">Umów konsultację</a>
    </div>
    <div class="hero">
      <div>
        <p class="kick">Rulity Consulting · Poznań</p>
        <h1>Zgodna sprzedaż<br>w 27 krajach UE</h1>
        <p class="lead">Rejestrujemy EPR, przygotowujemy regulaminy sklepów na 30 rynków i chronimy marki na Amazonie, Allegro, Kauflandzie i eMAG. <b>Jeden zespół, jasno określony zakres obsługi.</b></p>
        <div class="acts">
          <a class="pill pill-blue" href="{CAL}" target="_blank" rel="noopener">Wybierz termin w kalendarzu</a>
          <a class="pill pill-line" href="#pakiety">Porównaj pakiety</a>
        </div>
      </div>
      <form class="picker" id="picker" onsubmit="return false" aria-labelledby="pk-h">
        <h2 id="pk-h">Który pakiet dla Państwa firmy?</h2>
        <p>Zaznaczymy go w tabeli zakresu poniżej.</p>
        <fieldset><legend>Roczne przychody</legend><div class="seg">
          <label><input type="radio" name="rev" value="0" checked><span>1–5 mln zł</span></label>
          <label><input type="radio" name="rev" value="1"><span>5–20 mln zł</span></label>
          <label><input type="radio" name="rev" value="2"><span>ponad 20 mln</span></label></div></fieldset>
        <fieldset><legend>Liczba rynków UE</legend><div class="seg">
          <label><input type="radio" name="mk" value="0" checked><span>do 5</span></label>
          <label><input type="radio" name="mk" value="1"><span>6–10</span></label>
          <label><input type="radio" name="mk" value="2"><span>ponad 10</span></label></div></fieldset>
        <div class="res" aria-live="polite">
          <div class="row"><span class="pkg" id="r-pkg">START</span><span class="resp" id="r-resp">odpowiedź do 72 h</span></div>
          <ul id="r-list"></ul>
          <a class="pill pill-blue" id="r-cta" href="mailto:{MAIL}?subject=Pakiet%20START">Zapytaj o pakiet START</a>
          <p class="why" id="r-why"></p>
        </div>
      </form>
    </div>
  </div>
</header>

<main id="tresc">
<div class="wrap">
  <div class="kpis">
    <div class="kpi first"><span>Rejestracje EPR:</span><b>27 krajów</b></div>
    <div class="kpi"><span>Regulaminy<br>sklepów</span><b>30</b></div>
    <div class="kpi"><span>Odpowiedź<br>w PRO</span><b>24 h</b></div>
    <div class="kpi"><span>Partnerzy<br>Rulity</span><b>16</b></div>
  </div>
</div>

<section class="sec" id="oferta"><div class="wrap">
  <div class="sec-head"><div><p class="kick">Zakres praktyki</p><h2>Trzy obszary, jeden partner prawny</h2></div>
  <p>Od regulaminu pierwszego sklepu po ekspansję na kilkanaście rynków. Nie trzeba szukać osobno prawnika, firmy od EPR i doradcy od ekspansji.</p></div>
  <div class="areas">{areas}
  </div>
</div></section>

<section class="sec"><div class="wrap">
  <div class="sec-head"><div><p class="kick">Sytuacje, w których pomagamy</p><h2>Sprzedaż zatrzymuje się na formalnościach, nie na produkcie</h2></div></div>
  <div class="sit">{sit}</div>
</div></section>

<section class="sec" id="epr"><div class="wrap lk">
  <div class="nav-card on-ink">
    <p class="kick">Lista kontrolna EPR</p>
    <h2>Czy Państwa firma potrzebuje rejestracji EPR?</h2>
    <p>Obowiązek zależy od kraju i kategorii produktów: opakowań, elektroniki, baterii czy tekstyliów. Platformy takie jak Amazon czy eBay coraz częściej same weryfikują numery rejestrowe i blokują oferty bez nich.</p>
    <div class="acts"><a class="pill pill-blue" href="{CAL}" target="_blank" rel="noopener">Wybierz termin w kalendarzu</a></div>
  </div>
  <form class="card" id="epr-check" onsubmit="return false" aria-labelledby="epr-h">
    <h3 id="epr-h" style="font-size:22px">Proszę zaznaczyć, co dotyczy Państwa firmy</h3>
    <ul class="chk">{chk}</ul>
    <div id="epr-out" aria-live="polite"><small>Wynik</small><b></b><p></p></div>
    <p class="legal" style="margin-top:14px;font-size:13px;color:var(--muted)">Materiał informacyjny, nie stanowi porady prawnej. Ocena orientacyjna.</p>
  </form>
</div></section>

<section class="sec" id="pakiety"><div class="wrap">
  <div class="sec-head"><div><p class="kick">Pakiety współpracy</p><h2>Zakres usług według pakietów</h2></div>
  <p>Zakres zależy od przychodów i liczby rynków. Cenę ustalamy po krótkiej rozmowie i pozostaje stała. Wybór z kalkulatora jest podświetlony.</p></div>
  <div class="pk-cards">{pk}</div>
  <div class="card tbl"><table>
    <colgroup><col><col class="c"><col class="c"><col class="c"></colgroup>
    <thead><tr><th scope="col">Usługa</th><th scope="col" data-c="0">START</th><th scope="col" data-c="1">CORE</th><th scope="col" data-c="2">PRO</th></tr></thead>
    <tbody>{rows}</tbody></table></div>
  <p class="note">Koszty upoważnionych przedstawicieli oraz opłaty zależne od ilości opakowań rozliczane są odrębnie.</p>
</div></section>

<section class="sec" id="nis2"><div class="wrap">
  <div class="nis">
    <div class="nav-card on-ink">
      <p class="kick">NIS2 · cyberbezpieczeństwo</p>
      <h2>Czy NIS2 dotyczy Państwa firmy?</h2>
      <p>Znowelizowana ustawa o krajowym systemie cyberbezpieczeństwa obejmuje podmioty kluczowe i ważne oraz firmy, które z nimi współpracują.</p>
      <div class="date"><b>3.04.2026</b><span>wejście w życie nowelizacji UKSC</span></div>
      <div class="ent"><div><b>Podmioty kluczowe</b><span>ponad 250 pracowników, przychody ponad 50 mln EUR</span></div>
      <div><b>Podmioty ważne</b><span>co najmniej 50 pracowników, przychody ponad 10 mln EUR</span></div></div>
    </div>
    <div class="nis-right">
      <form class="card check" id="nis-check" onsubmit="return false" aria-labelledby="nc-h">
        <h3 id="nc-h">Wstępna ocena progów</h3>
        <div class="f"><label for="emp">Liczba pracowników</label><input type="number" id="emp" name="emp" min="0" value="120" inputmode="numeric"></div>
        <div class="f"><label for="rev">Przychody (mln EUR)</label><input type="number" id="rev" name="rev" min="0" step="0.1" value="18" inputmode="decimal"></div>
        <fieldset><legend>Sektor objęty dyrektywą?</legend><div class="seg">
          <label><input type="radio" name="sec" value="1" checked><span>Tak</span></label><label><input type="radio" name="sec" value="0"><span>Nie</span></label><label><input type="radio" name="sec" value="2"><span>Nie wiem</span></label></div></fieldset>
        <div class="verdict" id="verdict" aria-live="polite"><small>Wynik</small><b></b><p></p></div>
        <p class="legal">Materiał informacyjny, nie stanowi porady prawnej. Ocena orientacyjna – kwalifikację potwierdzimy podczas konsultacji.</p>
      </form>
      <div class="nis-kpi">
        <div class="card">{i('deadline',40)}<b>24 / 72 h</b><p>wczesne ostrzeżenie i pełne zgłoszenie incydentu</p></div>
        <div class="card">{i('kara',40)}<b class="red">10 mln €</b><p>lub 2% przychodów – kara dla podmiotu kluczowego</p></div>
        <div class="card">{i('przedstawiciel',40)}<b class="red">300%</b><p>wynagrodzenia – odpowiedzialność kierownictwa</p></div>
      </div>
    </div>
  </div>
  <div class="steps3">
    <div class="card"><span class="n">1</span><div><h3>Analiza luk i audyt</h3><p>Oceniamy zabezpieczenia i wskazujemy obszary do poprawy.</p></div></div>
    <div class="card"><span class="n">2</span><div><h3>Wdrożenia</h3><p>Rozwiązania techniczne dopasowane do skali organizacji.</p></div></div>
    <div class="card"><span class="n">3</span><div><h3>Ciągły nadzór (SOC)</h3><p>Całodobowe wykrywanie zagrożeń, zanim staną się incydentem.</p></div></div>
  </div>
</div></section>

<section class="sec" id="rynki"><div class="wrap">
  <div class="sec-head"><div><p class="kick">Rynki</p><h2>30 rynków: EPR i regulaminy sklepów</h2></div>
  <p>Proszę wskazać kraj na mapie albo na liście. 27 państw UE obejmuje rejestracje EPR i regulamin, Norwegia, Ukraina i Wielka Brytania – regulamin sklepu.</p></div>
  <div class="atlas" data-map="niemcy">
    <div class="card map-card">
      {mapa()}
      <div class="legend"><span><i style="background:#2563eb"></i>Wybrany kraj</span><span><i style="background:#c9dcee"></i>Kraje UE – EPR i regulamin</span><span><i style="background:rgba(37,99,235,.28)"></i>Regulamin sklepu (NO, UA, GB – pigułki z przerywaną ramką)</span></div>
      <div class="sel" aria-live="polite"><img data-map-flag data-base="assets/ds/modern/flagi/rulity-modern-flaga-{{id}}.svg" src="assets/ds/modern/flagi/rulity-modern-flaga-niemcy.svg" alt="" width="44" height="44"><div><b data-map-name>Niemcy</b><span data-map-iso>DE</span><span class="rg" data-reg-row>Rejestr / instytucja: <b data-map-reg>LUCID (ZSVR)</b></span></div><ul data-map-status></ul></div>
    </div>
    <div class="pills">{pills}</div>
  </div>
</div></section>

<section class="sec"><div class="wrap">
  <div class="sec-head"><div><p class="kick">Przebieg współpracy</p><h2>Od pierwszej rozmowy do stałej opieki</h2></div></div>
  <div class="axis">{axis}</div>
</div></section>

<section class="sec" id="klienci"><div class="wrap">
  <div class="sec-head"><div><p class="kick">Klienci</p><h2>Zaufały nam marki z handlu, sportu i produkcji</h2></div><p>Rekomendacje otrzymaliśmy w formie pisemnej.</p></div>
  <div class="logos">{logos}</div>
  <div class="quotes">
    <figure class="card q"><div class="mark" aria-hidden="true">“</div><blockquote>{c0['t']}</blockquote>
      <figcaption class="who"><span class="av">{ini(c0['osoba'])}</span><div><b>{c0['osoba']}</b><span>{c0['rola']}, {c0['firma']}</span><br>{pdf_link(c0['firma'])}</div></figcaption></figure>
    <div class="qs">{qs}</div>
  </div>
  <div class="pdfs" aria-label="Rekomendacje w PDF">{pdfs}</div>
</div></section>

<section class="sec"><div class="wrap two">
  <div class="card"><p class="kick">Publikacje</p><h2 style="font-size:30px;margin-bottom:22px">Z ostatnich publikacji</h2><ul class="list">{pubs}</ul></div>
  <div class="card faq"><p class="kick">Pytania</p><h2 style="font-size:30px;margin-bottom:10px">Najczęstsze pytania</h2>{faq}</div>
</div></section>

<section class="sec" id="ekosystem"><div class="wrap">
  <div class="nav-card on-ink fin">
    <div><p class="kick">Księgowość dla e-commerce</p><h2>Rulity Finance</h2><p>Biuro księgowe w tym samym standardzie obsługi co kancelaria.</p></div>
    <div><ul class="eco-l" style="list-style:none"><li>Pełna księgowość i KPiR</li><li>VAT w 27 krajach UE, OSS i IOSS</li><li>CIT estoński</li><li>Integracje z marketplace, rozliczenia FBA</li></ul>
    <a class="pill pill-line" style="margin-top:18px" {OFF}>Więcej o Rulity Finance</a></div>
  </div>
  <div class="sec-head" style="margin:56px 0 0"><div><p class="kick">Ekosystem Rulity</p><h2>Partnerzy kancelarii</h2></div><p>Klienci kancelarii korzystają z preferencyjnych warunków u partnerów – od fulfillmentu po organizacje odzysku.</p></div>
  <div class="ptn">{tiles}</div>
</div></section>

<section class="sec" id="kontakt"><div class="wrap">
  <div class="cta">
    <div class="card contact"><p class="kick">Zespół</p>
      {people}
      <div class="row">{i('telefon',28)}<a href="tel:+48573569071">+48 573 569 071</a> · <a href="tel:+48573568221">+48 573 568 221</a></div>
      <div class="row">{i('firma',28)}ul. Chełmońskiego 22/1, 60-756 Poznań</div></div>
    <div class="nav-card on-ink ctacard"><div><p class="kick">Następny krok</p><h2>Bezpłatna konsultacja</h2><p>W 30 minut wskażemy, które obowiązki dotyczą Państwa firmy i od czego zacząć.</p>
      <div class="pills2"><a class="pill pill-blue" href="{CAL}" target="_blank" rel="noopener">Wybierz termin w kalendarzu</a><a class="pill pill-blue" href="#formularz">zostaw kontakt</a></div></div>
      <div class="qr"><img src="assets/ds/qr-kalendarz-modern.svg" alt="Kod QR do kalendarza konsultacji">Zeskanuj, aby umówić spotkanie</div></div>
  </div>
  <form class="card form" id="formularz" data-mailto novalidate aria-label="Zapytanie do kancelarii">
    <div class="grid">
      <div class="half"><label for="f-osoba">Imię i nazwisko</label><input id="f-osoba" name="osoba" autocomplete="name" required></div>
      <div class="half"><label for="f-firma">Firma</label><input id="f-firma" name="firma" autocomplete="organization"></div>
      <div class="half"><label for="f-email">E-mail</label><input id="f-email" name="email" type="email" autocomplete="email" required></div>
      <div class="half"><label for="f-tel">Telefon</label><input id="f-tel" name="telefon" type="tel" autocomplete="tel"></div>
      <div class="full"><label for="f-temat">Dotyczy</label><select id="f-temat" name="temat">{opcje()}</select></div>
      <div class="full"><label for="f-tresc">Wiadomość</label><textarea id="f-tresc" name="tresc"></textarea></div>
    </div>
    <div class="foot"><button class="pill pill-blue" type="submit">Przygotuj wiadomość</button><p data-form-note>Otworzy się Państwa program pocztowy z gotową wiadomością do {MAIL}.</p></div>
  </form>
</div></section>
</main>

<footer><div class="wrap">
  <div class="cols">
    <div><img src="assets/logo-white.png" alt="Rulity Consulting" width="153" height="42"><p>Kancelaria prawna dla e-commerce z Poznania.</p></div>
    <div><h4>Strona</h4><ul><li><a {OFF}>Oferta</a></li><li><a {OFF}>Pakiety</a></li><li><a {OFF}>NIS2</a></li><li><a {OFF}>Polityka prywatności</a></li></ul></div>
    <div><h4>Kontakt</h4><ul><li><a href="mailto:{MAIL}">{MAIL}</a></li><li><a href="tel:+48573569071">+48 573 569 071</a></li><li>ul. Chełmońskiego 22/1, 60-756 Poznań</li></ul></div>
    <div><h4>Spółka</h4><ul><li>KRS 0000893846</li><li>NIP 7812019625</li><li>REGON 388644521</li><li>Kapitał zakładowy 5 000 zł</li></ul></div>
  </div>
  <p class="reg">{REJESTR}</p>
</div></footer>
<script>
{JS_MENU}
{JS_PICKER}
{JS_NIS2}
{JS_MAP}
{JS_FORM}
{JS_EPR}
</script>
</body>
</html>'''
