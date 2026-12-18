"""Wariant A – Rulity OFFICIAL, dokument kancelarii (wzorzec: oferta A4 z 23.11.2026)."""
from wspolne import *

S = 'official'

CSS = r'''
:root{--ink:#111418;--navy:#1e3142;--slate:#2b3440;--muted:#646d78;--blue:#1a62f2;--rule:#d8dce1;--rule-soft:#eceef1;--surface:#f4f5f7;
--on-navy:#c7cfd8;--on-navy-soft:#d5dce4;--kick-navy:#8fb0f8;--grey-text:#8a929c;--grey-ring:#a6aeb7;
--serif:"Source Serif 4",Georgia,serif;--sans:"IBM Plex Sans",system-ui,sans-serif}
*{box-sizing:border-box;margin:0;padding:0}
html{scroll-behavior:smooth;scroll-padding-top:110px}
body{background:#fff;color:var(--ink);font:400 16.5px/1.6 var(--sans);-webkit-font-smoothing:antialiased}
img{display:block;max-width:100%;height:auto}
a{color:inherit}
a[aria-disabled]{text-decoration:none;cursor:default}
:focus-visible{outline:2px solid var(--blue);outline-offset:3px}
.skip{position:absolute;left:-9999px;top:0}.skip:focus{left:16px;top:16px;z-index:99;background:#fff;padding:10px 16px;outline:2px solid var(--navy)}
.wrap{max-width:1160px;margin:0 auto;padding:0 56px}
.serif{font-family:var(--serif)}
.kick{font:600 12.5px/1.3 var(--sans);letter-spacing:.2em;text-transform:uppercase;color:var(--blue)}
.lab{font:600 12px/1.3 var(--sans);letter-spacing:.14em;text-transform:uppercase;color:var(--muted)}
.btn{display:inline-flex;align-items:center;justify-content:center;padding:14px 22px;font:600 15px/1 var(--sans);text-decoration:none;border:1px solid var(--blue);background:var(--blue);color:#fff;cursor:pointer}
.btn:hover{background:#0f4fd0}
.btn-out{background:#fff;color:var(--navy);border-color:var(--navy)}.btn-out:hover{background:var(--surface)}
.btn-white{background:transparent;border-color:#fff;color:#fff}.btn-white:hover{background:rgba(255,255,255,.08)}

/* ---- nagłówek dokumentu ---- */
header.doc{position:sticky;top:0;z-index:30;background:#fff}
header.doc .wrap{display:flex;align-items:center;gap:22px;height:92px;border-bottom:1px solid var(--ink)}
header.doc .logo{flex:none}
header.doc .logo img{height:46px;width:auto;max-width:none}
header.doc .div{width:1px;height:30px;background:var(--rule);flex:none}
header.doc nav{display:flex;gap:24px;font-size:15px;font-weight:500}
header.doc .label{margin-left:auto;font-size:12px;font-weight:500;letter-spacing:.2em;color:var(--navy);text-transform:uppercase}
header.doc .btn{padding:11px 16px;font-size:14px}
.menu-btn{display:none;margin-left:auto;background:#fff;border:1px solid var(--navy);color:var(--navy);padding:9px 14px;font:600 14px/1 var(--sans);cursor:pointer}

/* ---- tytuł ---- */
.title{display:grid;grid-template-columns:8fr 4fr;gap:56px;padding:64px 0 56px;align-items:end}
.title>*{min-width:0}
.title h1{font:600 clamp(38px,4.6vw,58px)/1.12 var(--serif);margin:16px 0 22px;letter-spacing:-.005em}
.title .lead{font-size:19.5px;line-height:1.6;color:var(--slate);max-width:32em}
.title .acts{display:flex;gap:12px;flex-wrap:wrap;margin-top:32px}
.gal{background:var(--surface);border:1px solid var(--rule);padding:10px}
.gal img{width:100%;aspect-ratio:5/4;object-fit:cover}
.gal figcaption{display:flex;justify-content:space-between;gap:12px;font-size:13.5px;padding:10px 2px 2px}
.gal figcaption b{font-weight:600}.gal figcaption span{color:var(--muted)}

/* ---- rząd KPI ---- */
.kpis{display:grid;grid-template-columns:repeat(4,1fr);border-top:1px solid var(--ink);border-bottom:1px solid var(--rule)}
.kpis div{padding:22px 24px 24px 0}
.kpis div+div{padding-left:24px;border-left:1px solid var(--rule)}
.kpis .v{font:600 54px/1 var(--serif);color:var(--navy)}
.kpis .v small{font:500 27px var(--serif);color:var(--muted)}
.kpis p{margin-top:12px;font-size:15px;color:var(--slate)}

/* ---- sekcja z numerem ---- */
.sec{padding-top:88px}
.sh{display:flex;align-items:center;gap:14px;margin-bottom:10px}
.sh .no{flex:none;width:32px;height:32px;border-radius:50%;background:var(--navy);color:#fff;font:600 15px/1 var(--sans);display:grid;place-items:center}
.sh h2{font:600 clamp(26px,2.8vw,34px)/1.2 var(--serif)}
.sub{color:var(--muted);max-width:44em;margin:0 0 34px 46px}

/* kolumny argumentów */
.cols3{display:grid;grid-template-columns:repeat(3,1fr);gap:32px}
.col{border-top:2px solid var(--navy);padding-top:20px}
.col .ico{width:44px;height:44px;margin-bottom:14px}
.col h3{font:600 19px/1.3 var(--sans);margin-bottom:8px}
.col>p{color:var(--muted);font-size:15.5px}
.col h4{margin:20px 0 6px}
.col ul{list-style:none}
.col li{font-size:15px;padding:8px 0;border-bottom:1px solid var(--rule-soft)}
.col .more{display:inline-block;margin-top:18px;font-weight:600;font-size:14.5px;color:var(--navy)}
.col .more::after{content:" →";color:var(--blue)}
.cols3.sm .col h3{font-size:17px}
.cols3.sm .col{padding-bottom:6px}

/* ---- pismo NIS2 ---- */
.nis{display:grid;grid-template-columns:7fr 5fr;gap:40px;align-items:start}
.nis>*{min-width:0}
.letter{border:1px solid var(--rule);padding:44px 52px 30px;background:#fff}
.letter .top{display:flex;justify-content:space-between;align-items:flex-start;margin-bottom:34px}
.letter .top img{height:40px;width:auto}
.letter .top span{font-size:14px;color:var(--muted)}
.letter .addr{font-size:15px;line-height:1.5;margin-bottom:22px}
.letter .addr b{font-weight:600}
.letter .re{font:600 20px/1.35 var(--serif);margin-bottom:18px}
.letter .body p{font-size:16px;line-height:1.6;margin-bottom:12px}
.letter ol{margin:6px 0 14px 20px;font-size:16px;line-height:1.55}
.letter li{margin-bottom:6px;padding-left:4px}
.letter .sig{margin-top:22px;font-size:15px}
.letter .sig b{display:block;font:600 17px var(--serif)}
.letter .foot{margin-top:30px;border-top:1px solid var(--rule);padding-top:10px;font-size:11px;line-height:1.5;color:var(--muted)}
.side h3{font:600 20px/1.3 var(--serif);margin-bottom:12px}
.tab{width:100%;border-collapse:collapse;font-size:15px}
.tab th{font:600 11.5px/1.3 var(--sans);letter-spacing:.14em;text-transform:uppercase;color:var(--muted);text-align:left;padding:0 0 8px;border-bottom:1px solid var(--ink)}
.tab td{padding:12px 0;border-bottom:1px solid var(--rule-soft);vertical-align:top}
.tab td:last-child,.tab th:last-child{text-align:right}
.tab td.v{font:600 18px/1.2 var(--serif);color:var(--navy);white-space:nowrap}
.box{background:var(--navy);color:#fff;padding:28px 30px;margin-top:28px}
.box h4{font:600 21px/1.3 var(--serif);margin-bottom:10px}
.box p{color:var(--on-navy);font-size:15px}
.steps4{display:grid;grid-template-columns:1fr;gap:16px;margin-top:28px}
.steps4 div{display:flex;gap:14px}
.steps4 span{color:var(--blue);font-weight:600;font-size:14px;padding-top:2px}
.steps4 b{display:block;font-weight:600;font-size:16px}
.steps4 p{color:var(--muted);font-size:14.5px}
.note{font-size:13px;color:var(--muted);margin-top:16px}

/* ---- pakiety: cennik B + tabela statusów ---- */
.pk-head th{border-top:1px solid var(--ink);border-bottom:1px solid var(--ink)!important;padding:22px 20px 20px!important;vertical-align:bottom!important;font-weight:400}
.pk-head .n{font:600 34px/1 var(--serif);color:var(--navy)}
.pk-head .a{color:var(--muted);font-size:14.5px;margin-top:8px}
.pk-head .r{margin-top:14px;font-size:14px}
.pk-head .r b{font:600 18px var(--serif);color:var(--navy);white-space:nowrap}
.plak{display:inline-block;background:var(--navy);color:#fff;font:600 11px/1 var(--sans);letter-spacing:.14em;text-transform:uppercase;padding:6px 9px;margin-bottom:12px}
.plak-out{display:inline-block;border:1px solid var(--rule);color:var(--muted);font:600 11px/1 var(--sans);letter-spacing:.14em;text-transform:uppercase;padding:5px 9px;margin-bottom:12px;visibility:hidden}
.legend{display:flex;justify-content:flex-end;gap:20px;font-size:13.5px;margin:0 0 10px}
.dot{display:inline-block;width:8px;height:8px;border-radius:50%;background:var(--ink);margin-right:8px;vertical-align:1px}
.dot.o{background:none;border:1px solid var(--grey-ring)}
.price{width:100%;border-collapse:collapse;font-size:15px}
.price col.c{width:16.66%}
.price td,.price th{padding:13px 20px;border-bottom:1px solid var(--rule-soft);vertical-align:top;text-align:left}
.price td+td,.price th+th{border-left:1px solid var(--rule)}
.price tr.grp td{font:600 11.5px/1.3 var(--sans);letter-spacing:.14em;text-transform:uppercase;color:var(--muted);padding-top:24px;border-bottom:1px solid var(--ink)}
.price td.s b{font-weight:600;display:block}
.price td.s span{display:block;color:var(--muted);font-size:14px;margin-top:3px;line-height:1.5}
.price .yes{font-weight:600}
.price .no{color:var(--grey-text)}
.price tfoot td{border-bottom:0;padding-top:20px}
.price tfoot .btn{width:100%;padding:12px 10px;font-size:14px;white-space:nowrap}
.tblw{overflow-x:auto}
.tblw table{min-width:860px}

/* ---- oś czasu pozioma ---- */
.axis{position:relative;display:grid;grid-template-columns:repeat(4,1fr);gap:28px}
.axis::before{content:"";position:absolute;left:0;right:0;top:15px;height:1px;background:var(--navy)}
.axis div{position:relative}
.axis .n{width:32px;height:32px;border-radius:50%;background:var(--navy);color:#fff;font-weight:600;font-size:14px;display:grid;place-items:center;outline:6px solid #fff}
.axis h3{font:600 18px/1.3 var(--sans);margin:18px 0 6px}
.axis p{color:var(--muted);font-size:15px}

/* ---- sprawy ---- */
.case dl{margin-top:4px}
.case dt{font:600 11.5px/1.3 var(--sans);letter-spacing:.14em;text-transform:uppercase;color:var(--muted);margin-top:14px}
.case dd{font-size:15px;line-height:1.55;margin-top:4px}
.case dd.res{font-weight:600}
.case .src{margin-top:16px;font-size:13px;color:var(--muted);font-style:italic}
.case .meta{display:flex;justify-content:space-between;font-size:13.5px;color:var(--muted);margin-bottom:4px}

/* ---- rekomendacje ---- */
.logos{display:grid;grid-template-columns:repeat(8,1fr);border-top:1px solid var(--ink);border-bottom:1px solid var(--rule);margin-bottom:48px}
.logos div{height:90px;display:grid;place-items:center;padding:14px}
.logos div:nth-child(n+9){border-top:1px solid var(--rule-soft)}
.logos div+div{border-left:1px solid var(--rule-soft)}
.logos div:nth-child(9){border-left:0}
.logos img{max-height:32px;width:auto;filter:grayscale(1);opacity:.7;mix-blend-mode:multiply}
.quotes{display:grid;grid-template-columns:7fr 5fr;gap:48px}
.quotes>*{min-width:0}
.qa blockquote{font:500 clamp(23px,2.4vw,30px)/1.42 var(--serif)}
.qa blockquote::before{content:"„";color:var(--navy)}
.qa blockquote::after{content:"”";color:var(--navy)}
.qa p{margin-top:18px;font-size:15px;color:var(--muted)}
.qa p b{color:var(--ink);font-weight:600}
.qb{border-left:1px solid var(--navy);padding-left:24px;margin-bottom:26px}
.qb blockquote{font:500 18px/1.5 var(--serif)}
.qb p{margin-top:10px;font-size:14px;color:var(--muted)}
.qb p b{color:var(--ink);font-weight:600}

/* ---- publikacje, faq ---- */
.pubs{border-top:1px solid var(--ink)}
.pubs li{list-style:none;display:grid;grid-template-columns:180px 1fr;gap:28px;padding:20px 0;border-bottom:1px solid var(--rule-soft)}
.pubs time{font-size:14px;font-weight:600}
.pubs .c{display:block;font-size:13px;color:var(--muted)}
.pubs a{font:600 20px/1.35 var(--serif);text-decoration:none}
.pubs p{color:var(--muted);font-size:15px;margin-top:4px}
.faq{border-top:1px solid var(--ink)}
.faq details{border-bottom:1px solid var(--rule-soft)}
.faq summary{list-style:none;cursor:pointer;display:grid;grid-template-columns:1fr 28px;gap:20px;padding:18px 0;font-weight:600;font-size:17px}
.faq summary::-webkit-details-marker{display:none}
.faq summary::after{content:"+";color:var(--blue);font-size:22px;line-height:1;text-align:right}
.faq details[open] summary::after{content:"−"}
.faq details p{color:var(--muted);padding:0 48px 18px 0;max-width:52em}

/* ---- ekosystem ---- */
.eco{display:grid;grid-template-columns:1fr;gap:0}
.eco ul{columns:2;column-gap:32px;max-width:760px}
.eco>*{min-width:0}
.eco ul{list-style:none;margin-top:12px}
.eco li{padding:8px 0;border-bottom:1px solid var(--rule-soft);font-size:15px}
.eco dl div{display:grid;grid-template-columns:160px 1fr;gap:16px;padding:11px 0;border-bottom:1px solid var(--rule-soft);font-size:15px}
.eco dt{font:600 11.5px/1.6 var(--sans);letter-spacing:.14em;text-transform:uppercase;color:var(--muted)}

/* ---- box CTA ---- */
.cta{background:var(--navy);color:#fff;padding:40px 44px;display:grid;grid-template-columns:1fr 190px;gap:40px;margin-top:88px}
.cta .k{font:600 12.5px/1.3 var(--sans);letter-spacing:.2em;color:var(--kick-navy)}
.cta h2{font:600 clamp(28px,2.8vw,36px)/1.2 var(--serif);margin:12px 0 22px}
.cta .s3{display:grid;grid-template-columns:repeat(3,1fr);gap:22px;font-size:15px;color:var(--on-navy-soft);margin-bottom:28px}
.cta .s3 b{color:#fff;margin-right:8px}
.cta .acts{display:flex;gap:12px;flex-wrap:wrap}
.qr{background:#fff;color:var(--ink);padding:14px;text-align:center;font-size:12.5px;line-height:1.35;align-self:start}
.qr div{background:var(--surface);padding:10px;margin-bottom:8px}
.qr img{width:140px;height:140px;margin:0 auto}
.card-k{display:flex;align-items:center;gap:20px;padding:22px 0;border-bottom:1px solid var(--rule)}
.card-k .ph{width:60px;height:60px;border-radius:50%;background:var(--surface);display:grid;place-items:center;font:600 18px var(--serif);color:var(--navy);flex:none}
.card-k .nm{flex:1}
.card-k .nm b{display:block;font:600 21px var(--serif)}
.card-k .nm span{font-size:14px;color:var(--muted)}
.card-k .c{font-size:15px;font-weight:500;line-height:2}
.card-k .c a{text-decoration:none}
.card-k .c+.c{margin-left:28px}

/* ---- formularz-pismo ---- */
.lf{border:1px solid var(--rule);padding:40px 48px;margin-top:40px}
.lf .lh{display:flex;justify-content:space-between;gap:20px;border-bottom:1px solid var(--ink);padding-bottom:18px;margin-bottom:24px}
.lf .lh b{font:600 22px var(--serif);display:block}
.lf .lh span{font-size:14px;color:var(--muted)}
.lf .g{display:grid;grid-template-columns:1fr 1fr;gap:18px 28px}
.lf .full{grid-column:1/-1}
.lf label{display:block;margin-bottom:6px}
.lf input,.lf select,.lf textarea{width:100%;font:400 16px var(--sans);color:var(--ink);border:0;border-bottom:1px solid var(--ink);padding:10px 2px;background:#fff;border-radius:0;min-width:0}
.lf textarea{border:1px solid var(--rule);min-height:120px;padding:10px;resize:vertical}
.lf .foot{display:flex;justify-content:space-between;align-items:center;gap:20px;flex-wrap:wrap;margin-top:24px}
.lf .foot p{font-size:14px;color:var(--muted);flex:1;min-width:240px}

/* ---- stopka ---- */
footer{margin-top:88px}
footer .sd{display:flex;align-items:center;gap:20px;border-top:1px solid var(--rule);padding-top:14px;font-size:13px;color:var(--muted)}
footer .sd span:first-child{flex:1}
footer .sd .nx{font-weight:600;color:var(--navy)}
footer .grid{display:grid;grid-template-columns:3fr 2fr 2fr 3fr;gap:32px;padding:40px 0 48px;font-size:14.5px}
footer .grid img{height:40px;width:auto}
footer ul{list-style:none}footer li{padding:2px 0}
footer .reg{border-top:1px solid var(--rule);padding:12px 0 36px;font-size:12px;color:var(--muted)}

@media (max-width:1060px){
 header.doc nav,header.doc .label,header.doc .btn,header.doc .div{display:none}
 .menu-btn{display:block}
 header.doc.open nav{display:flex;flex-direction:column;position:absolute;top:92px;left:0;right:0;gap:0;background:#fff;border-bottom:1px solid var(--ink);padding:6px 56px 18px}
 header.doc.open nav a{padding:12px 0;border-bottom:1px solid var(--rule-soft)}
 .title,.nis,.quotes,.eco{grid-template-columns:1fr;gap:36px}
 .kpis{grid-template-columns:1fr 1fr}.kpis div:nth-child(3){border-left:0;padding-left:0}.kpis div:nth-child(n+3){border-top:1px solid var(--rule)}
 .cols3,.axis{grid-template-columns:1fr}.axis::before{display:none}
 .logos{grid-template-columns:repeat(4,1fr)}.logos div:nth-child(5){border-left:0}.logos div:nth-child(n+5){border-top:1px solid var(--rule-soft)}
 .cta{grid-template-columns:1fr}.cta .s3{grid-template-columns:1fr}
 .card-k{flex-wrap:wrap}.card-k .c+.c{margin-left:0}
 footer .grid{grid-template-columns:1fr 1fr}
}
@media (max-width:640px){
 .wrap{padding:0 20px}
 header.doc.open nav{padding:6px 20px 18px}
 .sub{margin-left:0}
 .title h1{font-size:33px}
 .kpis{grid-template-columns:1fr}.kpis div{border-left:0!important;padding-left:0!important}.kpis div+div{border-top:1px solid var(--rule)}
 .letter{padding:28px 22px 20px}
 .steps4,.lf .g{grid-template-columns:1fr}
 .logos{grid-template-columns:repeat(2,1fr)}.logos div{border-left:0!important;border-top:1px solid var(--rule-soft)}
 .pubs li{grid-template-columns:1fr;gap:4px}
 .eco dl div{grid-template-columns:1fr;gap:2px}
 .cta{padding:30px 22px}
 .lf{padding:28px 20px}
 footer .grid{grid-template-columns:1fr}
 footer .sd{flex-wrap:wrap}
}

/* ---- rynki: tabela krajów KO2 ---- */
.ko2w{display:grid;grid-template-columns:repeat(3,1fr);gap:0 32px}
.ko2{width:100%;border-collapse:collapse;font-size:14.5px}
.ko2 th{font:600 11px/1.3 var(--sans);letter-spacing:.14em;text-transform:uppercase;color:var(--muted);text-align:left;padding:0 0 8px;border-bottom:1px solid var(--ink)}
.ko2 td{padding:9px 0;border-bottom:1px solid var(--rule-soft);vertical-align:top}
.ko2 td:first-child{width:34px;padding-top:12px}
.ko2 td img{width:24px;height:16px}
.ko2 b{font-weight:600;display:block}
.ko2 span{color:var(--muted);font-size:13.5px}
.regnote{margin-top:18px;font-size:14.5px;color:var(--slate)}
/* ---- rekomendacje w PDF ---- */
.rek{width:100%;border-collapse:collapse;font-size:15px;margin-top:40px}
.rek th{font:600 11px/1.3 var(--sans);letter-spacing:.14em;text-transform:uppercase;color:var(--muted);text-align:left;padding:0 0 8px;border-bottom:1px solid var(--ink)}
.rek td{padding:12px 0;border-bottom:1px solid var(--rule-soft)}
.rek td:first-child{font-weight:600}
.rek td:nth-child(2){color:var(--muted)}
.rek td:last-child{text-align:right}
.rek a{font-weight:600;color:var(--navy);text-decoration:none;border-bottom:1px solid var(--rule)}
.rek a::after{content:" ↓";color:var(--blue)}
.qa .pdf,.case .pdf{font-weight:600;color:var(--navy);text-decoration:none;border-bottom:1px solid var(--rule)}
/* ---- partnerzy z logo ---- */
.ptn{display:grid;grid-template-columns:repeat(5,1fr);border-top:1px solid var(--ink);border-left:1px solid var(--rule);margin-top:24px}
.pt{display:flex;flex-direction:column;border-right:1px solid var(--rule);border-bottom:1px solid var(--rule);text-decoration:none}
.pt .lg{height:78px;display:grid;place-items:center;padding:14px}
.pt .lg img{max-height:30px;max-width:100%;width:auto}
.pt .tx{padding:12px 14px 14px;border-top:1px solid var(--rule)}
.pt b{display:block;font-weight:600;font-size:14.5px}
.pt em{display:block;font-style:normal;font-size:10.5px;font-weight:600;letter-spacing:.14em;text-transform:uppercase;color:var(--muted);margin:2px 0 4px}
.pt span{font-size:13px;color:var(--muted);line-height:1.45;display:block}
a.pt:hover b{text-decoration:underline}
.btn-print{background:#fff;color:var(--navy);border-color:var(--rule)}
.btn-print:hover{border-color:var(--navy);background:#fff}
@media (max-width:1060px){.ko2w{grid-template-columns:1fr 1fr}.ptn{grid-template-columns:repeat(3,1fr)}}
@media (max-width:640px){.ko2w{grid-template-columns:1fr}.ptn{grid-template-columns:1fr 1fr}.rek td:nth-child(2){display:none}.rek th:nth-child(2){display:none}}
/* ---- druk / PDF: A4 ---- */
@page{size:A4;margin:14mm 14mm 16mm}
@media print{
 html,body{background:#fff;font-size:10.5pt}
 *{-webkit-print-color-adjust:exact;print-color-adjust:exact}
 .skip,header.doc nav,header.doc .btn,.menu-btn,.title .acts,.lf,.price tfoot,.cta .acts,.more,.gal{display:none!important}
 header.doc{position:static}header.doc .wrap{height:auto;padding-bottom:10px}
 .wrap{max-width:none;padding:0}
 .title{grid-template-columns:1fr;padding:18px 0 20px}.title h1{font-size:26pt}
 .sec{padding-top:22px}
 .sh,.sub,h2,h3,.lab{break-after:avoid}
 .cols3{grid-template-columns:1fr 1fr;gap:20px}
 .cols3 .col li,.axis>div,.letter,.side,.ko2,.rek tr,.pt,.cta,.card-k,.faq details,.qa,.qb{break-inside:avoid}
 #nis2,#pakiety,#rynki{break-before:page}
 .tblw{overflow:visible}.tblw table{min-width:0}
 .ptn{grid-template-columns:repeat(5,1fr)}
 a{text-decoration:none}
 footer{margin-top:24px}
}
@media (prefers-reduced-motion:reduce){html{scroll-behavior:auto}}
'''

def build():
    ic = lambda n,s=44: ikona(n,S,False,s)
    sec = lambda n,t,sub='': f'<div class="sh"><span class="no">{n}</span><h2>{t}</h2></div>' + (f'<p class="sub">{sub}</p>' if sub else '<div style="height:24px"></div>')
    areas = ''.join(f'''<article class="col">{ic(o['ikona'])}<h3>{o['n']}</h3><p>{o['lead']}</p>'''+''.join(
        f'<h4 class="lab">{g}</h4><ul>'+''.join(f'<li>{x}</li>' for x in it)+'</ul>' for g,it in o['grupy'])+
        f'<a class="more" {OFF}>Szczegóły obszaru</a></article>' for o in OBSZARY)
    sit = ''.join(f'<article class="col">{ic(i,36)}<h3>{t}</h3><p>{d}</p></article>' for i,t,d in SYTUACJE)
    head_pk = '<th scope="col"><span class="lab">Zakres usługi</span></th>' + ''.join(f'''<th scope="col">{'<span class="plak">Najczęściej wybierany</span>' if p.get('wyr') else '<span class="plak-out">–</span>'}<div class="n">{p['n']}</div><p class="a">{p['aud']}</p><p class="r">Odpowiedź <b>{p['resp']}</b></p></th>''' for p in PAKIETY)
    rows=''; g0=None
    for g,u,o,*v in TABELA:
        if g!=g0: rows+=f'<tr class="grp"><td colspan="4">{g}</td></tr>'; g0=g
        rows+=f'<tr><td class="s"><b>{u}</b><span>{o}</span></td>'+''.join(
            (f'<td class="yes"><span class="dot"></span>{x}</td>' if x else '<td class="no"><span class="dot o"></span>Poza pakietem</td>') for x in v)+'</tr>'
    axis = ''.join(f'<div><span class="n">{j+1}</span><h3>{t}</h3><p>{d}</p></div>' for j,(t,d) in enumerate(KROKI))
    cases = ''.join(f'''<article class="col case"><p class="meta"><span>Sprawa {j+1}</span><span>{c['data']}</span></p><h3 class="serif" style="font-size:22px">{c['klient']}</h3><p>{c['temat']}</p>
      <dl><dt>Stan faktyczny</dt><dd>{c['stan']}</dd><dt>Działania</dt><dd>{c['dzialania']}</dd><dt>Rezultat</dt><dd class="res">{c['wynik']}</dd></dl>
      <p class="src">Opis na podstawie pisemnej rekomendacji Klienta. {pdf_link(c["klient"],"pdf","Rekomendacja w PDF")}</p></article>''' for j,c in enumerate(SPRAWY))
    logos = ''.join(f'<div><img src="assets/klienci/{f}.webp" alt="{a}" loading="lazy"></div>' for f,a in KLIENCI)
    q0 = CYTATY[0]
    qb = ''.join(f'<figure class="qb"><blockquote>{c["t"]}</blockquote><p><b>{c["osoba"]}</b>, {c["rola"]}, {c["firma"]}</p></figure>' for c in CYTATY[1:4])
    pubs = ''.join(f'<li><div><time datetime="{iso}">{d}</time><span class="c">{cat}</span></div><div><a {OFF}>{t}</a><p>{ex}</p></div></li>' for iso,d,cat,t,ex in PUBLIKACJE[:4])
    faq = ''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q,a in FAQ)
    partn = ''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a,b in PARTNERZY)
    tiles = ''.join((f'<a class="pt" href="{h}" target="_blank" rel="noopener">' if h else '<div class="pt">')+
        f'<span class="lg" style="background:{c}"><img src="assets/partnerzy/{lg}" alt="{n}" loading="lazy"></span><span class="tx"><b>{n}</b><em>{k}</em><span>{d}</span></span>'+
        ('</a>' if h else '</div>') for n,k,lg,c,h,d in PARTNERZY_PEŁNI)
    rek = ''.join(f'<tr><td>{fi}</td><td>{t}</td><td>{d}</td><td><a href="assets/rekomendacje/{f}" target="_blank" rel="noopener">PDF</a></td></tr>' for fi,d,t,f in REKOMENDACJE)
    third = 9
    def ko2(lst): return '<table class="ko2"><thead><tr><th></th><th>Kraj · rejestr lub instytucja</th></tr></thead><tbody>'+''.join(
        f'<tr><td>{flaga(k,S,24,16)}</td><td><b>{n}</b><span>{REJESTRY.get(k,"")}</span></td></tr>' for k,n,_ in lst)+'</tbody></table>'
    ko2w = ko2(KRAJE[:9])+ko2(KRAJE[9:18])+ko2(KRAJE[18:])
    karty = ''.join(f'''<div class="card-k"><span class="ph" aria-hidden="true">{z['ini']}</span><div class="nm"><b>{z['n']}</b><span>{z['r']}, Rulity Consulting sp. z o.o. – {z['o']}</span></div>
    <div class="c"><a href="mailto:{z['email']}">{z['email']}</a></div>{('<div class="c">'+'<br>'.join(f'<a href="{tel_href(t)}">{t}</a>' for t in z['tel'])+'</div>') if z['tel'] else ''}</div>''' for z in ZESPOL)

    return f'''<!DOCTYPE html>
<html lang="pl">
<head>
{head('Rulity Consulting – kancelaria prawna dla e-commerce','a-kancelaria','#ffffff',S)}
<style>
{font_css(S)}
{CSS}
</style>
</head>
<body>
{SKIP}
<header class="doc" data-header><div class="wrap">
  <a class="logo" {OFF}><img src="assets/logo.png" alt="Rulity Consulting" width="167" height="46"></a>
  <span class="div"></span>
  <nav aria-label="Menu główne"><a {OFF}>Oferta</a><a {OFF}>NIS2</a><a {OFF}>Pakiety</a><a {OFF}>Klienci</a><a {OFF}>O kancelarii</a><a {OFF}>Kontakt</a></nav>
  <span class="label">Kancelaria prawna dla e-commerce</span>
  <button class="menu-btn" type="button" data-menu aria-expanded="false">Menu</button>
</div></header>

<main id="tresc"><div class="wrap">
<section class="title">
  <div>
    <p class="kick">Rulity Consulting sp. z o.o. · Poznań</p>
    <h1>Prawo e‑commerce<br>w Polsce i całej Unii</h1>
    <p class="lead">Rejestrujemy EPR w 27 krajach UE, przygotowujemy regulaminy sklepów na 30 rynków i chronimy marki naszych Klientów na Amazonie, Allegro, Kauflandzie i eMAG.</p>
    <div class="acts"><a class="btn" href="{CAL}" target="_blank" rel="noopener">Wybierz termin w kalendarzu</a><a class="btn btn-out" href="#pakiety">Pakiety współpracy</a><button class="btn btn-print" type="button" data-print>Zapisz jako PDF</button></div>
  </div>
  <figure class="gal"><img src="assets/foto/ksiega.webp" alt="Otwarta księga i notatnik z piórem" width="1280" height="854"><figcaption><b>Kancelaria w Poznaniu</b><span>ul. Chełmońskiego 22/1</span></figcaption></figure>
</section>

<div class="kpis">
  <div><p class="v">27<small> z 27</small></p><p>państw UE, w których rejestrujemy i raportujemy EPR</p></div>
  <div><p class="v">30</p><p>rynków, na które przygotowujemy regulaminy sklepów</p></div>
  <div><p class="v">24<small> h</small></p><p>na odpowiedź merytoryczną w pakiecie PRO</p></div>
  <div><p class="v">16</p><p>partnerów w ekosystemie Rulity</p></div>
</div>

<section class="sec" id="oferta">
  {sec(1,'Zakres praktyki','Jeden partner od prawa e-commerce, ekspansji zagranicznej i bieżącej obsługi spółki.')}
  <div class="cols3">{areas}</div>
</section>

<section class="sec">
  {sec(2,'Sytuacje, w których pomagamy','Sprzedaż za granicą zatrzymuje się najczęściej na formalnościach, nie na produkcie.')}
  <div class="cols3 sm">{sit}</div>
</section>

<section class="sec" id="nis2">
  {sec(3,'NIS2 – notatka dla zarządów','Nowe obowiązki w zakresie cyberbezpieczeństwa omawiamy w formie pisma kancelarii.')}
  <div class="nis">
    <article class="letter">
      <div class="top"><img src="assets/logo.png" alt="Rulity Consulting" width="146" height="40"><span>Poznań, 14 grudnia 2026 r.</span></div>
      <p class="addr"><b>Zarządy podmiotów kluczowych i ważnych</b><br>oraz ich kontrahenci</p>
      <p class="re">Dotyczy: obowiązków wynikających z dyrektywy NIS2 i nowelizacji ustawy o krajowym systemie cyberbezpieczeństwa</p>
      <div class="body">
        <p>Szanowni Państwo,</p>
        <p>od 3 kwietnia 2026 r. obowiązuje znowelizowana ustawa o krajowym systemie cyberbezpieczeństwa, wdrażająca dyrektywę NIS2. Najważniejsze obowiązki to:</p>
        <ol><li>zgłaszanie incydentów: wczesne ostrzeżenie w ciągu 24 godzin, pełne zgłoszenie w ciągu 72 godzin i raport końcowy po miesiącu;</li>
        <li>osobista odpowiedzialność kierownictwa za brak wdrożenia wymogów – kara do 300% wynagrodzenia;</li>
        <li>ciągłe monitorowanie systemów i nowoczesne zabezpieczenia IT;</li>
        <li>obowiązkowa wymiana informacji o zagrożeniach na poziomie Unii.</li></ol>
        <p>Przepisy dotyczą także firm współpracujących z podmiotami kluczowymi. Zapraszamy na konsultację, podczas której sprawdzimy, czy obejmują Państwa organizację.</p>
      </div>
      <p class="sig"><b>Zespół Rulity Consulting</b>Kancelaria prawna dla e-commerce</p>
      <p class="foot">{REJESTR}</p>
    </article>
    <aside class="side">
      <h3>Progi i sankcje</h3>
      <table class="tab"><thead><tr><th>Podmiot</th><th>Kara maks.</th></tr></thead><tbody>
        <tr><td><b style="font-weight:600">Kluczowy</b><br><span style="color:var(--muted);font-size:14px">ponad 250 pracowników, przychody ponad 50 mln EUR</span></td><td class="v">10 mln € / 2%</td></tr>
        <tr><td><b style="font-weight:600">Ważny</b><br><span style="color:var(--muted);font-size:14px">co najmniej 50 pracowników, przychody ponad 10 mln EUR</span></td><td class="v">7 mln € / 1,4%</td></tr></tbody></table>
      <p class="note">Procent rocznych przychodów z poprzedniego roku. Organ nadzorczy stosuje wartość wyższą. Materiał informacyjny, nie stanowi porady prawnej.</p>
      <div class="steps4">
        <div><span>01</span><div><b>Analiza luk</b><p>Audyt zgodności i stanu zabezpieczeń</p></div></div>
        <div><span>02</span><div><b>Wdrożenia</b><p>Ochrona infrastruktury dopasowana do skali</p></div></div>
        <div><span>03</span><div><b>Ciągły nadzór</b><p>Całodobowe wykrywanie zagrożeń (SOC)</p></div></div>
        <div><span>04</span><div><b>Dokumentacja</b><p>Procedury i zgłoszenia zgodne z ustawą</p></div></div>
      </div>
      <div class="box"><h4>Kierownictwo odpowiada osobiście</h4><p>Brak wdrożenia wymogów NIS2 może skutkować karą do 300% wynagrodzenia osoby zarządzającej.</p></div>
    </aside>
  </div>
</section>

<section class="sec" id="pakiety">
  {sec(4,'Pakiety współpracy','Zakres zależy od przychodów i liczby rynków. Cenę ustalamy po krótkiej rozmowie i pozostaje ona stała.')}
  <p class="legend"><span><span class="dot"></span>W pakiecie</span><span style="color:var(--grey-text)"><span class="dot o"></span>Poza pakietem</span></p>
  <div class="tblw">
    <table class="price"><colgroup><col><col class="c"><col class="c"><col class="c"></colgroup><thead class="pk-head"><tr>{head_pk}</tr></thead><tbody>{rows}</tbody>
      <tfoot><tr><td></td>{''.join(f'<td><a class="btn {"" if p.get("wyr") else "btn-out"}" href="mailto:{MAIL}?subject=Pakiet%20{p["n"]}">Zapytaj o {p["n"]}</a></td>' for p in PAKIETY)}</tr></tfoot></table>
  </div>
  <p class="note">Koszty upoważnionych przedstawicieli oraz opłaty zależne od ilości opakowań rozliczane są odrębnie.</p>
</section>

<section class="sec" id="rynki">
  {sec(5,'Rynki: rejestry EPR w 27 państwach','Przy każdym kraju podajemy kluczowy rejestr lub instytucję EPR. Regulaminy sklepów przygotowujemy także dla Norwegii, Ukrainy i Wielkiej Brytanii – razem 30 rynków.')}
  <div class="ko2w">{ko2w}</div>
</section>

<section class="sec">
  {sec(6,'Przebieg współpracy')}
  <div class="axis">{axis}</div>
</section>

<section class="sec" id="sprawy">
  {sec(7,'Wybrane sprawy','Trzy przykłady z praktyki kancelarii, opisane na podstawie pisemnych rekomendacji Klientów.')}
  <div class="cols3">{cases}</div>
</section>

<section class="sec" id="klienci">
  {sec(8,'Klienci i rekomendacje')}
  <div class="logos">{logos}</div>
  <div class="quotes">
    <figure class="qa"><blockquote>{q0['t']}</blockquote><p><b>{q0['osoba']}</b>, {q0['rola']}, {q0['firma']} · {q0['miejsce']} · {pdf_link(q0['firma'],'pdf','PDF')}</p></figure>
    <div>{qb}</div>
  </div>
  <table class="rek"><thead><tr><th>Rekomendacja na piśmie</th><th>Zakres</th><th>Data</th><th></th></tr></thead><tbody>{rek}</tbody></table>
</section>

<section class="sec">
  {sec(9,'Publikacje kancelarii')}
  <ul class="pubs">{pubs}</ul>
</section>

<section class="sec eco">
  <div>{sec(10,'Rulity Finance i partnerzy')}<p style="color:var(--muted)">Biuro księgowe dla e-commerce, w tym samym standardzie obsługi co kancelaria.</p>
    <ul><li>Pełna księgowość i KPiR</li><li>VAT w 27 krajach UE, procedury OSS i IOSS</li><li>CIT estoński</li><li>Integracje z marketplace i rozliczenia Amazon FBA</li></ul></div>
  </section>
<div class="ptn">{tiles}</div>

<section class="sec" id="faq">
  {sec(11,'Pytania i odpowiedzi')}
  <div class="faq">{faq}</div>
</section>

<section id="kontakt">
  <div class="cta">
    <div>
      <p class="k">NASTĘPNY KROK</p>
      <h2>Zapraszamy na bezpłatną konsultację</h2>
      <div class="s3"><div><b>1</b>Poznajemy model sprzedaży i rynki Państwa firmy</div><div><b>2</b>Wskazujemy obowiązki i priorytety</div><div><b>3</b>Przedstawiamy zakres współpracy z wyceną</div></div>
      <div class="acts"><a class="btn" href="{CAL}" target="_blank" rel="noopener">Wybierz termin w kalendarzu</a><a class="btn btn-white" href="#pismo">Zostaw kontakt</a></div>
    </div>
    <div class="qr"><div><img src="assets/ds/qr-kalendarz-official.svg" alt="Kod QR do kalendarza konsultacji"></div>Zeskanuj, aby umówić spotkanie</div>
  </div>
  {karty}
  <form class="lf" id="pismo" data-mailto novalidate aria-label="Zapytanie do kancelarii">
    <div class="lh"><div><b>Zapytanie do kancelarii</b><span>Do: Rulity Consulting sp. z o.o., ul. Chełmońskiego 22/1, 60-756 Poznań</span></div></div>
    <div class="g">
      <div><label class="lab" for="f-osoba">Imię i nazwisko</label><input id="f-osoba" name="osoba" autocomplete="name" required></div>
      <div><label class="lab" for="f-firma">Firma</label><input id="f-firma" name="firma" autocomplete="organization"></div>
      <div><label class="lab" for="f-email">Adres e-mail</label><input id="f-email" name="email" type="email" autocomplete="email" required></div>
      <div><label class="lab" for="f-tel">Telefon</label><input id="f-tel" name="telefon" type="tel" autocomplete="tel"></div>
      <div class="full"><label class="lab" for="f-temat">Dotyczy</label><select id="f-temat" name="temat">{opcje()}</select></div>
      <div class="full"><label class="lab" for="f-tresc">Treść zapytania</label><textarea id="f-tresc" name="tresc"></textarea></div>
    </div>
    <div class="foot"><p data-form-note>Otworzy się Państwa program pocztowy z gotową wiadomością do {MAIL}.</p><button class="btn" type="submit">Przygotuj wiadomość</button></div>
  </form>
</section>
</div></main>

<footer><div class="wrap">
  <div class="sd"><span>Rulity Consulting sp. z o.o. · ul. Chełmońskiego 22/1, 60-756 Poznań · www.rulity.pl</span><span class="nx">Kancelaria prawna dla e-commerce</span></div>
  <div class="grid">
    <div><img src="assets/logo.png" alt="Rulity Consulting" width="146" height="40"></div>
    <div><p class="lab" style="margin-bottom:8px">Strona</p><ul><li><a {OFF}>Oferta</a></li><li><a {OFF}>NIS2</a></li><li><a {OFF}>Pakiety</a></li></ul></div>
    <div><p class="lab" style="margin-bottom:8px">Dokumenty</p><ul><li><a {OFF}>Polityka prywatności</a></li><li><a {OFF}>Regulamin</a></li></ul></div>
    <div><p class="lab" style="margin-bottom:8px">Kontakt</p><ul><li><a href="mailto:{MAIL}">{MAIL}</a></li><li><a href="tel:+48573569071">+48 573 569 071</a></li></ul></div>
  </div>
  <p class="reg">{REJESTR}</p>
</div></footer>
<script>
{JS_MENU}
{JS_FORM}
{JS_PRINT}
addEventListener('beforeprint',function(){{document.querySelectorAll('details').forEach(function(d){{d.dataset.w=d.open;d.open=true}})}});addEventListener('afterprint',function(){{document.querySelectorAll('details').forEach(function(d){{d.open=d.dataset.w==='true'}})}});
</script>
</body>
</html>'''
