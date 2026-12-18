"""Wariant C – Rulity MODERN na granacie: master „ze zdjęciem” + styl „Pełny granat”."""
from wspolne import *

S = 'modern'

CSS = r'''
:root{--ink:#1a3c58;--ink-2:#214c70;--navy-accent:#1e3a8a;--blue:#2563eb;--muted:#4a6278;--paper:#f3f8fc;--ice:#d7e6f3;--kicker:#93b9f5;
--red:#B3261E;--grey:#62778b;--grey-ring:#9fb3c6;--line:rgba(215,230,243,.22);--line2:rgba(255,255,255,.35);--r-panel:40px;--r-card:24px;--gap:28px;--f:"Archivo",system-ui,sans-serif}
*{box-sizing:border-box;margin:0;padding:0}
html{scroll-behavior:smooth;background:var(--ink)}
body{font:400 17px/1.5 var(--f);color:#fff;background:linear-gradient(180deg,var(--ink),var(--ink-2));-webkit-font-smoothing:antialiased}
img{display:block;max-width:100%;height:auto}
a{color:inherit}
a[aria-disabled]{text-decoration:none;cursor:default}
b,strong{font-weight:700}
:focus-visible{outline:3px solid var(--kicker);outline-offset:3px}
.skip{position:absolute;left:-9999px;top:0}.skip:focus{left:16px;top:16px;z-index:99;background:#fff;color:var(--ink);padding:10px 16px;border-radius:999px}
.wrap{max-width:1216px;margin:0 auto;padding:0 64px}
.kick{font:700 13px/1.2 var(--f);letter-spacing:.14em;text-transform:uppercase;color:var(--kicker)}
.light .kick{color:var(--blue)}
h1,h2,h3{font-weight:700;letter-spacing:-.02em;line-height:1.08}
h2{font-size:clamp(32px,3.6vw,48px);margin-top:12px}
.lead{color:var(--ice);font-size:19px;max-width:36em}
.lead b{color:#fff}
.sec{padding:110px 0 0}
.sec-head{display:grid;grid-template-columns:1fr 1fr;gap:48px;align-items:end;margin-bottom:44px}
.sec-head>*{min-width:0}
.pill{display:inline-flex;align-items:center;gap:8px;border-radius:999px;padding:13px 22px;font:600 15px/1 var(--f);text-decoration:none;white-space:nowrap}
.pill-blue{background:var(--blue);color:#fff}.pill-blue:hover{background:var(--navy-accent)}
.pill-line{border:1px solid var(--line2);color:#fff}.pill-line:hover{border-color:#fff}
.pill-tag{border:1px solid var(--line2);color:#fff;padding:7px 14px;font-weight:500;font-size:13px}
.pill-cat{background:var(--ink);color:#fff;padding:8px 14px;font-size:13px}
.wcard{background:#fff;color:var(--ink);border-radius:var(--r-card);padding:36px}
.wcard p,.wcard li{color:var(--muted)}
.ocard{border:1px solid var(--line2);border-radius:var(--r-card);padding:32px}

/* ---- nagłówek ---- */
header.top{position:sticky;top:0;z-index:30;background:linear-gradient(180deg,var(--ink),var(--ink-2));border-bottom:1px solid var(--line)}
header.top .wrap{display:flex;align-items:center;gap:28px;height:84px}
header.top .logo{flex:none}
header.top .logo img{height:44px;width:auto;max-width:none}
header.top nav{display:flex;gap:26px;margin-left:auto;font-size:15px;font-weight:500}
.menu-btn{display:none;margin-left:auto;background:none;border:1px solid var(--line2);color:#fff;border-radius:999px;padding:9px 16px;font:600 14px/1 var(--f);cursor:pointer}

/* ---- hero: master ze zdjęciem ---- */
.photo{position:relative;max-width:1340px;margin:0 auto}
.photo img{width:100%;aspect-ratio:21/8;object-fit:cover;object-position:50% 55%}
.photo .pill-cat{position:absolute;left:24px;top:24px}
.hpanel{position:relative;overflow:hidden;max-width:1340px;margin:-60px auto 0;background:linear-gradient(180deg,var(--ink),var(--ink-2));border-radius:var(--r-panel) var(--r-panel) 0 0;padding:64px 0 0}
.hpanel .sygnet{position:absolute;right:-150px;top:40px;width:520px;opacity:.75;transform:rotate(14.88deg);filter:blur(2.5px);pointer-events:none}
.hgrid{position:relative;display:grid;grid-template-columns:8fr 4fr;gap:56px;align-items:end}
.hgrid>*{min-width:0}
.hero h1{font-size:clamp(44px,5.6vw,76px);line-height:1.03;margin:16px 0 22px}
.hero .acts{display:flex;gap:12px;flex-wrap:wrap;margin-top:32px}
.nums{display:grid;grid-template-columns:repeat(4,1fr);margin-top:64px;border-top:1px solid var(--line)}
.nums div{padding:26px 24px 0 0}
.nums div+div{padding-left:24px;border-left:1px solid var(--line)}
.nums b{font-size:56px;letter-spacing:-.02em;line-height:1;display:block}
.nums span{display:block;color:var(--ice);font-size:15px;margin-top:8px}
.quote-mini{border-left:3px solid var(--kicker);padding-left:20px;color:var(--ice);font-size:16px}
.quote-mini b{color:#fff;display:block;font-size:19px;line-height:1.35;margin-bottom:8px}

/* ---- usługi: rozwijane ---- */
.acc{border-top:1px solid var(--line)}
.acc-it{border-bottom:1px solid var(--line)}
.acc-it>button{all:unset;box-sizing:border-box;cursor:pointer;width:100%;display:grid;grid-template-columns:72px 1fr auto;gap:22px;align-items:center;padding:30px 0}
.acc-it>button:focus-visible{outline:3px solid var(--kicker);outline-offset:4px}
.acc-it .t{font-size:clamp(26px,3vw,38px);font-weight:700;letter-spacing:-.02em}
.acc-it .pm{width:46px;height:46px;border-radius:50%;border:1px solid var(--line2);position:relative;transition:transform .3s,background-color .2s}
.acc-it .pm::before,.acc-it .pm::after{content:"";position:absolute;left:50%;top:50%;width:14px;height:2px;background:#fff;transform:translate(-50%,-50%)}
.acc-it .pm::after{transform:translate(-50%,-50%) rotate(90deg);transition:transform .3s}
.acc-it.open .pm{background:var(--blue);border-color:var(--blue)}
.acc-it.open .pm::after{transform:translate(-50%,-50%)}
.acc-b{display:grid;grid-template-rows:0fr;transition:grid-template-rows .4s ease}
.acc-it.open .acc-b{grid-template-rows:1fr}
.acc-b>div{overflow:hidden}
.acc-in{display:grid;grid-template-columns:72px 4fr 7fr;gap:22px;padding-bottom:36px}
.acc-in>p{grid-column:2;color:var(--ice);font-size:17px}
.acc-in .cols{grid-column:3;display:grid;grid-template-columns:1fr 1fr;gap:var(--gap)}
.acc-in h4{font-size:12px;letter-spacing:.14em;text-transform:uppercase;color:var(--kicker);margin-bottom:10px}
.acc-in ul{list-style:none}
.acc-in li{display:flex;gap:10px;padding:8px 0;border-top:1px solid var(--line);font-size:15.5px;color:#fff}
.acc-in li::before{content:"";flex:none;width:8px;height:8px;border-radius:2px;background:var(--kicker);margin-top:7px}

/* ---- sytuacje: lista z ikoną ---- */
.sit{display:grid;grid-template-columns:repeat(3,1fr);gap:var(--gap)}
.sit .ocard{display:flex;flex-direction:column;gap:14px}
.sit h3{font-size:21px}
.sit p{color:var(--ice);font-size:15.5px}

/* ---- DACH: karta ze zdjęciem ---- */
.dach{display:grid;grid-template-columns:7fr 5fr;gap:var(--gap);align-items:stretch}
.dach>*{min-width:0}
.ph-card{border-radius:var(--r-card);overflow:hidden;background:var(--ink-2)}
.ph-card img{width:100%;aspect-ratio:16/10;object-fit:cover}
.ph-card .pnl{position:relative;margin-top:-40px;background:linear-gradient(180deg,var(--ink),var(--ink-2));border-radius:var(--r-panel) var(--r-panel) 0 0;padding:36px 36px 34px}
.ph-card .pnl h3{font-size:30px;margin-top:10px}
.ph-card .pnl p{color:var(--ice);margin-top:10px}
.steps{display:grid;gap:14px;align-content:start}
.steps .wcard{padding:22px 26px;display:flex;gap:18px;align-items:center}
.steps .n{flex:none;width:40px;height:40px;border-radius:50%;background:var(--blue);color:#fff;display:grid;place-items:center;font-weight:700}
.steps b{display:block;font-size:17px}
.steps span{color:var(--muted);font-size:14.5px}

/* ---- rynki: mapa na granacie ---- */
.atlas{display:grid;grid-template-columns:4fr 8fr;gap:56px;align-items:center}
.atlas>*{min-width:0}
.eumap{display:block;width:100%;height:auto}
.eumap path{stroke:var(--ink);stroke-width:1.4;transition:fill .15s}
.eumap .m-x{fill:#24496a}.eumap .m-eu{fill:#3a6386;cursor:pointer}.eumap .m-reg{fill:rgba(147,185,245,.5);cursor:pointer}
.eumap .m-dot{fill:#3a6386;stroke:var(--ink);stroke-width:2;cursor:pointer}
.eumap .m-eu:hover{fill:#4a76a0}
.eumap .on{fill:var(--kicker)!important}
.eumap path:focus{outline:none;fill:var(--kicker);stroke:#fff;stroke-width:2}
.km2{border:1px solid var(--line2);border-radius:var(--r-card);padding:28px;margin-top:28px}
.km2 .h{display:flex;gap:16px;align-items:center}
.km2 img{width:56px;height:56px}
.km2 b{font-size:28px;display:block;line-height:1.1}
.km2 .s{display:inline-flex;align-items:center;gap:8px;border:1px solid var(--line2);border-radius:999px;padding:5px 12px;font-size:13px;margin-top:6px}
.km2 .s i{width:8px;height:8px;border-radius:50%;background:var(--kicker)}
.km2 ul{list-style:none;margin-top:18px;border-top:1px solid var(--line);padding-top:12px}
.km2 li{color:var(--ice);font-size:15px;padding:5px 0 5px 18px;position:relative}
.km2 li::before{content:"";position:absolute;left:0;top:13px;width:8px;height:8px;border-radius:2px;background:var(--kicker)}
.legend{display:flex;gap:20px;flex-wrap:wrap;font-size:14px;color:var(--ice);margin-top:18px}
.legend span{display:flex;gap:8px;align-items:center}.legend i{width:16px;height:16px;border-radius:3px}

/* ---- pakiety ---- */
.pk{display:grid;grid-template-columns:repeat(3,1fr);gap:var(--gap);align-items:stretch}
.pk article{display:flex;flex-direction:column}
.pk h3{font-size:44px;letter-spacing:.02em}
.pk .aud{margin-top:6px}
.pk .resp{display:flex;justify-content:space-between;align-items:baseline;margin:22px 0 16px;padding:14px 0;border-top:1px solid var(--line);border-bottom:1px solid var(--line)}
.pk .resp b{font-size:22px}
.pk ul{list-style:none;flex:1}
.pk li{display:flex;gap:10px;padding:7px 0;font-size:15.5px}
.pk li::before{content:"";flex:none;width:8px;height:8px;border-radius:2px;margin-top:7px;background:var(--kicker)}
.pk .pill{margin-top:26px;justify-content:center}
.pk .ocard .aud,.pk .ocard .resp span{color:var(--ice)}
.pk .wcard{position:relative}
.pk .wcard .resp{border-color:var(--ice)}
.pk .wcard li{color:var(--ink)}
.pk .wcard li::before{background:var(--blue)}
.pk .wcard .tag{position:absolute;top:-15px;left:36px;background:var(--blue);color:#fff;border-radius:999px;padding:7px 14px;font-size:13px;font-weight:600}
.note{color:var(--ice);font-size:14px;margin-top:18px;opacity:.9}

/* ---- NIS2 ---- */
.nis{display:grid;grid-template-columns:5fr 7fr;gap:var(--gap)}
.nis>*{min-width:0}
.date{display:flex;align-items:baseline;gap:16px;margin-top:26px;padding-top:22px;border-top:1px solid var(--line);flex-wrap:wrap}
.date b{font-size:56px;letter-spacing:-.02em;line-height:1}
.date span{color:var(--ice)}
.big{display:grid;grid-template-columns:1fr 1fr;gap:var(--gap)}
.big .wcard{padding:30px}
.big b{display:block;font-size:52px;letter-spacing:-.02em;line-height:1;color:var(--red);margin:14px 0 8px;white-space:nowrap}
.big b.ink{color:var(--ink)}
.big p{font-size:15px}
.disc{font-size:13px;color:var(--ice);margin-top:16px;opacity:.85}

/* ---- rekomendacje ---- */
.logos{display:grid;grid-template-columns:repeat(8,1fr);gap:12px;margin-bottom:64px}
.logos div{background:#fff;border-radius:18px;height:84px;display:grid;place-items:center;padding:14px}
.logos img{max-height:30px;width:auto;filter:grayscale(1);opacity:.75;mix-blend-mode:multiply}
.refs{display:grid;grid-template-columns:4fr 8fr;gap:56px;align-items:start}
.refs>*{min-width:0}
.tabs{display:flex;flex-direction:column;gap:10px}
.tabs button{all:unset;box-sizing:border-box;cursor:pointer;display:flex;align-items:center;gap:12px;border:1px solid var(--line2);border-radius:999px;padding:12px 18px;font-weight:600;font-size:15px;color:var(--ice)}
.tabs button[aria-selected=true]{background:#fff;color:var(--ink);border-color:#fff}
.tabs button:focus-visible{outline:3px solid var(--kicker);outline-offset:2px}
.bubble{background:#fff;color:var(--ink);border-radius:28px 28px 28px 6px;padding:40px 44px;font-size:clamp(22px,2.4vw,30px);font-weight:600;line-height:1.38}
.by{display:flex;gap:16px;align-items:center;margin-top:18px}
.by .av{width:56px;height:56px;border-radius:50%;background:var(--ice);color:var(--ink);display:grid;place-items:center;font-weight:700}
.by b{display:block}.by span{color:var(--ice);font-size:15px}
[role=tabpanel][hidden]{display:none}

/* ---- publikacje, faq ---- */
.pubs{display:grid;grid-template-columns:repeat(3,1fr);gap:var(--gap)}
.pubs .ocard{display:flex;flex-direction:column;gap:10px}
.pubs time{font-size:12px;font-weight:700;letter-spacing:.14em;text-transform:uppercase;color:var(--kicker)}
.pubs a{font-size:21px;font-weight:700;line-height:1.25;text-decoration:none}
.pubs p{color:var(--ice);font-size:15px}
.faq{display:grid;grid-template-columns:4fr 8fr;gap:56px}
.faq>*{min-width:0}
.faq details{border-top:1px solid var(--line)}
.faq details:last-child{border-bottom:1px solid var(--line)}
.faq summary{list-style:none;cursor:pointer;padding:22px 52px 22px 0;position:relative;font-size:19px;font-weight:700}
.faq summary::-webkit-details-marker{display:none}
.faq summary::after{content:"+";position:absolute;right:0;top:16px;width:36px;height:36px;border-radius:50%;border:1px solid var(--line2);text-align:center;line-height:34px;font-size:20px}
.faq details[open] summary::after{content:"−";background:var(--blue);border-color:var(--blue)}
.faq details p{color:var(--ice);padding:0 52px 22px 0}

/* ---- ekosystem ---- */
.eco{display:grid;grid-template-columns:5fr 7fr;gap:var(--gap)}
.eco>*{min-width:0}
.eco dl div{display:grid;grid-template-columns:150px 1fr;gap:12px;padding:12px 0;border-top:1px solid var(--ice);font-size:15.5px;color:var(--ink)}
.eco dl div:first-child{border-top:0}
.eco dt{font-size:12px;font-weight:700;letter-spacing:.14em;text-transform:uppercase;color:var(--muted);padding-top:3px}
.eco ul{list-style:none;margin:16px 0 22px}
.eco .ocard li{display:flex;gap:10px;padding:7px 0;color:var(--ice)}
.eco .ocard li::before{content:"";flex:none;width:8px;height:8px;border-radius:2px;margin-top:8px;background:var(--kicker)}

/* ---- CTA: pełny granat + biała karta kroków ---- */
.cta{position:relative;overflow:hidden;border-top:1px solid var(--line);margin-top:110px;padding:110px 0}
.cta .sygnet{position:absolute;right:-140px;top:60px;width:460px;opacity:.75;transform:rotate(14.88deg);filter:blur(2.5px);pointer-events:none}
.cta .g{position:relative;display:grid;grid-template-columns:6fr 6fr;gap:56px;align-items:start}
.cta .g>*{min-width:0}
.cta h2{font-size:clamp(38px,4.4vw,60px)}
.cta .acts{display:flex;gap:12px;flex-wrap:wrap;margin-top:30px}
.cta .person{display:flex;gap:16px;align-items:center;margin-top:40px;padding-top:24px;border-top:1px solid var(--line)}
.cta .person .av{width:56px;height:56px;border-radius:50%;background:var(--ice);color:var(--ink);display:grid;place-items:center;font-weight:700;flex:none}
.cta .person a{color:var(--kicker);text-decoration:none}
.cta .wcard h3{font-size:24px}
.cta .wcard ol{list-style:none;counter-reset:k;margin:14px 0 22px}
.cta .wcard li{counter-increment:k;display:flex;gap:14px;align-items:center;padding:12px 0;border-top:1px solid var(--ice);color:var(--ink);font-weight:600}
.cta .wcard li::before{content:counter(k);flex:none;width:34px;height:34px;border-radius:50%;background:var(--blue);color:#fff;display:grid;place-items:center;font-size:15px}
.cta .qrrow{display:flex;gap:18px;align-items:center;border-top:1px solid var(--ice);padding-top:18px}
.cta .qrrow img{width:112px;height:112px}
.cta .qrrow p{font-size:14px}

footer{border-top:1px solid var(--line);padding:56px 0 34px;color:var(--ice);font-size:15px}
footer .cols{display:grid;grid-template-columns:4fr 2fr 3fr 3fr;gap:40px}
footer img{height:42px;width:auto;margin-bottom:18px}
footer h4{color:var(--kicker);font-size:12px;letter-spacing:.14em;text-transform:uppercase;margin-bottom:12px}
footer ul{list-style:none}footer li{padding:3px 0}
footer a{color:#fff}
footer .reg{margin-top:40px;padding-top:20px;border-top:1px solid var(--line);font-size:13px;opacity:.85}

@media (max-width:1100px){
 .wrap{padding:0 40px}
 header.top nav,header.top .pill-blue{display:none}.menu-btn{display:block}
 header.top.open nav{display:flex;flex-direction:column;position:absolute;top:84px;left:0;right:0;gap:0;background:var(--ink);padding:8px 40px 20px;border-bottom:1px solid var(--line)}
 header.top.open nav a{padding:13px 0;border-bottom:1px solid var(--line)}
 .hgrid,.sec-head,.dach,.atlas,.refs,.faq,.eco,.cta .g,.nis{grid-template-columns:1fr;gap:36px}
 .nums{grid-template-columns:1fr 1fr;row-gap:24px}.nums div:nth-child(3){border-left:0;padding-left:0}
 .sit,.pk,.pubs{grid-template-columns:1fr}
 .acc-in{grid-template-columns:1fr}.acc-in>p,.acc-in .cols{grid-column:1}
 .logos{grid-template-columns:repeat(4,1fr)}
 .photo img{aspect-ratio:16/9}
 footer .cols{grid-template-columns:1fr 1fr}
}
@media (max-width:640px){
 .wrap{padding:0 20px}
 header.top.open nav{padding:8px 20px 20px}
 .hpanel{padding-top:44px}
 .hpanel .sygnet,.cta .sygnet{display:none}
 .nums b{font-size:42px}
 .hero h1{font-size:38px}
 .acc-it>button{grid-template-columns:48px 1fr auto;gap:14px}
 .acc-in .cols,.big{grid-template-columns:1fr}
 .logos{grid-template-columns:repeat(2,1fr)}
 .wcard,.ocard{padding:26px}
 .eco dl div{grid-template-columns:1fr;gap:2px}
 .cta .qrrow img{width:88px;height:88px}
 footer .cols{grid-template-columns:1fr}
}

.km2 .rg{margin-top:14px;font-size:14.5px;color:var(--ice)}
.km2 .rg b{display:inline;font-size:16px;color:#fff}
.by .pdf{display:inline-block;margin-top:4px;color:var(--kicker);font-weight:600;font-size:14px}
.pdfs{display:flex;flex-wrap:wrap;gap:10px;margin-top:40px}
.pdfs a{display:inline-flex;align-items:center;gap:10px;border:1px solid var(--line2);border-radius:999px;padding:6px 16px 6px 6px;text-decoration:none;font-size:14px;font-weight:600}
.pdfs a:hover{border-color:#fff}
.pdfs a img{width:30px;height:30px}
.pdfs a span{font-weight:400;color:var(--ice)}
.fin{display:grid;grid-template-columns:5fr 7fr;gap:40px;align-items:center}
.fin>*{min-width:0}
.fin ul{list-style:none;columns:2}
.fin li{display:flex;gap:10px;padding:7px 0;color:var(--ice);break-inside:avoid}
.fin li::before{content:"";flex:none;width:8px;height:8px;border-radius:2px;margin-top:8px;background:var(--kicker)}
.ptn{display:grid;grid-template-columns:repeat(5,1fr);gap:14px;margin-top:36px}
.pt{display:flex;flex-direction:column;border:1px solid var(--line2);border-radius:20px;overflow:hidden;text-decoration:none;transition:border-color .15s}
a.pt:hover{border-color:#fff}
.pt .lg{height:88px;display:grid;place-items:center;padding:18px}
.pt .lg img{max-height:34px;max-width:100%;width:auto}
.pt .tx{padding:14px 16px 16px;flex:1}
.pt b{display:block;font-size:15px}
.pt em{display:block;font-style:normal;font-size:11px;font-weight:700;letter-spacing:.14em;text-transform:uppercase;color:var(--kicker);margin:2px 0 6px}
.pt span{font-size:13px;color:var(--ice);line-height:1.4;display:block}
.team{display:grid;gap:18px;margin-top:40px;padding-top:24px;border-top:1px solid var(--line)}
.team .person{margin-top:0;padding-top:0;border-top:0}
.team .person .ro{display:block;color:var(--ice);font-size:14.5px}
.team .person a{color:var(--kicker);text-decoration:none}
@media (max-width:1100px){.fin{grid-template-columns:1fr}.ptn{grid-template-columns:repeat(3,1fr)}}
@media (max-width:640px){.ptn{grid-template-columns:1fr 1fr}.fin ul{columns:1}}
@media (prefers-reduced-motion:reduce){html{scroll-behavior:auto}*{transition:none!important}}
'''

def build():
    w = lambda n,s=52: ikona(n,S,True,s)      # białe ikony na granacie
    k = lambda n,s=44: ikona(n,S,False,s)     # kolorowe na białych kartach
    acc = ''.join(f'''
  <div class="acc-it{' open' if j==0 else ''}" data-acc>
    <button type="button" aria-expanded="{'true' if j==0 else 'false'}" aria-controls="a{j}">{w(o['ikona'],56)}<span class="t">{o['n']}</span><span class="pm" aria-hidden="true"></span></button>
    <div class="acc-b" id="a{j}"><div><div class="acc-in"><p>{o['lead']}</p><div class="cols">'''+''.join(
      f'<div><h4>{g}</h4><ul>'+''.join(f'<li>{x}</li>' for x in it)+'</ul></div>' for g,it in o['grupy'])+'''</div></div></div></div>
  </div>''' for j,o in enumerate(OBSZARY))
    sit = ''.join(f'<div class="ocard">{w(ic,48)}<h3>{t}</h3><p>{d}</p></div>' for ic,t,d in SYTUACJE)
    pk=''
    for p in PAKIETY:
        lis=''.join(f'<li>{c}</li>' for c in p['cechy'])
        if p.get('wyr'):
            pk+=f'''<article class="wcard"><span class="tag">Najczęściej wybierany</span><h3>{p['n']}</h3><p class="aud">{p['aud']}</p>
      <p class="resp"><span>Odpowiedź merytoryczna</span><b>{p['resp']}</b></p><ul>{lis}</ul><a class="pill pill-blue" href="mailto:{MAIL}?subject=Pakiet%20{p['n']}">Zapytaj o pakiet {p['n']}</a></article>'''
        else:
            pk+=f'''<article class="ocard"><h3>{p['n']}</h3><p class="aud">{p['aud']}</p>
      <p class="resp"><span>Odpowiedź merytoryczna</span><b>{p['resp']}</b></p><ul>{lis}</ul><a class="pill pill-line" href="mailto:{MAIL}?subject=Pakiet%20{p['n']}">Zapytaj o pakiet {p['n']}</a></article>'''
    ini = lambda s: ''.join(x[0] for x in s.split()[:2])
    tabs = ''.join(f'<button role="tab" id="t{j}" aria-controls="r{j}" aria-selected="{"true" if j==0 else "false"}" tabindex="{0 if j==0 else -1}">{c["firma"]}</button>' for j,c in enumerate(CYTATY))
    panels = ''.join(f'''<div role="tabpanel" id="r{j}" aria-labelledby="t{j}"{'' if j==0 else ' hidden'}><blockquote class="bubble">{c['t']}</blockquote>
      <div class="by"><span class="av">{ini(c['osoba'])}</span><div><b>{c['osoba']}</b><span>{c['rola']}, {c['firma']} · {c['miejsce']}</span><br>{pdf_link(c['firma'])}</div></div></div>''' for j,c in enumerate(CYTATY))
    logos = ''.join(f'<div><img src="assets/klienci/{f}.webp" alt="{a}" loading="lazy"></div>' for f,a in KLIENCI)
    pubs = ''.join(f'<article class="ocard"><time datetime="{iso}">{d} · {cat}</time><a {OFF}>{t}</a><p>{ex}</p></article>' for iso,d,cat,t,ex in PUBLIKACJE[:3])
    faq = ''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q,a in FAQ)
    partn = ''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a,b in PARTNERZY)
    tiles = ''.join((f'<a class="pt" href="{h}" target="_blank" rel="noopener">' if h else '<div class="pt">')+
        f'<span class="lg" style="background:{c}"><img src="assets/partnerzy/{lg}" alt="{n}" loading="lazy"></span><span class="tx"><b>{n}</b><em>{k}</em><span>{d}</span></span>'+
        ('</a>' if h else '</div>') for n,k,lg,c,h,d in PARTNERZY_PEŁNI)
    pdfs = ''.join(f'<a href="assets/rekomendacje/{f}" target="_blank" rel="noopener">{w("podpis",30)}{fi}<span>· {d}</span></a>' for fi,d,_,f in REKOMENDACJE)
    team = ''.join(f'''<div class="person"><span class="av">{z['ini']}</span><div><b>{z['n']}</b><span class="ro">{z['r']} – {z['o']}</span><a href="mailto:{z['email']}">{z['email']}</a>{''.join(f' · <a href="{tel_href(t)}">{t}</a>' for t in z['tel'])}</div></div>''' for z in ZESPOL)

    return f'''<!DOCTYPE html>
<html lang="pl">
<head>
{head('Rulity Consulting – kancelaria prawna dla e-commerce','c-ciemny','#1a3c58',S)}
<style>
{font_css(S)}
{CSS}
</style>
</head>
<body>
{SKIP}
<header class="top" data-header><div class="wrap">
  <a class="logo" {OFF}><img src="assets/logo-white.png" alt="Rulity Consulting" width="160" height="44"></a>
  <button class="menu-btn" type="button" data-menu aria-expanded="false">Menu</button>
  <nav aria-label="Menu główne"><a {OFF}>Oferta</a><a {OFF}>Rynki</a><a {OFF}>NIS2</a><a {OFF}>Pakiety</a><a {OFF}>Klienci</a><a {OFF}>Kontakt</a></nav>
  <a class="pill pill-blue" href="{CAL}" target="_blank" rel="noopener">Umów konsultację</a>
</div></header>

<main id="tresc">
<div class="photo">
  <img src="assets/foto/mapa-europy.webp" alt="Biurko z mapą Europy, laptopem i dokumentami" width="1280" height="720">
  <span class="pill pill-cat">Kancelaria prawna dla e-commerce</span>
</div>
<section class="hpanel hero">
  <img class="sygnet" src="assets/sygnet-white.svg" alt="" aria-hidden="true">
  <div class="wrap">
    <div class="hgrid">
      <div>
        <p class="kick">Rulity Consulting · Poznań</p>
        <h1>Prawo, które otwiera<br>rynki Europy</h1>
        <p class="lead">Rejestracje EPR w 27 krajach UE, regulaminy sklepów na 30 rynków i ochrona marki na Amazonie, Allegro, Kauflandzie i eMAG. <b>Prowadzi to jeden zespół i jeden opiekun.</b></p>
        <div class="acts"><a class="pill pill-blue" href="{CAL}" target="_blank" rel="noopener">Wybierz termin w kalendarzu</a><a class="pill pill-line" href="#pakiety">Pakiety współpracy</a></div>
      </div>
      <p class="quote-mini"><b>„Działania kancelarii przyczyniły się do ograniczenia skali naruszeń.”</b>KKS Lech Poznań S.A., rekomendacja z 17.02.2026 r.</p>
    </div>
    <div class="nums">
      <div><b>27</b><span>państw UE – rejestracje i raportowanie EPR</span></div>
      <div><b>30</b><span>rynków – regulaminy zgodne z lokalnym prawem</span></div>
      <div><b>24 h</b><span>odpowiedź merytoryczna w pakiecie PRO</span></div>
      <div><b>16</b><span>partnerów w ekosystemie Rulity</span></div>
    </div>
  </div>
</section>

<section class="sec" id="oferta"><div class="wrap">
  <div class="sec-head"><div><p class="kick">Zakres usług</p><h2>Trzy obszary, jeden partner prawny</h2></div>
  <p class="lead">Od regulaminu pierwszego sklepu po ekspansję na kilkanaście rynków – bez szukania osobnych doradców.</p></div>
  <div class="acc">{acc}
  </div>
</div></section>

<section class="sec"><div class="wrap">
  <div class="sec-head"><div><p class="kick">Sytuacje, w których pomagamy</p><h2>Sprzedaż zatrzymuje się na formalnościach, nie na produkcie</h2></div></div>
  <div class="sit">{sit}</div>
</div></section>

<section class="sec"><div class="wrap dach">
  <article class="ph-card">
    <img src="assets/foto/biuro-berlin.webp" alt="Biuro z widokiem na Reichstag w Berlinie" loading="lazy" width="1280" height="720">
    <div class="pnl"><p class="kick">Ekspansja na rynki DACH</p><h3>Niemcy i Austria krok po kroku</h3>
      <p>Najczęstszy pierwszy kierunek ekspansji naszych Klientów i rynek, na którym błędy formalne kosztują najwięcej – w Niemczech kończą się płatnym upomnieniem (Abmahnung).</p></div>
  </article>
  <div class="steps">
    <div class="wcard"><span class="n">1</span><div><b>Spółka i konto bankowe</b><span>Rejestracja spółki w Niemczech lub Austrii</span></div></div>
    <div class="wcard"><span class="n">2</span><div><b>Systemy recyklingowe</b><span>Rejestracje i raportowanie EPR</span></div></div>
    <div class="wcard"><span class="n">3</span><div><b>Rejestracja VAT</b><span>Rejestracja i bieżące rozliczenia</span></div></div>
    <div class="wcard"><span class="n">4</span><div><b>Regulamin i dokumenty</b><span>Zgodne z niemieckim prawem konsumenckim</span></div></div>
    <a class="pill pill-blue" style="justify-content:center" href="mailto:{MAIL}?subject=Ekspansja%20DACH">Zapytaj o ekspansję</a>
  </div>
</div></section>

<section class="sec" id="rynki"><div class="wrap">
  <div class="atlas" data-map="niemcy">
    <div>
      <p class="kick">Rynki</p><h2>30 rynków, jeden opiekun</h2>
      <p class="lead" style="margin-top:16px">Proszę wskazać kraj na mapie.</p>
      <div class="km2" aria-live="polite">
        <div class="h"><img data-map-flag data-base="assets/ds/modern/flagi/rulity-modern-flaga-{{id}}.svg" src="assets/ds/modern/flagi/rulity-modern-flaga-niemcy.svg" alt="" width="56" height="56"><div><b data-map-name>Niemcy</b><span class="s"><i></i><span data-map-iso>DE</span></span></div></div>
        <p class="rg" data-reg-row>Rejestr / instytucja: <b data-map-reg>LUCID (ZSVR)</b></p>
        <ul data-map-status></ul>
      </div>
      <div class="legend"><span><i style="background:#93b9f5"></i>Wybrany kraj</span><span><i style="background:#3a6386"></i>UE – EPR i regulamin</span><span><i style="background:rgba(147,185,245,.5)"></i>Regulamin (NO, UA, GB)</span></div>
    </div>
    <div>{mapa()}</div>
  </div>
</div></section>

<section class="sec" id="nis2"><div class="wrap nis">
  <div><p class="kick">NIS2 · cyberbezpieczeństwo</p><h2>Czy Państwa organizacja spełnia wymogi NIS2?</h2>
    <p class="lead" style="margin-top:16px">Znowelizowana ustawa o krajowym systemie cyberbezpieczeństwa obejmuje podmioty kluczowe i ważne oraz firmy, które z nimi współpracują.</p>
    <div class="date"><b>3.04.2026</b><span>wejście w życie nowelizacji UKSC</span></div>
    <p class="disc">Materiał informacyjny, nie stanowi porady prawnej.</p></div>
  <div class="big">
    <div class="wcard">{k('deadline')}<b class="ink">24 / 72 h</b><p>Wczesne ostrzeżenie i pełne zgłoszenie incydentu, raport końcowy po miesiącu.</p></div>
    <div class="wcard">{k('przedstawiciel')}<b>300%</b><p>wynagrodzenia – kara dla kierownictwa za brak wdrożenia wymogów.</p></div>
    <div class="wcard">{k('kara')}<b>10 mln €</b><p>lub 2% rocznych przychodów – podmiot kluczowy. Organ stosuje wartość wyższą.</p></div>
    <div class="wcard">{k('uwaga')}<b>7 mln €</b><p>lub 1,4% rocznych przychodów – podmiot ważny.</p></div>
  </div>
</div></section>

<section class="sec" id="pakiety"><div class="wrap">
  <div class="sec-head"><div><p class="kick">Pakiety współpracy</p><h2>Stała obsługa, stała cena</h2></div><p class="lead">Zakres dopasowany do przychodów i liczby rynków. Wycenę przedstawiamy po krótkiej rozmowie.</p></div>
  <div class="pk">{pk}</div>
  <p class="note">Koszty upoważnionych przedstawicieli oraz opłaty zależne od ilości opakowań rozliczane są odrębnie.</p>
</div></section>

<section class="sec" id="klienci"><div class="wrap">
  <div class="sec-head"><div><p class="kick">Klienci</p><h2>Zaufały nam marki z handlu, sportu i produkcji</h2></div></div>
  <div class="logos">{logos}</div>
  <div class="refs"><div><p class="kick" style="margin-bottom:16px">Rekomendacje na piśmie</p><div class="tabs" role="tablist" aria-label="Rekomendacje">{tabs}</div></div><div>{panels}</div></div>
  <div class="pdfs" aria-label="Rekomendacje w PDF">{pdfs}</div>
</div></section>

<section class="sec"><div class="wrap">
  <div class="sec-head"><div><p class="kick">Publikacje</p><h2>Z ostatnich publikacji kancelarii</h2></div></div>
  <div class="pubs">{pubs}</div>
</div></section>

<section class="sec"><div class="wrap faq">
  <div><p class="kick">Pytania</p><h2>Najczęstsze pytania</h2></div><div>{faq}</div>
</div></section>

<section class="sec" id="ekosystem"><div class="wrap">
  <div class="ocard fin"><div><p class="kick">Księgowość dla e-commerce</p><h2 style="font-size:36px">Rulity Finance</h2><p class="lead" style="font-size:17px;margin-top:10px">Biuro księgowe w tym samym standardzie obsługi co kancelaria.</p></div>
    <div><ul><li>Pełna księgowość i KPiR</li><li>VAT w 27 krajach UE, OSS i IOSS</li><li>CIT estoński</li><li>Integracje z marketplace, rozliczenia FBA</li></ul><a class="pill pill-line" style="margin-top:16px" {OFF}>Więcej o Rulity Finance</a></div></div>
  <div class="sec-head" style="margin:64px 0 0"><div><p class="kick">Ekosystem Rulity</p><h2>Partnerzy kancelarii</h2></div><p class="lead">Preferencyjne warunki dla Klientów kancelarii – od fulfillmentu po organizacje odzysku.</p></div>
  <div class="ptn">{tiles}</div>
</div></section>

<section class="cta" id="kontakt">
  <img class="sygnet" src="assets/sygnet-white.svg" alt="" aria-hidden="true">
  <div class="wrap g">
    <div><p class="kick">Następny krok</p><h2>Porozmawiajmy o Państwa sprzedaży</h2>
      <p class="lead" style="margin-top:16px">Pierwsza konsultacja jest bezpłatna. W 30 minut wskażemy, które obowiązki dotyczą Państwa firmy.</p>
      <div class="acts"><a class="pill pill-blue" href="{CAL}" target="_blank" rel="noopener">Wybierz termin w kalendarzu</a><a class="pill pill-line" href="mailto:{MAIL}?subject=Bezp%C5%82atna%20konsultacja">Napisz: {MAIL}</a></div>
      <div class="team">{team}</div></div>
    <div class="wcard light"><p class="kick">Jak wygląda współpraca</p><h3 style="margin-top:8px">Cztery kroki</h3>
      <ol>{''.join(f'<li>{t}</li>' for t,_ in KROKI)}</ol>
      <div class="qrrow"><img src="assets/ds/qr-kalendarz-modern.svg" alt="Kod QR do kalendarza konsultacji"><p>Zeskanuj, aby umówić spotkanie w kalendarzu.</p></div></div>
  </div>
</section>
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
{JS_ACC}
{JS_TABS}
{JS_MAP}
</script>
</body>
</html>'''
