"""Wariant B – Rulity OFFICIAL, raport: każda sekcja to strona z nagłówkiem i stopką dokumentu."""
from wspolne import *

S = 'official'
STRONY = 7

CSS = r'''
:root{--ink:#111418;--navy:#1e3142;--slate:#2b3440;--muted:#646d78;--blue:#1a62f2;--rule:#d8dce1;--rule-soft:#eceef1;--surface:#f4f5f7;
--on-navy:#c7cfd8;--on-navy-soft:#d5dce4;--kick-navy:#8fb0f8;--grey-text:#8a929c;--grey-ring:#a6aeb7;
--serif:"Source Serif 4",Georgia,serif;--sans:"IBM Plex Sans",system-ui,sans-serif}
*{box-sizing:border-box;margin:0;padding:0}
html{scroll-behavior:smooth;scroll-padding-top:80px;background:var(--surface)}
body{color:var(--ink);font:400 16.5px/1.6 var(--sans);-webkit-font-smoothing:antialiased;background:var(--surface)}
img{display:block;max-width:100%;height:auto}
a{color:inherit}
a[aria-disabled]{text-decoration:none;cursor:default}
:focus-visible{outline:2px solid var(--blue);outline-offset:3px}
.skip{position:absolute;left:-9999px;top:0}.skip:focus{left:16px;top:16px;z-index:99;background:#fff;padding:10px 16px;outline:2px solid var(--navy)}
.kick{font:600 12.5px/1.3 var(--sans);letter-spacing:.2em;text-transform:uppercase;color:var(--blue)}
.lab{font:600 11.5px/1.3 var(--sans);letter-spacing:.14em;text-transform:uppercase;color:var(--muted)}
.serif{font-family:var(--serif)}
.btn{display:inline-flex;align-items:center;justify-content:center;padding:14px 22px;font:600 15px/1 var(--sans);text-decoration:none;border:1px solid var(--blue);background:var(--blue);color:#fff}
.btn:hover{background:#0f4fd0}
.btn-out{background:#fff;color:var(--navy);border-color:var(--navy)}
.btn-white{background:transparent;border-color:#fff;color:#fff}

/* ---- pasek nawigacji ---- */
.bar{position:sticky;top:0;z-index:30;background:#fff;border-bottom:1px solid var(--rule)}
.bar .in{max-width:1120px;margin:0 auto;padding:0 48px;height:68px;display:flex;align-items:center;gap:22px}
.bar .logo{flex:none}.bar .logo img{height:38px;width:auto;max-width:none}
.bar nav{display:flex;gap:4px;margin-left:auto;font-size:14px}
.bar nav a{padding:6px 10px;text-decoration:none;color:var(--slate)}
.bar nav a b{color:var(--blue);font-weight:600;margin-right:6px}
.bar nav a:hover{background:var(--surface)}
.bar nav a[aria-current]{color:var(--navy);box-shadow:inset 0 -2px 0 var(--navy)}
.bar .btn{padding:10px 14px;font-size:14px}
.menu-btn{display:none;margin-left:auto;background:#fff;border:1px solid var(--navy);color:var(--navy);padding:8px 14px;font:600 14px/1 var(--sans);cursor:pointer}

/* ---- strona raportu ---- */
.page{max-width:1120px;margin:36px auto;background:#fff;border:1px solid var(--rule);padding:44px 56px 30px}
.ph{display:flex;align-items:center;gap:16px;padding-bottom:16px;border-bottom:1px solid var(--ink);margin-bottom:40px}
.ph img{height:32px;width:auto}
.ph .div{width:1px;height:22px;background:var(--rule)}
.ph .sec{font-size:13px;color:var(--muted)}
.ph .label{margin-left:auto;font-size:11.5px;font-weight:500;letter-spacing:.2em;text-transform:uppercase;color:var(--navy)}
.pf{display:flex;align-items:center;gap:20px;border-top:1px solid var(--rule);padding-top:12px;margin-top:48px;font-size:12.5px;color:var(--muted)}
.pf span:first-child{flex:1}
.pf .nx{font-weight:600;color:var(--navy);text-decoration:none}
.pf .nx i{font-style:normal;color:var(--blue)}
.pf .pg{font-weight:600;color:var(--ink)}
.h1{font:600 clamp(38px,4.6vw,58px)/1.12 var(--serif);margin:14px 0 20px}
.h2{font:600 clamp(28px,3vw,38px)/1.18 var(--serif);margin:12px 0 14px}
.lead{font-size:19px;line-height:1.6;color:var(--slate);max-width:36em}
.sh{display:flex;align-items:center;gap:12px;margin:40px 0 18px}
.sh .no{flex:none;width:26px;height:26px;border-radius:50%;background:var(--navy);color:#fff;font:600 13px/1 var(--sans);display:grid;place-items:center}
.sh h3{font:600 21px/1.3 var(--serif)}

/* okładka */
.cover{display:grid;grid-template-columns:7fr 5fr;gap:48px;align-items:start}
.cover>*{min-width:0}
.acts{display:flex;gap:12px;flex-wrap:wrap;margin-top:28px}
.gal{display:grid;grid-template-columns:1fr 1fr;gap:6px}
.gal div{background:var(--surface);border:1px solid var(--rule);padding:6px}
.gal img{width:100%;aspect-ratio:3/4;object-fit:cover}
.gal-cap{display:flex;justify-content:space-between;font-size:13px;margin-top:8px}
.gal-cap b{font-weight:600}.gal-cap span{color:var(--muted)}
.kpis{display:grid;grid-template-columns:repeat(3,1fr);border-top:1px solid var(--ink);margin-top:44px}
.kpis div{padding:18px 24px 0 0}
.kpis div+div{padding-left:24px;border-left:1px solid var(--rule)}
.kpis .v{font:600 50px/1 var(--serif);color:var(--navy)}
.kpis .v small{font:500 25px var(--serif);color:var(--muted)}
.kpis p{margin-top:10px;font-size:14.5px;color:var(--slate)}
.toc{margin-top:44px;border-top:1px solid var(--ink)}
.toc a{display:grid;grid-template-columns:60px 1fr auto;gap:16px;padding:12px 0;border-bottom:1px solid var(--rule-soft);text-decoration:none;font-size:16px}
.toc a b{color:var(--blue);font-weight:600}
.toc a span:last-child{color:var(--muted);font-size:14px}
.toc a:hover span:nth-child(2){text-decoration:underline}

/* rynki: mapa + tabela krajów */
.atlas{display:grid;grid-template-columns:6fr 6fr;gap:40px;align-items:start}
.atlas>*{min-width:0}
.eumap{display:block;width:100%;height:auto}
.eumap path{stroke:#fff;stroke-width:1.3;transition:fill .15s}
.eumap .m-x{fill:#eceef1}.eumap .m-eu{fill:#d8dce1;cursor:pointer}.eumap .m-reg{fill:rgba(30,49,66,.32);cursor:pointer}
.eumap .m-dot{fill:#d8dce1;stroke:#fff;stroke-width:2;cursor:pointer}
.eumap .m-eu:hover,.eumap .m-reg:hover{fill:#a6aeb7}
.eumap .on{fill:var(--navy)!important}
.eumap path:focus{outline:none;fill:var(--navy);stroke:var(--blue);stroke-width:2}
.mlegend{display:flex;gap:18px;flex-wrap:wrap;font-size:13px;color:var(--muted);margin-top:10px}
.mlegend span{display:flex;gap:8px;align-items:center}.mlegend i{width:12px;height:12px}
.ko1{border-top:2px solid var(--navy);padding-top:16px;margin-top:22px}
.ko1 .h{display:flex;gap:14px;align-items:center}
.ko1 .h img{width:36px;height:24px}
.ko1 .h b{font:500 26px/1.1 var(--serif)}
.ko1 table{width:100%;border-collapse:collapse;margin-top:12px;font-size:14.5px}
.ko1 td{padding:8px 0;border-bottom:1px solid var(--rule-soft);vertical-align:top}
.ko1 td:first-child{color:var(--muted);width:120px}
.ko2{width:100%;border-collapse:collapse;font-size:14.5px}
.ko2 th{font:600 11px/1.3 var(--sans);letter-spacing:.14em;text-transform:uppercase;color:var(--muted);text-align:left;padding:0 0 8px;border-bottom:1px solid var(--ink)}
.ko2 td{padding:0;border-bottom:1px solid var(--rule-soft)}
.ko2 button{all:unset;box-sizing:border-box;cursor:pointer;width:100%;display:grid;grid-template-columns:34px 1fr auto;gap:10px;align-items:center;padding:7px 6px}
.ko2 button img{width:24px;height:16px}
.ko2 button:hover,.ko2 button.on{background:var(--surface)}
.ko2 button.on b{text-decoration:underline;text-underline-offset:3px}
.ko2 button:focus-visible{outline:2px solid var(--blue);outline-offset:-2px}
.ko2 b{font-weight:500}
.ko2 .st{font-size:13px;font-weight:600;white-space:nowrap}
.ko2 .st.r{font-weight:400;font-style:italic;color:var(--muted)}
.dot{display:inline-block;width:7px;height:7px;border-radius:50%;background:var(--ink);margin-right:7px;vertical-align:1px}
.dot.o{background:none;border:1px solid var(--navy)}
.ko2wrap{display:grid;grid-template-columns:1fr 1fr;gap:0 28px;margin-top:30px}
.legend{display:flex;gap:18px;font-size:13px;margin-bottom:10px;justify-content:flex-end}

/* obszary + porównanie */
.areas{border-top:1px solid var(--ink)}
.area{display:grid;grid-template-columns:56px 4fr 7fr;gap:24px;padding:26px 0;border-bottom:1px solid var(--rule)}
.area .ico{width:40px;height:40px}
.area h3{font:600 24px/1.25 var(--serif);margin-bottom:8px}
.area p{color:var(--muted);font-size:15.5px}
.area .g{display:grid;grid-template-columns:1fr 1fr;gap:24px}
.area h4{margin-bottom:6px}
.area ul{list-style:none}
.area li{font-size:15px;padding:6px 0;border-bottom:1px solid var(--rule-soft)}
.cmp{display:grid;grid-template-columns:1fr 1fr;margin-top:8px}
.cmp>div{padding:26px 28px}
.cmp .a{background:var(--surface)}
.cmp .b{background:var(--navy);color:#fff}
.cmp h4{font:500 24px var(--serif);margin-bottom:10px}
.cmp .a h4{color:var(--muted)}
.cmp li{list-style:none;display:flex;gap:12px;padding:10px 0;border-top:1px solid var(--rule);font-size:15.5px}
.cmp .a li{color:var(--muted)}
.cmp .b li{border-color:rgba(255,255,255,.18);color:#fff}
.cmp li span{font-weight:700;flex:none}
.cmp .b li span{color:var(--kick-navy)}

/* NIS2 */
.nis{display:grid;grid-template-columns:7fr 5fr;gap:40px}
.nis>*{min-width:0}
.tl{position:relative;display:flex;justify-content:space-between;margin:12px 0 8px;padding-top:6px}
.tl::before{content:"";position:absolute;left:0;right:0;top:54px;height:1px;background:var(--ink)}
.tl div{position:relative;width:24%}
.tl .d{font:500 24px/1 var(--serif);margin-bottom:16px;display:block}
.tl .c{display:block;width:14px;height:14px;border-radius:50%;background:var(--ink);border:1.5px solid var(--ink)}
.tl div:first-child .c{background:#fff}
.tl div:nth-child(2) .c{outline:4px solid var(--blue);outline-offset:3px}
.tl p{font-size:14.5px;color:var(--slate);margin-top:14px}
.kom{border:1px solid var(--rule);padding:28px 24px 20px;position:relative;margin-top:36px}
.kom .lt{position:absolute;top:-11px;left:18px;background:#fff;padding:0 10px;display:flex;gap:8px;align-items:center;font:600 12px/1 var(--sans);letter-spacing:.2em;color:var(--navy)}
.kom .lt img{width:20px;height:20px}
.kom p{font-size:16px}
.tab{width:100%;border-collapse:collapse;font-size:15px}
.tab th{font:600 11px/1.3 var(--sans);letter-spacing:.14em;text-transform:uppercase;color:var(--muted);text-align:left;padding:0 0 8px;border-bottom:1px solid var(--ink)}
.tab td{padding:12px 0;border-bottom:1px solid var(--rule-soft);vertical-align:top}
.tab td:last-child,.tab th:last-child{text-align:right}
.tab td.v{font:600 18px/1.2 var(--serif);color:var(--navy);white-space:nowrap}
.box{background:var(--navy);color:#fff;padding:26px 28px;margin-top:26px}
.box .k{font:600 12px/1 var(--sans);letter-spacing:.2em;color:var(--kick-navy)}
.box h4{font:600 21px/1.3 var(--serif);margin:10px 0 8px}
.box p{color:var(--on-navy);font-size:15px}
.note{font-size:13px;color:var(--muted);margin-top:14px}

/* pakiety: kolumny */
.pk{display:grid;grid-template-columns:repeat(3,1fr);gap:28px}
.pk article{border-top:2px solid var(--rule);padding-top:18px;display:flex;flex-direction:column}
.pk article.w{border-top-color:var(--navy)}
.pk .plak{display:inline-block;align-self:flex-start;background:var(--navy);color:#fff;font:600 11px/1 var(--sans);letter-spacing:.14em;text-transform:uppercase;padding:6px 9px;margin-bottom:12px}
.pk .sp{height:23px;margin-bottom:12px}
.pk h3{font:600 36px/1 var(--serif);color:var(--navy)}
.pk .a{color:var(--muted);font-size:14.5px;margin:8px 0 14px}
.pk .r{display:flex;justify-content:space-between;padding:10px 0;border-top:1px solid var(--rule);border-bottom:1px solid var(--rule);font-size:14px}
.pk .r b{font:600 18px var(--serif);color:var(--navy)}
.pk ul{list-style:none;flex:1;margin-top:8px}
.pk li{font-size:15px;padding:7px 0;border-bottom:1px solid var(--rule-soft)}
.pk .btn{margin-top:20px}

/* klienci */
.logos{display:grid;grid-template-columns:repeat(8,1fr);border-top:1px solid var(--ink);border-bottom:1px solid var(--rule);margin:10px 0 40px}
.logos div{height:84px;display:grid;place-items:center;padding:12px}
.logos div:nth-child(n+9){border-top:1px solid var(--rule-soft)}
.logos img{max-height:30px;width:auto;filter:grayscale(1);opacity:.7;mix-blend-mode:multiply}
.qa{border-top:2px solid var(--ink);padding-top:30px}
.qa blockquote{font:500 clamp(24px,2.6vw,32px)/1.36 var(--serif)}
.who{display:flex;gap:16px;align-items:center;margin-top:24px}
.who .av{width:52px;height:52px;border-radius:50%;background:var(--rule-soft);display:grid;place-items:center;font-weight:700;color:var(--muted);flex:none}
.who b{display:block;font-weight:600}.who span{color:var(--muted);font-size:14.5px}
.case{display:grid;grid-template-columns:1fr 1fr 1.25fr;gap:24px;margin-top:20px}
.case>div{display:flex;gap:14px}
.case .n{color:var(--blue);font-weight:600;font-size:14px;padding-top:2px}
.case b{display:block;font-weight:600}
.case p{color:var(--muted);font-size:15px}
.case .box{margin-top:0;display:block}
.case.c3{grid-template-columns:repeat(3,1fr);margin-top:0}
.qb{display:grid;grid-template-columns:1fr 1fr;gap:28px;margin-top:36px}
.qb figure{border-left:3px solid var(--blue);padding-left:22px}
.qb blockquote{font:italic 400 18px/1.5 var(--sans)}
.qb figcaption{font-size:14px;margin-top:10px;font-weight:600}
.qb figcaption span{font-weight:400;color:var(--muted)}

/* wiedza i kontakt */
.pubs li{list-style:none;display:grid;grid-template-columns:140px 1fr;gap:24px;padding:16px 0;border-bottom:1px solid var(--rule-soft)}
.pubs{border-top:1px solid var(--ink)}
.pubs time{font-size:14px;font-weight:600}
.pubs .c{display:block;font-size:13px;color:var(--muted)}
.pubs a{font:600 19px/1.35 var(--serif);text-decoration:none}
.pubs p{color:var(--muted);font-size:14.5px;margin-top:2px}
.pq details{border-bottom:1px solid var(--rule)}
.pq summary{list-style:none;cursor:pointer;padding:18px 36px 18px 0;position:relative}
.pq summary::-webkit-details-marker{display:none}
.pq summary small{display:block;margin-bottom:6px}
.pq summary span{font:500 21px/1.35 var(--serif)}
.pq summary::after{content:"+";position:absolute;right:0;top:34px;color:var(--blue);font-size:22px}
.pq details[open] summary::after{content:"−"}
.pq details div{padding:0 36px 20px 0}
.pq details div small{display:block;margin-bottom:6px}
.pq details p{font-size:16px}
.two{display:grid;grid-template-columns:1fr 1fr;gap:44px}
.two>*{min-width:0}
.cta{background:var(--navy);color:#fff;padding:36px 40px;display:grid;grid-template-columns:1fr 176px;gap:36px;margin-top:44px}
.cta .k{font:600 12.5px/1.3 var(--sans);letter-spacing:.2em;color:var(--kick-navy)}
.cta h2{font:600 clamp(26px,2.6vw,34px)/1.2 var(--serif);margin:12px 0 20px}
.cta .s3{display:grid;grid-template-columns:repeat(3,1fr);gap:20px;font-size:15px;color:var(--on-navy-soft);margin-bottom:26px}
.cta .s3 b{color:#fff;margin-right:8px}
.cta .acts{display:flex;gap:12px;flex-wrap:wrap}
.qr{background:#fff;color:var(--ink);padding:12px;text-align:center;font-size:12px;line-height:1.35;align-self:start}
.qr div{background:var(--surface);padding:8px;margin-bottom:6px}
.qr img{width:130px;height:130px;margin:0 auto}
.card-k{display:flex;align-items:center;gap:18px;padding:20px 0;border-bottom:1px solid var(--rule)}
.card-k .ph2{width:56px;height:56px;border-radius:50%;background:var(--surface);display:grid;place-items:center;font:600 17px var(--serif);color:var(--navy);flex:none}
.card-k .nm{flex:1}
.card-k .nm b{display:block;font:600 20px var(--serif)}
.card-k .nm span{font-size:14px;color:var(--muted)}
.card-k .c{font-size:15px;font-weight:500;line-height:2}
.card-k .c a{text-decoration:none}
.card-k .c+.c{margin-left:26px}
.eco dl div{display:grid;grid-template-columns:150px 1fr;gap:14px;padding:10px 0;border-bottom:1px solid var(--rule-soft);font-size:15px}
.eco dt{font:600 11px/1.7 var(--sans);letter-spacing:.14em;text-transform:uppercase;color:var(--muted)}
footer{max-width:1120px;margin:0 auto;padding:10px 56px 40px;font-size:12px;color:var(--muted)}

@media (max-width:1060px){
 .bar nav,.bar .btn{display:none}.menu-btn{display:block}
 .bar.open nav{display:flex;flex-direction:column;position:absolute;top:68px;left:0;right:0;background:#fff;border-bottom:1px solid var(--rule);padding:6px 48px 16px;gap:0}
 .bar.open nav a{padding:12px 0;border-bottom:1px solid var(--rule-soft)}
 .page{margin:20px 16px;padding:32px 32px 24px}
 .cover,.atlas,.nis,.two{grid-template-columns:1fr;gap:32px}
 .area{grid-template-columns:48px 1fr}.area .g{grid-column:1/-1}
 .pk,.case,.qb,.case.c3{grid-template-columns:1fr}
 .logos{grid-template-columns:repeat(4,1fr)}.logos div:nth-child(n+5){border-top:1px solid var(--rule-soft)}
 .cta{grid-template-columns:1fr}.cta .s3{grid-template-columns:1fr}
 .card-k{flex-wrap:wrap}.card-k .c+.c{margin-left:0}
}
@media (max-width:640px){
 .bar .in{padding:0 18px}.bar.open nav{padding:6px 18px 16px}
 .page{margin:0;border-left:0;border-right:0;padding:26px 20px 20px}
 .ph .sec,.ph .div,.ph img{display:none}
 .ph .label{margin-left:0}
 .kpis{grid-template-columns:1fr}.kpis div{border-left:0!important;padding-left:0!important}.kpis div+div{border-top:1px solid var(--rule)}
 .ko2wrap,.cmp,.area .g{grid-template-columns:1fr}
 .tl{flex-direction:column;gap:18px}.tl::before{display:none}.tl div{width:auto}
 .logos{grid-template-columns:repeat(2,1fr)}.logos div{border-top:1px solid var(--rule-soft)}
 .pubs li{grid-template-columns:1fr;gap:4px}
 .eco dl div{grid-template-columns:1fr;gap:2px}
 .pf{flex-wrap:wrap}.pf span:first-child{flex-basis:100%}
 .cta{padding:28px 20px}
 footer{padding:16px 20px 30px}
}

.ko2 .rg{display:block;font-size:12.5px;color:var(--muted);font-weight:400;margin-top:1px}
.rek{width:100%;border-collapse:collapse;font-size:15px;margin-top:20px}
.rek th{font:600 11px/1.3 var(--sans);letter-spacing:.14em;text-transform:uppercase;color:var(--muted);text-align:left;padding:0 0 8px;border-bottom:1px solid var(--ink)}
.rek td{padding:11px 0;border-bottom:1px solid var(--rule-soft)}
.rek td:first-child{font-weight:600}.rek td:nth-child(2){color:var(--muted)}.rek td:last-child{text-align:right}
.rek a{font-weight:600;color:var(--navy);text-decoration:none;border-bottom:1px solid var(--rule)}
.rek a::after{content:" ↓";color:var(--blue)}
.pdf{font-weight:600;color:var(--navy);text-decoration:none;border-bottom:1px solid var(--rule)}
.ptn{display:grid;grid-template-columns:repeat(5,1fr);border-top:1px solid var(--ink);border-left:1px solid var(--rule);margin-top:20px}
.pt{display:flex;flex-direction:column;border-right:1px solid var(--rule);border-bottom:1px solid var(--rule);text-decoration:none}
.pt .lg{height:70px;display:grid;place-items:center;padding:12px}
.pt .lg img{max-height:28px;max-width:100%;width:auto}
.pt .tx{padding:10px 12px 12px;border-top:1px solid var(--rule)}
.pt b{display:block;font-weight:600;font-size:14px}
.pt em{display:block;font-style:normal;font-size:10.5px;font-weight:600;letter-spacing:.14em;text-transform:uppercase;color:var(--muted);margin-top:2px}
a.pt:hover b{text-decoration:underline}
.btn-print{background:#fff;color:var(--navy);border:1px solid var(--rule)}
@media (max-width:1060px){.ptn{grid-template-columns:repeat(3,1fr)}}
@media (max-width:640px){.ptn{grid-template-columns:1fr 1fr}.rek td:nth-child(2),.rek th:nth-child(2){display:none}}
@page{size:A4;margin:12mm}
@media print{
 *{-webkit-print-color-adjust:exact;print-color-adjust:exact}
 html,body{font-size:10.5pt;background:#fff}
 .skip,.bar,.cover .acts,.cta .acts,.toc,.pf,footer{display:none!important}
 .gal img{max-height:58mm;object-fit:cover}
 .sh,.kick,.h2,h3{break-after:avoid}
 .cmp,.ko1,.tl,.kom{break-inside:avoid}
 .page{break-after:page;padding-top:0;min-height:0;border:0}
 .page:last-of-type{break-after:auto}
 .pq details,.area,.pk article,.qb figure,.rek tr,.pt,.cta,.card-k,.case>div,.ko2 tr{break-inside:avoid}
 a{text-decoration:none}
}
@media (prefers-reduced-motion:reduce){html{scroll-behavior:auto}}
'''

TYTULY = ['Okładka','Rynki','Zakres praktyki','NIS2','Pakiety','Klienci','Wiedza i kontakt']
ID = ['okladka','rynki','oferta','nis2','pakiety','klienci','kontakt']

def ph(n):
    return f'''<div class="ph"><img src="assets/logo.png" alt="Rulity Consulting" width="116" height="32"><span class="div"></span><span class="sec">{TYTULY[n-1]}</span><span class="label">Rynek UE dla sprzedawców online</span></div>'''
def pf(n):
    nx = f'<a class="nx" href="#{ID[n]}">{TYTULY[n]} na następnej stronie <i>→</i></a>' if n < STRONY else '<span class="nx">Rulity Consulting sp. z o.o.</span>'
    return f'<div class="pf"><span>Rulity Consulting sp. z o.o. · ul. Chełmońskiego 22/1, 60-756 Poznań · www.rulity.pl</span>{nx}<span class="pg">{n} / {STRONY}</span></div>'

def build():
    ic = lambda n,s=40: ikona(n,S,False,s)
    toc = ''.join(f'<a href="#{ID[j]}"><b>{j+1:02d}</b><span>{t}</span><span>strona {j+1}</span></a>' for j,t in enumerate(TYTULY) if j>0)
    kraje = [(k,n,'eu') for k,n,_ in KRAJE] + [(k,n,'reg') for k,n,_ in KRAJE_REG]
    def rows(lst):
        return ''.join(f'<tr><td><button type="button" data-pick="{k}">'+(flaga(k,S,24,16) or '<span></span>')+f'<b>{n}'+(f'<span class="rg">{REJESTRY[k]}</span>' if k in REJESTRY else '')+'</b>'+
                       ('<span class="st"><span class="dot"></span>EPR i regulamin</span>' if t=='eu' else '<span class="st r"><span class="dot o"></span>Regulamin</span>')+'</button></td></tr>' for k,n,t in lst)
    half = (len(kraje)+1)//2
    ko2 = f'<table class="ko2"><thead><tr><th>Kraj · zakres</th></tr></thead><tbody>{rows(kraje[:half])}</tbody></table><table class="ko2"><thead><tr><th>Kraj · zakres</th></tr></thead><tbody>{rows(kraje[half:])}</tbody></table>'
    areas = ''.join(f'''<div class="area">{ic(o['ikona'])}<div><h3>{o['n']}</h3><p>{o['lead']}</p></div><div class="g">'''+''.join(
        f'<div><h4 class="lab">{g}</h4><ul>'+''.join(f'<li>{x}</li>' for x in it)+'</ul></div>' for g,it in o['grupy'])+'</div></div>' for o in OBSZARY)
    cmp_a = ''.join(f'<li><span>–</span>{a}</li>' for a,_ in PORZADEK)
    cmp_b = ''.join(f'<li><span>✓</span>{b}</li>' for _,b in PORZADEK)
    pk = ''.join(f'''<article{' class="w"' if p.get('wyr') else ''}>{'<span class="plak">Najczęściej wybierany</span>' if p.get('wyr') else '<span class="sp"></span>'}<h3>{p['n']}</h3><p class="a">{p['aud']}</p>
      <p class="r"><span>Odpowiedź merytoryczna</span><b>{p['resp']}</b></p><ul>'''+''.join(f'<li>{c}</li>' for c in p['cechy'])+
      f'''</ul><a class="btn{'' if p.get('wyr') else ' btn-out'}" href="mailto:{MAIL}?subject=Pakiet%20{p['n']}">Zapytaj o pakiet {p['n']}</a></article>''' for p in PAKIETY)
    logos = ''.join(f'<div><img src="assets/klienci/{f}.webp" alt="{a}" loading="lazy"></div>' for f,a in KLIENCI)
    lech = SPRAWY[0]; c0 = CYTATY[0]
    qb = ''.join(f'<figure><blockquote>„{c["t"]}”</blockquote><figcaption>{c["osoba"]} <span>· {c["rola"]}, {c["firma"]}</span></figcaption></figure>' for c in CYTATY[1:3])
    pubs = ''.join(f'<li><div><time datetime="{iso}">{d}</time><span class="c">{cat}</span></div><div><a {OFF}>{t}</a><p>{ex}</p></div></li>' for iso,d,cat,t,ex in PUBLIKACJE)
    pq = ''.join(f'<details><summary><small class="kick">Pytanie</small><span>{q}</span></summary><div><small class="lab">Odpowiedź</small><p>{a}</p></div></details>' for q,a in FAQ)
    rek = ''.join(f'<tr><td>{fi}</td><td>{t}</td><td>{d}</td><td><a href="assets/rekomendacje/{f}" target="_blank" rel="noopener">PDF</a></td></tr>' for fi,d,t,f in REKOMENDACJE)
    tiles = ''.join((f'<a class="pt" href="{h}" target="_blank" rel="noopener">' if h else '<div class="pt">')+
        f'<span class="lg" style="background:{c}"><img src="assets/partnerzy/{lg}" alt="{n}" loading="lazy"></span><span class="tx"><b>{n}</b><em>{k}</em></span>'+('</a>' if h else '</div>') for n,k,lg,c,h,d in PARTNERZY_PEŁNI)
    karty = ''.join(f'<div class="card-k"><span class="ph2" aria-hidden="true">{z["ini"]}</span><div class="nm"><b>{z["n"]}</b><span>{z["r"]}, Rulity Consulting sp. z o.o. – {z["o"]}</span></div><div class="c"><a href="mailto:{z["email"]}">{z["email"]}</a></div>'+
        (('<div class="c">'+'<br>'.join(f'<a href="{tel_href(t)}">{t}</a>' for t in z['tel'])+'</div>') if z['tel'] else '')+'</div>' for z in ZESPOL)

    return f'''<!DOCTYPE html>
<html lang="pl">
<head>
{head('Rulity Consulting – kancelaria prawna dla e-commerce','b-editorial','#ffffff',S)}
<style>
{font_css(S)}
{CSS}
</style>
</head>
<body>
{SKIP}
<header class="bar" data-header><div class="in">
  <a class="logo" {OFF}><img src="assets/logo.png" alt="Rulity Consulting" width="138" height="38"></a>
  <button class="menu-btn" type="button" data-menu aria-expanded="false">Menu</button>
  <nav aria-label="Menu główne" data-spy><a href="#rynki"><b>01</b>Rynki</a><a href="#oferta"><b>02</b>Oferta</a><a href="#nis2"><b>03</b>NIS2</a><a href="#pakiety"><b>04</b>Pakiety</a><a href="#klienci"><b>05</b>Klienci</a><a href="#kontakt"><b>06</b>Kontakt</a></nav>
  <a class="btn" href="{CAL}" target="_blank" rel="noopener">Umów konsultację</a>
</div></header>

<main id="tresc">
<section class="page" id="okladka">
  {ph(1)}
  <div class="cover">
    <div>
      <p class="kick">Rulity Consulting · kancelaria prawna dla e-commerce</p>
      <h1 class="h1">Sprzedaż w Unii Europejskiej bez blokad formalnych</h1>
      <p class="lead">Kancelaria prawna dla e-commerce z Poznania. Rejestrujemy EPR w 27 krajach UE, przygotowujemy regulaminy sklepów na 30 rynków i chronimy marki na Amazonie, Allegro, Kauflandzie i eMAG.</p>
      <div class="acts"><a class="btn" href="{CAL}" target="_blank" rel="noopener">Wybierz termin w kalendarzu</a><a class="btn btn-out" href="#pakiety">Pakiety współpracy</a><button class="btn btn-print" type="button" data-print>Pobierz raport (PDF)</button></div>
    </div>
    <div>
      <div class="gal"><div><img src="assets/foto/mapa-europy.webp" alt="Biurko z mapą Europy" width="1280" height="720"></div><div><img src="assets/foto/pakowanie.webp" alt="Stanowisko pakowania zamówień" width="1280" height="720"></div></div>
      <p class="gal-cap"><b>Ekspansja i sprzedaż online</b><span>Rulity Consulting, Poznań</span></p>
    </div>
  </div>
  <div class="kpis">
    <div><p class="v">27<small> z 27</small></p><p>państw UE – rejestracje i raportowanie EPR</p></div>
    <div><p class="v">30</p><p>rynków – regulaminy sklepów zgodne z lokalnym prawem</p></div>
    <div><p class="v">24<small> h</small></p><p>odpowiedź merytoryczna w pakiecie PRO</p></div>
  </div>
  <nav class="toc" aria-label="Spis treści">{toc}</nav>
  {pf(1)}
</section>

<section class="page" id="rynki">
  {ph(2)}
  <p class="kick">Rynki</p><h2 class="h2">30 rynków: rejestracje EPR i regulaminy sklepów</h2>
  <p class="lead">Proszę wskazać kraj na mapie albo w tabeli. W państwach UE prowadzimy rejestracje EPR i przygotowujemy regulaminy; w Norwegii, Ukrainie i Wielkiej Brytanii – regulaminy sklepów.</p>
  <div data-map="niemcy">
    <div class="atlas" style="margin-top:28px">
      <div>{mapa()}<div class="mlegend"><span><i style="background:#1e3142"></i>Wybrany kraj</span><span><i style="background:#d8dce1"></i>Kraje UE</span><span><i style="background:rgba(30,49,66,.32)"></i>Regulamin (NO, UA, GB)</span></div></div>
      <div class="ko1" aria-live="polite">
        <div class="h"><img data-map-flag data-base="assets/ds/official/flagi/rulity-official-flaga-{{id}}.svg" src="assets/ds/official/flagi/rulity-official-flaga-niemcy.svg" alt="" width="36" height="24"><b data-map-name>Niemcy</b></div>
        <table><tr><td>Kod</td><td data-map-iso>DE</td></tr><tr><td>Zakres</td><td><ul data-map-status style="list-style:none"></ul></td></tr><tr data-reg-row><td>Rejestr</td><td data-map-reg>LUCID (ZSVR)</td></tr></table>
      </div>
    </div>
    <p class="legend"><span><span class="dot"></span>EPR i regulamin</span><span style="color:var(--muted);font-style:italic"><span class="dot o"></span>Regulamin</span></p>
    <div class="ko2wrap">{ko2}</div>
  </div>
  {pf(2)}
</section>

<section class="page" id="oferta">
  {ph(3)}
  <p class="kick">Zakres praktyki</p><h2 class="h2">Trzy obszary, jeden partner prawny</h2>
  <p class="lead">Od regulaminu pierwszego sklepu po ekspansję na kilkanaście rynków.</p>
  <div class="sh"><span class="no">1</span><h3>Obszary</h3></div>
  <div class="areas">{areas}</div>
  <div class="sh"><span class="no">2</span><h3>Czym różni się współpraca z Rulity</h3></div>
  <div class="cmp"><div class="a"><h4>Zwykle</h4><ul>{cmp_a}</ul></div><div class="b"><h4>Z Rulity</h4><ul>{cmp_b}</ul></div></div>
  {pf(3)}
</section>

<section class="page" id="nis2">
  {ph(4)}
  <p class="kick">NIS2 · UKSC</p><h2 class="h2">Cyberbezpieczeństwo: nowe obowiązki od 3 kwietnia 2026 r.</h2>
  <p class="lead">Znowelizowana ustawa o krajowym systemie cyberbezpieczeństwa wdraża dyrektywę NIS2. Obejmuje podmioty kluczowe i ważne oraz firmy, które z nimi współpracują.</p>
  <div class="nis">
    <div>
      <div class="sh"><span class="no">1</span><h3>Terminy zgłoszenia incydentu</h3></div>
      <div class="tl">
        <div><span class="d">0 h</span><span class="c"></span><p>Wykrycie incydentu</p></div>
        <div><span class="d">24 h</span><span class="c"></span><p>Wczesne ostrzeżenie</p></div>
        <div><span class="d">72 h</span><span class="c"></span><p>Pełne zgłoszenie</p></div>
        <div><span class="d">1 mies.</span><span class="c"></span><p>Raport końcowy</p></div>
      </div>
      <div class="kom"><span class="lt">{ic('uwaga',20)}UWAGA</span><p>Kierownictwo odpowiada osobiście za brak wdrożenia wymogów – kara może wynieść do 300% wynagrodzenia.</p></div>
      <div class="sh"><span class="no">2</span><h3>Jak pracujemy</h3></div>
      <div class="case c3">
        <div><span class="n">01</span><div><b>Analiza luk</b><p>Audyt zgodności i stanu zabezpieczeń</p></div></div>
        <div><span class="n">02</span><div><b>Wdrożenia</b><p>Ochrona infrastruktury dopasowana do skali</p></div></div>
        <div><span class="n">03</span><div><b>Nadzór SOC</b><p>Całodobowe wykrywanie zagrożeń</p></div></div>
      </div>
    </div>
    <aside>
      <div class="sh" style="margin-top:40px"><span class="no">3</span><h3>Progi i sankcje</h3></div>
      <table class="tab"><thead><tr><th>Podmiot</th><th>Kara maks.</th></tr></thead><tbody>
        <tr><td><b style="font-weight:600">Kluczowy</b><br><span style="color:var(--muted);font-size:14px">ponad 250 pracowników, przychody ponad 50 mln EUR</span></td><td class="v">10 mln € / 2%</td></tr>
        <tr><td><b style="font-weight:600">Ważny</b><br><span style="color:var(--muted);font-size:14px">co najmniej 50 pracowników, przychody ponad 10 mln EUR</span></td><td class="v">7 mln € / 1,4%</td></tr></tbody></table>
      <p class="note">Procent rocznych przychodów z poprzedniego roku. Organ nadzorczy stosuje wartość wyższą. Materiał informacyjny, nie stanowi porady prawnej.</p>
      <div class="box"><p class="k">KONSULTACJA</p><h4>Sprawdźmy, czy NIS2 dotyczy Państwa firmy</h4><p>Wskażemy, czy organizacja przekracza progi i co trzeba wdrożyć.</p></div>
    </aside>
  </div>
  {pf(4)}
</section>

<section class="page" id="pakiety">
  {ph(5)}
  <p class="kick">Pakiety współpracy</p><h2 class="h2">Stała obsługa dopasowana do skali firmy</h2>
  <p class="lead" style="margin-bottom:32px">Zakres zależy od przychodów i liczby rynków. Cenę ustalamy po krótkiej rozmowie i pozostaje ona stała.</p>
  <div class="pk">{pk}</div>
  <p class="note">Koszty upoważnionych przedstawicieli oraz opłaty zależne od ilości opakowań rozliczane są odrębnie.</p>
  {pf(5)}
</section>

<section class="page" id="klienci">
  {ph(6)}
  <p class="kick">Klienci</p><h2 class="h2">Zaufały nam marki z handlu, sportu i produkcji</h2>
  <div class="logos">{logos}</div>
  <figure class="qa"><blockquote>„{c0['t']}”</blockquote><figcaption class="who"><span class="av">WM</span><div><b>{c0['osoba']}</b><span>{c0['rola']}, {c0['firma']} · {c0['miejsce']} · {pdf_link(c0['firma'],'pdf','PDF')}</span></div></figcaption></figure>
  <div class="sh"><span class="no">1</span><h3>Studium przypadku: {lech['klient']}</h3></div>
  <div class="case">
    <div><span class="n">01</span><div><b>Sytuacja</b><p>{lech['stan']}</p></div></div>
    <div><span class="n">02</span><div><b>Działania</b><p>{lech['dzialania']}</p></div></div>
    <div class="box"><p class="k">REZULTAT</p><h4>{lech['wynik']}</h4><p>Opis na podstawie pisemnej rekomendacji z {lech['data']} r. {pdf_link(lech['klient'],'pdf','PDF')}</p></div>
  </div>
  <div class="qb">{qb}</div>
  <div class="sh"><span class="no">2</span><h3>Rekomendacje na piśmie</h3></div>
  <table class="rek"><thead><tr><th>Klient</th><th>Zakres</th><th>Data</th><th></th></tr></thead><tbody>{rek}</tbody></table>
  {pf(6)}
</section>

<section class="page" id="kontakt">
  {ph(7)}
  <div class="two">
    <div><p class="kick">Publikacje</p><h2 class="h2">Z ostatnich publikacji</h2><ul class="pubs">{pubs}</ul></div>
    <div class="pq"><p class="kick">Pytania i odpowiedzi</p><h2 class="h2">O co pytają Klienci</h2>{pq}</div>
  </div>
  <div class="two eco" style="margin-top:44px">
    <div><p class="kick">Rulity Finance</p><h3 class="serif" style="font-size:24px;margin:10px 0 8px;font-weight:600">Księgowość dla e-commerce</h3><p style="color:var(--muted)">Pełna księgowość i KPiR, VAT w 27 krajach UE z procedurami OSS i IOSS, CIT estoński, integracje z marketplace i rozliczenia Amazon FBA.</p></div>
    <div><p class="lab" style="margin-bottom:10px">Ekosystem</p><p style="color:var(--muted)">Kancelaria współpracuje z dostawcami oprogramowania, logistyki i finansowania dla e-commerce.</p></div>
  </div>
  <p class="lab" style="margin-top:28px">Partnerzy kancelarii</p>
  <div class="ptn">{tiles}</div>
  <div class="cta">
    <div><p class="k">NASTĘPNY KROK</p><h2>Zapraszamy na bezpłatną konsultację</h2>
      <div class="s3"><div><b>1</b>Poznajemy model sprzedaży i rynki</div><div><b>2</b>Wskazujemy obowiązki i priorytety</div><div><b>3</b>Przedstawiamy zakres i wycenę</div></div>
      <div class="acts"><a class="btn" href="{CAL}" target="_blank" rel="noopener">Wybierz termin w kalendarzu</a><a class="btn btn-white" href="mailto:{MAIL}?subject=Bezp%C5%82atna%20konsultacja">Zostaw kontakt</a></div></div>
    <div class="qr"><div><img src="assets/ds/qr-kalendarz-official.svg" alt="Kod QR do kalendarza konsultacji"></div>Zeskanuj, aby umówić spotkanie</div>
  </div>
  {karty}
  {pf(7)}
</section>
</main>
<footer><p>{REJESTR}</p><p style="margin-top:6px"><a {OFF}>Polityka prywatności</a> · <a {OFF}>Regulamin</a></p></footer>
<script>
{JS_MENU}
{JS_MAP}
{JS_SPY}
{JS_PRINT}
</script>
</body>
</html>'''
