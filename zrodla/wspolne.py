"""Wspólne dane, zasoby i skrypty dla czterech wariantów strony głównej.
Uruchomienie: python3 zrodla/build.py (z katalogu repozytorium)."""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# ---------- dane spółki ----------
CAL = 'https://calendly.com/d/d3sf-pzw-vzc/konsultacja-brand-protection'
MAIL = 'biuro@rulity.pl'
REJESTR = ('Rulity Consulting sp. z o.o. · ul. Chełmońskiego 22/1, 60-756 Poznań · KRS 0000893846 · '
           'NIP 7812019625 · REGON 388644521 · Sąd Rejonowy Poznań-Nowe Miasto i Wilda w Poznaniu, '
           'VIII Wydział Gospodarczy KRS · kapitał zakładowy 5 000 zł · www.rulity.pl')
OFF = 'aria-disabled="true" title="Podstrona w przygotowaniu"'   # nieaktywny odnośnik

# ---------- treści ----------
OBSZARY = [
 dict(n='Obsługa prawna e‑commerce', ikona='e-commerce',
      lead='Umowy, regulaminy, ochrona marki i reakcja na nieuczciwą konkurencję – wszystko, czego potrzebuje sklep internetowy i sprzedawca na marketplace.',
      grupy=[('Marketplace i sprzedaż online',['Doradztwo przy sprzedaży na Amazonie, Allegro i eBay','Regulaminy i dokumenty dla marketplace','Spory o usunięte oferty, blokady kont i opinie','Postępowania przed UOKiK']),
             ('Marka i własność intelektualna',['Badanie zdolności rejestrowej znaków i wzorów','Rejestracja znaków towarowych i wzorów, także w EUIPO','Audyt i zabezpieczenie własności intelektualnej','Spory o naruszenie znaku i nieuczciwą konkurencję'])]),
 dict(n='Doradztwo cross-border', ikona='rynki-ue',
      lead='Wejście na rynki zagraniczne bez blokad sprzedaży: EPR, dokumentacja produktowa, spółki w Niemczech, dystrybucja i import.',
      grupy=[('Rozwój na rynkach UE',['Rejestracje i deklaracje w systemach recyklingowych','Rejestracja spółek w Niemczech i Austrii','Zakładanie zagranicznych kont bankowych','Rejestracja i rozliczenia VAT: DE, CZ, FR, ES, IT, UK']),
             ('Import towarów',['Weryfikacja dostawców z Chin i innych krajów','Etykiety, instrukcje i deklaracje zgodności','Certyfikacja produktów pod normy UE','Kody celne i odprawy, także po decyzji odmownej'])]),
 dict(n='Obsługa biznesu', ikona='firma',
      lead='Fundamenty firmy: umowy, prawo spółek, doradztwo podatkowe i windykacja należności B2B.',
      grupy=[('Umowy i prawo spółek',['Umowy handlowe, dystrybucyjne, NDA, zakaz konkurencji','Rejestracja i bieżąca obsługa korporacyjna spółek','Przekształcenia, połączenia, due diligence','Spory gospodarcze i windykacja wierzytelności']),
             ('Doradztwo podatkowe',['Optymalizacja podatkowa firm e-commerce','Planowanie podatkowe w transakcjach międzynarodowych','VAT w transakcjach unijnych i imporcie'])]),
]
PAKIETY = [
 dict(n='START', aud='przychody 1–5 mln zł', resp='do 72 h',
      cechy=['Rejestracje EPR – do 5 rynków UE','Monitoring prawny – do 5 rynków UE','Compliance i obsługa prawna – 5 rynków UE','Konsultacje prawne (fair use)','Dokumentacja sprzedażowa – Polska','Windykacja należności']),
 dict(n='CORE', aud='przychody 5–20 mln zł', resp='do 48 h', wyr=True,
      cechy=['Dedykowany opiekun klienta','Rejestracje EPR – do 10 rynków UE','Monitoring prawny – cała UE','Compliance i obsługa prawna – 10 rynków UE','Konsultacje prawne (fair use)','Dokumentacja sprzedażowa – do 5 rynków UE','Windykacja należności','Ochrona marki na marketplace']),
 dict(n='PRO', aud='przychody powyżej 20 mln zł', resp='do 24 h',
      cechy=['Dedykowany opiekun klienta','Rejestracje EPR – cała UE','Monitoring prawny – cała UE','Compliance i obsługa prawna – cała UE','Konsultacje prawne – bez limitu','Dokumentacja sprzedażowa – wszystkie kanały','Windykacja należności','Ochrona marki na marketplace','Comiesięczne spotkanie z zarządem']),
]
# tabela zakresu: (grupa, usługa, opis, START, CORE, PRO); None = brak
TABELA = [
 ('We wszystkich pakietach','Rejestracje EPR','Rejestracja numerów, bieżące raportowanie, upoważniony przedstawiciel tam, gdzie wymagają tego przepisy, weryfikacja oznakowania opakowań.','5 rynków UE','10 rynków UE','cała UE'),
 ('We wszystkich pakietach','Monitoring prawny e-commerce','Informujemy o zmianach przepisów na Państwa rynkach i wdrażamy je w sklepie i dokumentach.','5 rynków UE','cała UE','cała UE'),
 ('We wszystkich pakietach','Compliance i obsługa prawna','Weryfikacja etykiet i instrukcji, audyt opakowań pod kątem PPWR, weryfikacja umów B2B i umów zlecenia.','5 rynków UE','10 rynków UE','cała UE'),
 ('We wszystkich pakietach','Konsultacje prawne','Konsultacje telefoniczne i mailowe w każdym temacie.','fair use','fair use','bez limitu'),
 ('We wszystkich pakietach','Dokumentacja sprzedażowa','Regulaminy sklepu, polityki prywatności i regulaminy marketplace.','Polska','do 5 rynków UE','wszystkie kanały'),
 ('We wszystkich pakietach','Windykacja należności','Polubowne i sądowe odzyskiwanie należności B2B.','w cenie','w cenie','w cenie'),
 ('W pakietach CORE i PRO','Dedykowany opiekun klienta','Stała osoba z kancelarii, która zna Państwa firmę i prowadzi wszystkie jej sprawy.',None,'w cenie','w cenie'),
 ('W pakietach CORE i PRO','Ochrona marki na marketplace','Usuwanie podpiętych ofert konkurencji, monitoring naruszeń, zgłoszenia znaków towarowych.',None,'w cenie','w cenie'),
 ('Wyłącznie w pakiecie PRO','Comiesięczne spotkanie z zarządem','Planowane ekspansje, ryzyka prawne i nadchodzące zmiany przepisów.',None,None,'w cenie'),
]
KROKI = [('Bezpłatna konsultacja','Poznajemy model sprzedaży, rynki i kanały Państwa firmy. Wskazujemy ryzyka i priorytety.'),
         ('Analiza i plan','Sprawdzamy dokumenty, rejestracje i oferty. Przedstawiamy listę działań z terminami i wyceną.'),
         ('Wdrożenie','Rejestrujemy, przygotowujemy dokumenty i zgłaszamy naruszenia. Kontakt zapewnia jeden opiekun.'),
         ('Stała opieka','Monitorujemy zmiany przepisów na Państwa rynkach i aktualizujemy dokumenty z wyprzedzeniem.')]
SYTUACJE = [('marketplace','Zablokowane konto na marketplace','Platforma wstrzymuje sprzedaż, a wsparcie odpowiada szablonami. Przygotowujemy odwołanie i dokumenty, których platforma oczekuje.'),
            ('wyszukiwanie','Konkurencja podpina się pod oferty','Ktoś używa Państwa kodów EAN, zdjęć i opisów albo przejmuje buybox. Dokumentujemy naruszenia i zgłaszamy je.'),
            ('recykling','Brak numeru EPR blokuje sprzedaż','Marketplace wymaga rejestracji opakowań, elektroniki lub baterii w każdym kraju. Rejestrujemy i raportujemy w Państwa imieniu.'),
            ('przepisy','Regulamin niezgodny z lokalnym prawem','W Niemczech błędy kończą się płatnym upomnieniem (Abmahnung), w Polsce karą UOKiK. Piszemy dokumenty pod konkretny rynek.'),
            ('ochrona-marki','Podróbki marki w sieci','Nielegalne kopie psują reputację i odbierają sprzedaż. Usuwamy oferty i zabezpieczamy znak towarowy.'),
            ('faktura','Kontrahent nie płaci faktur','Wezwanie, nakaz zapłaty, egzekucja. Odzyskujemy należności B2B polubownie, a gdy trzeba – w sądzie.')]
PORZADEK = [('Opinia prawna na dwanaście stron, z której nic nie wynika','Rekomendacja w trzech punktach i jasny następny krok'),
            ('Osobny prawnik od regulaminu, osobna firma od EPR, osobny doradca od ekspansji','Jeden zespół i jeden opiekun od prawa, EPR i wejścia na nowy rynek'),
            ('Faktura z niespodzianką po każdej rozmowie','Stała cena pakietu znana z góry'),
            ('Każdorazowe tłumaczenie, jak działa marketplace','Znajomość praktyki Amazona, Allegro, Kauflandu, eMAG i Temu'),
            ('Termin raportu EPR mija, bo nikt go nie pilnował','Pilnujemy terminów rejestracji i raportów w każdym kraju')]
CYTATY = [
 dict(firma='KKS Lech Poznań S.A.', osoba='Włodzimierz Mocydlarz', rola='Kierownik Handlowy', miejsce='Poznań, 17.02.2026 r.',
      t='Kancelaria wykazała się wysokim poziomem merytorycznym, bardzo dobrą znajomością praktyki działania platform marketplace oraz należytą starannością w prowadzeniu powierzonych spraw.'),
 dict(firma='Pompujemy sp. z o.o.', osoba='Paweł Schmidt', rola='Prezes Zarządu', miejsce='Wielka Wieś, 30.06.2025 r.',
      t='Dzięki tej współpracy mam poczucie, że możemy skupić się na rozwoju firmy, wiedząc, że ważne sprawy są w dobrych rękach.'),
 dict(firma='Atmos sp. z o.o.', osoba='Patryk Rau', rola='Prezes Zarządu', miejsce='Wysogotowo, 01.07.2025 r.',
      t='Pracują sprawnie, są dostępni wtedy, kiedy trzeba, i nie komplikują spraw bardziej, niż to konieczne – co w przypadku usług prawnych naprawdę robi różnicę.'),
 dict(firma='Lewer Maciej Lewandowski', osoba='Maciej Lewandowski', rola='Właściciel', miejsce='Łochowo, 15.04.2025 r.',
      t='Każda konsultacja była merytoryczna, rzetelna i ukierunkowana na znalezienie najlepszego rozwiązania.'),
]
SPRAWY = [
 dict(klient='KKS Lech Poznań S.A.', data='17.02.2026', temat='Ochrona własności intelektualnej', ikona='ochrona-marki',
      stan='Na platformach e-commerce pojawiały się oferty naruszające prawa do oznaczeń Klubu. Naruszenia wykryliśmy sami w ramach monitoringu.',
      dzialania='Analiza ofert pod kątem prawa własności przemysłowej i nieuczciwej konkurencji, zgłoszenia do usunięcia na platformach marketplace.',
      wynik='Ograniczenie skali nieuprawnionego obrotu produktami naruszającymi prawa Klubu.'),
 dict(klient='Black Tree Jarosław Dziedzic', data='25.04.2025', temat='Znak towarowy i dofinansowanie', ikona='znak-towarowy',
      stan='Firma chciała zastrzec znak towarowy i pozyskać dofinansowanie, bez samodzielnego przechodzenia przez formalności.',
      dzialania='Zgłoszenie znaku towarowego i formalności związane z dofinansowaniem, z regularnym raportowaniem postępów.',
      wynik='Wszystkie formalności przeszły płynnie i bez obciążania Klienta.'),
 dict(klient='VOKO-SMILE Marta Smolarczyk', data='28.10.2025', temat='Ochrona ofert na Allegro', ikona='marketplace',
      stan='Konkurencja podpinała się pod oferty firmy na Allegro, a firma nie miała jeszcze narzędzi do ochrony swoich ofert.',
      dzialania='Założenie konta w programie WOP (Allegro) i odpięcie nieuprawnionych ofert konkurencji.',
      wynik='Skuteczne odpięcie ofert konkurencji i ochrona ofert na Allegro.'),
]
PUBLIKACJE = [
 ('2026-12-07','07.12.2026','Windykacja','Windykacja należności B2B – jak odzyskać pieniądze od kontrahenta?','Wezwanie do zapłaty, odsetki i postępowanie sądowe: kolejne kroki, gdy kontrahent nie płaci faktury.'),
 ('2026-12-01','01.12.2026','Znaki towarowe','Jak zarejestrować markę w Polsce i UE przed ekspansją e-commerce?','Weryfikacja dostępności nazwy i logo, procedura zgłoszenia oraz ochrona marki na Amazonie i Allegro.'),
 ('2026-11-23','23.11.2026','Bezpieczeństwo produktów','GPSR w sklepie internetowym – jakie obowiązki ma sprzedawca i importer?','Wymagania rozporządzenia GPSR, oznakowanie produktów i konsekwencje naruszeń.'),
 ('2026-11-16','16.11.2026','Ochrona marki','Nieuczciwe wykorzystanie kodu EAN na Allegro – jak chronić własne oferty?','Kiedy użycie cudzego kodu EAN jest naruszeniem i jak skutecznie zgłosić błędne oferty.'),
 ('2026-11-09','09.11.2026','Ekspansja','Spółka UG czy GmbH w Niemczech – co wybrać przy ekspansji e-commerce?','Koszty założenia, wymagany kapitał i procedura rejestracji spółki w Niemczech.'),
]
FAQ = [
 ('Czy pierwsza konsultacja jest płatna?','Nie. Pierwsza rozmowa jest bezpłatna. Poznajemy model sprzedaży, rynki i kanały Państwa firmy, wskazujemy obowiązki, które jej dotyczą, i proponujemy zakres współpracy z wyceną.'),
 ('Sprzedajemy wyłącznie przez marketplace. Czy potrzebujemy rejestracji EPR?','Najczęściej tak. Obowiązek zależy od kraju i kategorii produktów – opakowań, elektroniki, baterii czy tekstyliów. Platformy takie jak Amazon czy eBay coraz częściej same weryfikują numery rejestrowe i blokują oferty bez nich.'),
 ('Jak wygląda wejście na rynek niemiecki lub austriacki?','Pomagamy w rejestracji spółki i założeniu konta bankowego, w rejestracjach w systemach recyklingowych oraz w rejestracji i rozliczeniach VAT. Przygotowujemy też regulamin i dokumenty zgodne z lokalnym prawem konsumenckim.'),
 ('Czym różnią się pakiety START, CORE i PRO?','Liczbą rynków, czasem odpowiedzi i dodatkami. START obejmuje do 5 rynków UE i odpowiedź do 72 godzin, CORE – do 10 rynków, dedykowanego opiekuna i ochronę marki na marketplace, a PRO – całą UE, odpowiedź do 24 godzin i comiesięczne spotkania z zarządem.'),
 ('Czy kancelaria wspiera import towarów spoza UE?','Tak. Weryfikujemy dostawców, przygotowujemy umowy, sprawdzamy etykiety, instrukcje i deklaracje zgodności, wspieramy certyfikację produktów pod normy UE oraz odprawy celne, także po decyzji odmownej.'),
 ('Czy prowadzą Państwo także księgowość?','Tak, przez Rulity Finance – biuro księgowe dla e-commerce w ekosystemie Rulity. Obsługuje rozliczenia VAT i VAT OSS, CIT estoński oraz integracje z marketplace.'),
]
PARTNERZY = [('Marketplace','Allegro, Commerion, Pryzmat Media, Smartbuyers'),('EPR','ElektroEko, Packaging Compliance, PartsLife'),
             ('Fulfillment','Labran Logistics'),('Księgowość','Taxology, Manay CPA USA'),('Software','Sellasist, Berryboo.ai'),
             ('Fiskalizacja','eParagony, Paragony.pl'),('Marketing','Clickleaders, Pricing Academy')]
KLIENCI = [('lech-pozna','KKS Lech Poznań'),('sodastream','SodaStream'),('wojas','Wojas'),('deltologic','Deltologic'),('kussner','Küssner'),
           ('konsmetal','Konsmetal'),('jurga','Jurga'),('khortytsa','Khortytsa'),('max4','Max4'),('hardy','Hardy'),('kaem','Kaem'),
           ('nesstra','Nesstra'),('scley','Scley'),('toys4boys','Toys4Boys'),('mrcleaner','Mr Cleaner'),('zakazanydlugopis','Zakazany Długopis')]
# 27 państw UE + 3 rynki z regulaminem (slug mapy, nazwa, ISO, flaga w DS)
KRAJE = [('austria','Austria','AT'),('belgia','Belgia','BE'),('bulgaria','Bułgaria','BG'),('chorwacja','Chorwacja','HR'),('cypr','Cypr','CY'),
 ('czechy','Czechy','CZ'),('dania','Dania','DK'),('estonia','Estonia','EE'),('finlandia','Finlandia','FI'),('francja','Francja','FR'),
 ('grecja','Grecja','GR'),('hiszpania','Hiszpania','ES'),('holandia','Holandia','NL'),('irlandia','Irlandia','IE'),('litwa','Litwa','LT'),
 ('luksemburg','Luksemburg','LU'),('lotwa','Łotwa','LV'),('malta','Malta','MT'),('niemcy','Niemcy','DE'),('polska','Polska','PL'),
 ('portugalia','Portugalia','PT'),('rumunia','Rumunia','RO'),('slowacja','Słowacja','SK'),('slowenia','Słowenia','SI'),('szwecja','Szwecja','SE'),
 ('wegry','Węgry','HU'),('wlochy','Włochy','IT')]
KRAJE_REG = [('norwegia','Norwegia','NO'),('ukraina','Ukraina','UA'),('wielka-brytania','Wielka Brytania','GB')]
FLAGI = {k for k,_,_ in KRAJE} | {'norwegia','wielka-brytania'}   # Ukraina nie ma flagi w design systemie

# ---------- zasoby ----------
def ikona(nazwa, styl, bialy=False, rozmiar=48, alt=''):
    d = 'bialy' if bialy else 'kolor'
    f = f'rulity-{styl}-{nazwa}' + ('-bialy' if bialy else '')
    return f'<img class="ico" src="assets/ds/{styl}/ikony/{d}/{f}.svg" width="{rozmiar}" height="{rozmiar}" alt="{alt}" loading="lazy">'
def flaga(slug, styl, w=None, h=None, alt=''):
    if slug not in FLAGI: return ''
    if styl == 'modern': w = w or 32; h = h or w
    else: w = w or 24; h = h or round(w*2/3)
    return f'<img class="flag" src="assets/ds/{styl}/flagi/rulity-{styl}-flaga-{slug}.svg" width="{w}" height="{h}" alt="{alt}" loading="lazy">'

def font_css(styl):
    if styl == 'modern':
        return '\n'.join(f'@font-face{{font-family:"Archivo";src:url(assets/ds/modern/fonts/Archivo-{n}.woff2) format("woff2");font-weight:{w};font-style:normal;font-display:swap}}'
                         for n,w in [('Regular',400),('Medium',500),('SemiBold',600),('Bold',700)])
    out = [f'@font-face{{font-family:"IBM Plex Sans";src:url(assets/ds/official/fonts/IBMPlexSans-{n}.woff2) format("woff2");font-weight:{w};font-style:{s};font-display:swap}}'
           for n,w,s in [('Regular',400,'normal'),('Italic',400,'italic'),('Medium',500,'normal'),('SemiBold',600,'normal')]]
    out += [f'@font-face{{font-family:"Source Serif 4";src:url(assets/ds/official/fonts/SourceSerif4-{n}.woff2) format("woff2");font-weight:{w};font-style:normal;font-display:swap}}'
            for n,w in [('Medium',500),('SemiBold',600)]]
    return '\n'.join(out)

LD = {"@context":"https://schema.org","@type":"LegalService","name":"Rulity Consulting sp. z o.o.","url":"https://rulityconsulting.pl",
      "email":MAIL,"telephone":"+48 573 569 071","taxID":"7812019625",
      "address":{"@type":"PostalAddress","streetAddress":"ul. Chełmońskiego 22/1","postalCode":"60-756","addressLocality":"Poznań","addressCountry":"PL"},
      "areaServed":"Unia Europejska","sameAs":["https://pl.linkedin.com/company/rulity-consulting","https://www.facebook.com/p/Rulity-Consulting-100064927627421/"]}
def head(tytul, wariant, kolor, styl):
    return f'''<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{tytul}</title>
<meta name="description" content="Rulity Consulting sp. z o.o. z Poznania: obsługa prawna e-commerce, doradztwo cross-border, rejestracje EPR w 27 krajach UE i wdrożenie wymogów NIS2.">
<meta name="theme-color" content="{kolor}">
<meta property="og:type" content="website"><meta property="og:locale" content="pl_PL">
<meta property="og:title" content="Rulity Consulting – kancelaria prawna dla e-commerce">
<meta property="og:description" content="Rejestracje EPR w 27 krajach UE, regulaminy sklepów na 30 rynków, ochrona marki na marketplace i wdrożenie NIS2.">
<meta property="og:image" content="assets/podglad/{wariant}.webp">
<link rel="icon" href="assets/sygnet.svg">
<link rel="preload" href="assets/ds/{styl}/fonts/{'Archivo-Bold' if styl=='modern' else 'SourceSerif4-SemiBold'}.woff2" as="font" type="font/woff2" crossorigin>
<script type="application/ld+json">{json.dumps(LD, ensure_ascii=False)}</script>'''

# ---------- mapa Europy ----------
_MAP = json.load(open(os.path.join(ROOT,'zrodla','europe-map.json')))
_ISO = {k:i for k,_,i in KRAJE+KRAJE_REG}
_REG = {k for k,_,_ in KRAJE_REG}
def _REJ(): return globals().get('REJESTRY',{})
def mapa(etykieta='Mapa Europy: państwa, w których prowadzimy rejestracje EPR i przygotowujemy regulaminy sklepów'):
    out=[f'<svg class="eumap" viewBox="60 100 1000 900" role="group" aria-label="{etykieta}">']; dots=[]
    for m in _MAP:
        tr=f'translate({m["tx"]},{m["ty"]})'
        k='eu' if m['eu'] else ('reg' if m['id'] in _REG else None)
        if k:
            lab=m['name']+(': rejestracja EPR i regulamin sklepu' if k=='eu' else ': regulamin sklepu')
            out.append(f'<path class="m-{k}" data-id="{m["id"]}" data-n="{m["name"]}" data-iso="{_ISO[m["id"]]}" data-k="{k}" data-reg="{_REJ().get(m["id"],"")}" tabindex="0" aria-label="{lab}" d="{m["d"]}" transform="{tr}"/>')
            if m['id'] in ('malta','cypr','luksemburg'):
                dots.append(f'<circle class="m-dot" data-id="{m["id"]}" data-n="{m["name"]}" data-iso="{_ISO[m["id"]]}" data-k="{k}" cx="{m["cx"]+m["tx"]}" cy="{m["cy"]+m["ty"]}" r="9" aria-hidden="true"/>')
        else:
            out.append(f'<path class="m-x" aria-hidden="true" d="{m["d"]}" transform="{tr}"/>')
    return '\n'.join(out+dots+['</svg>'])

# ---------- skrypty ----------
JS_MENU = '''(function(){var h=document.querySelector('[data-header]'),b=h&&h.querySelector('[data-menu]');if(!b)return;
b.addEventListener('click',function(){var o=h.classList.toggle('open');b.setAttribute('aria-expanded',o);b.textContent=o?'Zamknij':'Menu';});})();'''
JS_MAP = '''(function(){document.querySelectorAll('[data-map]').forEach(function(box){
 var items=[].slice.call(box.querySelectorAll('.eumap [data-n]')),nm=box.querySelector('[data-map-name]'),iso=box.querySelector('[data-map-iso]'),st=box.querySelector('[data-map-status]'),fl=box.querySelector('[data-map-flag]');
 function show(id){var p=items.filter(function(x){return x.dataset.id===id})[0];if(!p)return;var k=p.dataset.k;
  items.forEach(function(x){x.classList.toggle('on',x.dataset.id===id)});
  if(nm)nm.textContent=p.dataset.n;var rg=box.querySelector('[data-map-reg]');if(rg){rg.textContent=p.dataset.reg||'—';var rr=rg.closest('[data-reg-row]');if(rr)rr.hidden=!p.dataset.reg;}if(iso)iso.textContent=p.dataset.iso;
  if(fl){var src=fl.dataset.base&&id!=='ukraina'?fl.dataset.base.replace('{id}',id):'';fl.hidden=!src;if(src)fl.src=src;}
  if(st)st.innerHTML=k==='eu'?'<li>Rejestracja i raportowanie EPR</li><li>Regulamin sklepu zgodny z lokalnym prawem</li><li>Upoważniony przedstawiciel, gdy wymagają tego przepisy</li>':'<li>Regulamin sklepu zgodny z lokalnym prawem</li><li>Kraj spoza UE – EPR według odrębnych przepisów</li>';
  box.dispatchEvent(new CustomEvent('mapselect',{detail:{id:id}}));}
 items.forEach(function(p){var f=function(){show(p.dataset.id)};p.addEventListener('mouseenter',f);p.addEventListener('focus',f);p.addEventListener('click',f);});
 box.querySelectorAll('[data-pick]').forEach(function(b){var f=function(){show(b.dataset.pick)};b.addEventListener('mouseenter',f);b.addEventListener('focus',f);b.addEventListener('click',f);});
 box.addEventListener('mapselect',function(e){box.querySelectorAll('[data-pick]').forEach(function(b){b.classList.toggle('on',b.dataset.pick===e.detail.id)})});
 show(box.dataset.map||'niemcy');});})();'''
JS_FORM = '''(function(){document.querySelectorAll('form[data-mailto]').forEach(function(f){f.addEventListener('submit',function(e){e.preventDefault();if(!f.reportValidity())return;
 var g=function(n){var el=f.elements[n];return el?String(el.value||'').trim():''},t=g('temat')||'Konsultacja',fi=g('firma');
 var body=['Imię i nazwisko: '+g('osoba'),'Firma: '+fi,'E-mail: '+g('email'),'Telefon: '+g('telefon'),'Temat: '+t,'','Wiadomość:',g('tresc')].join('\\n');
 location.href='mailto:biuro@rulity.pl?subject='+encodeURIComponent('Zapytanie: '+t+(fi?' – '+fi:''))+'&body='+encodeURIComponent(body);
 var n=f.querySelector('[data-form-note]');if(n)n.textContent='Program pocztowy powinien otworzyć się z gotową wiadomością. Jeśli tak się nie stało, prosimy napisać na biuro@rulity.pl.';});});})();'''
JS_ACC = '''(function(){document.querySelectorAll('[data-acc] > button').forEach(function(b){b.addEventListener('click',function(){var o=b.parentElement.classList.toggle('open');b.setAttribute('aria-expanded',o);});});})();'''
JS_TABS = '''(function(){var tabs=[].slice.call(document.querySelectorAll('[role=tab]'));function sel(t){tabs.forEach(function(x){var on=x===t;x.setAttribute('aria-selected',on);x.tabIndex=on?0:-1;document.getElementById(x.getAttribute('aria-controls')).hidden=!on;});}
tabs.forEach(function(t,i){t.addEventListener('click',function(){sel(t)});t.addEventListener('keydown',function(e){var d=/Right|Down/.test(e.key)?1:/Left|Up/.test(e.key)?-1:0;if(d){e.preventDefault();var n=tabs[(i+d+tabs.length)%tabs.length];n.focus();sel(n);}});});})();'''
JS_PICKER = '''(function(){var form=document.getElementById('picker');if(!form)return;var P=[
 {n:'START',r:'odpowiedź do 72 h',l:['Rejestracje EPR – do 5 rynków UE','Dokumentacja sprzedażowa – Polska','Konsultacje prawne (fair use)']},
 {n:'CORE',r:'odpowiedź do 48 h',l:['Dedykowany opiekun klienta','Rejestracje EPR – do 10 rynków UE','Ochrona marki na marketplace']},
 {n:'PRO',r:'odpowiedź do 24 h',l:['Rejestracje EPR – cała UE','Konsultacje prawne bez limitu','Comiesięczne spotkanie z zarządem']}],cells=document.querySelectorAll('[data-c]'),touched=false;
 function pick(){var rv=+form.querySelector('[name=rev]:checked').value,mk=+form.querySelector('[name=mk]:checked').value,i=Math.max(rv,mk),p=P[i];
  document.getElementById('r-pkg').textContent=p.n;document.getElementById('r-resp').textContent=p.r;
  document.getElementById('r-list').innerHTML=p.l.map(function(x){return '<li>'+x+'</li>'}).join('');
  var c=document.getElementById('r-cta');c.textContent='Zapytaj o pakiet '+p.n;c.href='mailto:biuro@rulity.pl?subject='+encodeURIComponent('Pakiet '+p.n);
  document.getElementById('r-why').textContent=(mk>rv?'Pakiet dobrany ze względu na liczbę rynków. ':'')+'Dobór orientacyjny – zakres ustalamy podczas bezpłatnej konsultacji.';
  cells.forEach(function(el){el.classList.toggle('hl',+el.dataset.c===i)});
  var ts=document.getElementById('f-temat');if(ts&&touched)ts.value='Pakiet '+p.n;touched=true;}
 form.addEventListener('change',pick);pick();})();'''
JS_NIS2 = '''(function(){var f=document.getElementById('nis-check');if(!f)return;var v=document.getElementById('verdict');
 function run(){var e=parseFloat(f.elements.emp.value)||0,r=parseFloat(f.elements.rev.value)||0,s=f.querySelector('[name=sec]:checked').value,k,t,d;
  if(e>250||r>50){k='kluczowy';t='Progi podmiotu kluczowego';d='Firma przekracza progi wielkości podmiotu kluczowego. ';}
  else if(e>=50||r>10){k='wazny';t='Progi podmiotu ważnego';d='Firma przekracza progi wielkości podmiotu ważnego. ';}
  else{k='ponizej';t='Poniżej progów wielkości';d='Firma nie przekracza progów, ale obowiązki mogą wynikać ze współpracy z podmiotem kluczowym.';}
  if(k!=='ponizej'){if(s==='1')d+='Działając w sektorze objętym dyrektywą, najpewniej podlega NIS2.';
   else if(s==='0'){t='Sektor spoza dyrektywy';k='ponizej';d+='Poza sektorami dyrektywy NIS2 zwykle nie obowiązuje bezpośrednio – warto sprawdzić wymagania kontrahentów.';}
   else d+='Rozstrzygające będzie przypisanie do sektora – sprawdzimy je podczas konsultacji.';}
  v.dataset.k=k;v.querySelector('b').textContent=t;v.querySelector('p').textContent=d;}
 f.addEventListener('input',run);f.addEventListener('change',run);run();})();'''
JS_HEADER_SOLID = '''(function(){var h=document.querySelector('[data-header]');if(!h)return;var f=function(){h.classList.toggle('solid',scrollY>40)};f();addEventListener('scroll',f,{passive:true});})();'''
TEMATY = ['Bezpłatna konsultacja','Pakiet START','Pakiet CORE','Pakiet PRO','Rejestracje EPR','Ochrona marki na marketplace','NIS2 i cyberbezpieczeństwo','Ekspansja na rynek niemiecki','Inna sprawa']
def opcje(): return ''.join(f'<option>{t}</option>' for t in TEMATY)
SKIP = '<a class="skip" href="#tresc">Przejdź do treści</a>'

# ---------- dane dodane w kolejnej rundzie ----------
# Kluczowy rejestr / instytucja EPR – nazwy z content/epr/<kraj>.pl.md (sekcje „Właściwy organ”, „Instytucje nadzorcze”, „Nowości”)
REJESTRY = {
 'austria':'EDM (Elektronisches Datenmanagement)','belgia':'Fost Plus i Valipac','bulgaria':'rejestr NISO',
 'chorwacja':'Fundusz Ochrony Środowiska i Efektywności Energetycznej','cypr':'Departament Środowiska, Green Dot Cyprus',
 'czechy':'EKO-KOM','dania':'DPA (Danish Producer Responsibility)','estonia':'ETO (opakowania), EES-Ringlus (elektronika)',
 'finlandia':'Pirkanmaan ELY-keskus','francja':'ADEME','grecja':'E.MA.P. – Narodowy Rejestr Producentów',
 'hiszpania':'PRP – Rejestr Producentów Produktów','holandia':'organizacje odpowiedzialności producentów (PRO)',
 'irlandia':'EPA, system Repak','litwa':'system GPAIS','luksemburg':'Administracja Środowiska (AEV), Valorlux',
 'lotwa':'Państwowa Służba Środowiska (VVD)','malta':'ERA, GreenPak','niemcy':'LUCID (ZSVR)','polska':'BDO',
 'portugalia':'SILiAmb','rumunia':'AFM','slowacja':'Rejestr Producentów Produktów','slowenia':'ARSO',
 'szwecja':'Naturvårdsverket','wegry':'MOHU, OKIR','wlochy':'CONAI'}
# Pisemne rekomendacje (PDF w assets/rekomendacje/, kopie 1:1 z rulity.pl)
REKOMENDACJE = [
 ('KKS Lech Poznań S.A.','17.02.2026','Ochrona własności intelektualnej','kks-lech-poznan.pdf'),
 ('Pompujemy sp. z o.o.','30.06.2025','Długofalowa obsługa prawna','pompujemy.pdf'),
 ('Atmos sp. z o.o.','01.07.2025','Bieżąca obsługa formalna','atmos.pdf'),
 ('VOKO-SMILE Marta Smolarczyk','28.10.2025','Ochrona ofert na Allegro','voko-smile.pdf'),
 ('Black Tree Jarosław Dziedzic','25.04.2025','Znak towarowy i dofinansowanie','black-tree.pdf'),
 ('MW Shops Group sp. z o.o.','25.04.2025','Wzory umów i spory','mw-shops-group.pdf'),
 ('Blueberry sp. z o.o.','2025','Analiza ryzyka i procedury','blueberry.pdf'),
 ('CDC Artur Szymecki','2026','Audyt prawny i dokumentacja B2B','cdc-artur-szymecki.pdf'),
]
PDF_FIRMY = {r[0]:r[3] for r in REKOMENDACJE}
# Partnerzy z content/partnerzy (logo, kolor kafelka z CMS, opis, adres strony)
PARTNERZY_PEŁNI = [
 ('Sellasist','Software','55465c7faa.svg','#1a3c58','https://sellasist.pl','OMS i WMS: zamówienia z Allegro, Temu, Amazon i własnego sklepu w jednym panelu.'),
 ('Taxology','Księgowość','12184fd460.svg','#e6f3ef','https://taxology.co/pl/','VAT dla e-commerce za granicą: rejestracje, VAT OSS oraz rozliczenia w UE i Wielkiej Brytanii.'),
 ('Packaging Compliance','EPR','3e3ba425b7.jpg','#f3efe7','https://packaging-compliance.de/pl/','Niemieckie obowiązki opakowaniowe: LUCID, EPR, licencje i deklaracje PPWR.'),
 ('Labran Logistics','Fulfillment','de8baee5be.svg','#1f2329','https://labranlogistics.pl','Fulfillment z magazynu przy granicy PL–DE: magazyn, pick & pack, zwroty.'),
 ('ElektroEko','EPR','f0124a085c.svg','#edf6ea','https://elektroeko.pl','Organizacja odzysku zużytego sprzętu elektrycznego i elektronicznego.'),
 ('PartsLife','EPR','b863a5a5e6.svg','#e9f6ee','https://partslife.pl','Organizacja odzysku opakowań, olejów i opon, także dla branży auto.'),
 ('Pryzmat Media','Marketplace','a67a1d5056.svg','#e9effa','https://pryzmat.media','Konta i reklamy na Allegro, Amazon, eMAG i eBay.'),
 ('Commerion','Marketplace','1f76977bb0.png','#fff2e8','https://commeriongroup.com','Holding e-commerce: strategia, technologia, logistyka i marketplace.'),
 ('Smartbuyers','Marketplace','dc029d318c.png','#2b2340','','Agencja Amazon SPN: sprzedaż na Amazonie, eBayu, Etsy i Kauflandzie.'),
 ('Berryboo.ai','Software','7bc4b6f56a.svg','#f0eef8','','AI do cen, promocji i dostępności u konkurencji.'),
 ('Clickleaders','Marketing','cc172a047b.svg','#eceffc','','Sklepy PrestaShop, marketing i sprzedaż na Allegro.'),
 ('eParagony','Fiskalizacja','731fac5cbb.svg','#0f3d33','','Elektroniczne paragony fiskalne dla sklepu internetowego i stacjonarnego.'),
 ('Paragony.pl','Fiskalizacja','6c29fac003.svg','#e8f1ff','','E-paragony i paragony papierowe od Fakturowni.'),
 ('Pricing Academy','Szkolenia','2b97fa99d3.png','#f0f7e4','','Doradztwo cenowe dla B2B i e-commerce.'),
 ('Manay CPA USA','Księgowość','0d5a4b85eb.webp','#faf4e6','','Amerykańska księgowość CPA dla firm wchodzących na rynek USA.'),
]
ZESPOL = [
 dict(n='Michał Foryś', r='Dyrektor Działu Rozwoju', o='Pierwszy kontakt w sprawie konsultacji i pakietów współpracy.', ini='MF',
      email='m.forys@rulity.pl', tel=['+48 573 569 071','+48 609 555 023']),
 dict(n='Wojciech Norek', r='Prawnik – CEO', o='Prowadzi sprawy Klientów: wzory umów i rozwiązywanie sporów.', ini='WN',
      email='biuro@rulity.pl', tel=[]),
]
def tel_href(t): return 'tel:'+t.replace(' ','')
def pdf_link(firma, cls='pdf', tekst='Rekomendacja w PDF'):
    f = PDF_FIRMY.get(firma)
    return f'<a class="{cls}" href="assets/rekomendacje/{f}" target="_blank" rel="noopener">{tekst}</a>' if f else ''

# lista kontrolna EPR (kryteria z FAQ: kraj, kategorie produktów, weryfikacja przez marketplace)
EPR_CHECK = [('zagr','Sprzedajemy do klientów w innych krajach UE'),
             ('mp','Sprzedajemy przez Amazon, eBay, Allegro, Kaufland lub eMAG'),
             ('opak','Wysyłamy towar w kartonach, foliach lub z wypełniaczem'),
             ('elek','W ofercie jest elektronika lub produkty z bateriami'),
             ('teks','W ofercie są tekstylia, odzież lub obuwie')]
JS_EPR = '''(function(){var f=document.getElementById('epr-check');if(!f)return;var o=document.getElementById('epr-out');
 function run(){var c=function(n){return f.elements[n].checked},n=[].slice.call(f.querySelectorAll('input:checked')).length,k,t,d;
  var kat=[c('opak')?'opakowania':'',c('elek')?'elektronika i baterie':'',c('teks')?'tekstylia':''].filter(Boolean);
  if(!n){k='0';t='Proszę zaznaczyć, co dotyczy Państwa firmy';d='Na tej podstawie wskażemy, czy warto sprawdzić obowiązki EPR.';}
  else if(kat.length&&(c('zagr')||c('mp'))){k='tak';t='Obowiązki EPR najpewniej dotyczą Państwa firmy';d='Kategorie: '+kat.join(', ')+'. Obowiązek zależy od kraju – '+(c('mp')?'marketplace coraz częściej sam weryfikuje numery rejestrowe i blokuje oferty bez nich. ':'')+'Sprawdzimy to podczas bezpłatnej konsultacji.';}
  else if(kat.length){k='moze';t='Obowiązki EPR mogą dotyczyć Państwa firmy';d='Kategorie: '+kat.join(', ')+'. Przy sprzedaży w Polsce dotyczą one m.in. rejestru BDO.';}
  else{k='moze';t='Warto sprawdzić kategorie produktów';d='Obowiązek EPR zależy od kraju i kategorii: opakowań, elektroniki, baterii czy tekstyliów.';}
  o.dataset.k=k;o.querySelector('b').textContent=t;o.querySelector('p').textContent=d;}
 f.addEventListener('change',run);run();})();'''
JS_SPY = '''(function(){var links=[].slice.call(document.querySelectorAll('[data-spy] a[href^="#"]'));if(!links.length||!('IntersectionObserver' in window))return;
 var map={};links.forEach(function(a){map[a.getAttribute('href').slice(1)]=a});
 var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){links.forEach(function(a){a.removeAttribute('aria-current')});var a=map[e.target.id];if(a)a.setAttribute('aria-current','true');}})},{rootMargin:'-45% 0px -50% 0px'});
 Object.keys(map).forEach(function(id){var s=document.getElementById(id);if(s)io.observe(s)});})();'''
JS_PRINT = '''(function(){document.querySelectorAll('[data-print]').forEach(function(b){b.addEventListener('click',function(){window.print()})});})();'''
