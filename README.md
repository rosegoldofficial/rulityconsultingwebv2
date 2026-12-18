# Rulity Consulting – warianty strony głównej

Cztery propozycje strony głównej **rulityconsulting.pl**, zbudowane na dwóch design systemach Rulity: **OFFICIAL** i **MODERN** (artefakty „Rulity Consulting OFFICIAL” i „Rulity Consulting MODERN” oraz skill `rulity-design-grafik`).

Podgląd online: **https://rosegoldofficial.github.io/rulityconsultingwebv2/** (strona wyboru z podglądami wariantów).

| Plik | Styl | Wariant | Z czego zbudowany |
|---|---|---|---|
| `a-kancelaria.html` | OFFICIAL | Kancelaria | wzorzec oferty A4: nagłówek dokumentu, tytuł, rząd KPI, sekcje z numerem, kolumny argumentów, pismo (NIS2), kroki i box, cennik B ze statusami, oś czasu pozioma, cytat szeryfowy, box CTA z QR, karta kontaktu, stopka dokumentu |
| `b-editorial.html` | OFFICIAL | Raport | strony raportu z nagłówkiem i stopką „X / 7”, galeria zdjęć, mapa Europy (szara), kafelek kraju KO1 i tabela krajów KO2 z flagami 3:2, porównanie „szary i granat”, oś czasu zgłoszeń NIS2, box z etykietą, pytania i odpowiedzi |
| `c-ciemny.html` | MODERN | Pełny granat | master „ze zdjęciem” (panel nachodzi na zdjęcie o 60 px), motyw sygnetu, styl „Pełny granat”, białe ikony, mapa „na granacie”, kafelek kraju KM2, dymki cytatów, karta CTA z QR |
| `d-struktura.html` | MODERN | Panele | język „Panele” (wzorzec Ekstraklasy): panel nagłówka z sygnetem, rząd KPI nachodzący na panel, białe karty z ikonami duotone, tabela statusów, kalkulator pakietu, test NIS2, mapa jasna, pigułki krajów KM3 z flagami w kółkach, oś procesu, stopka CTA z QR |
| `index.html` | OFFICIAL | wybór wariantu | karty z podglądami (`assets/podglad/`) |

Stylów nie mieszamy: A i B używają wyłącznie tokenów, fontów, ikon i flag OFFICIAL, a C i D – MODERN.

## Zasoby design systemów (`assets/ds/`)

```
assets/ds/modern/fonts/      Archivo 400–700 (woff2)
assets/ds/modern/ikony/      30 motywów Phosphor duotone, kolor i biały
assets/ds/modern/flagi/      31 flag w kółku (27 UE + NO, CH, GB, UE)
assets/ds/official/fonts/    Source Serif 4 500/600, IBM Plex Sans 400/400i/500/600
assets/ds/official/ikony/    30 motywów Phosphor light; wersje białe zrobione przez zamianę koloru linii na #fff
assets/ds/official/flagi/    31 flag prostokątnych 3:2
assets/ds/qr-kalendarz-*.svg kod QR do kalendarza konsultacji (Calendly), w kolorze danego stylu
```

Pliki pochodzą z artefaktów design systemów (stan z 26.11.2026). Fonty są lokalne – strony nie korzystają z Google Fonts.

## Generator (`zrodla/`)

Strony są generowane z szablonów, żeby treści, mapa i skrypty były identyczne we wszystkich wariantach.

```bash
python3 zrodla/build.py
```

Można też wygenerować pojedynczy wariant, np. `python3 zrodla/build.py a`.

| Plik | Zawartość |
|---|---|
| `zrodla/wspolne.py` | treści (obszary, pakiety, tabela zakresu, FAQ, publikacje, sprawy, rekomendacje, partnerzy, kraje), dane spółki, funkcje ikon i flag, fonty, mapa Europy, skrypty |
| `zrodla/a_kancelaria.py` … `d_struktura.py` | szablon i CSS danego wariantu |
| `zrodla/europe-map.json` | kontury 42 krajów (ze starej strony rulityconsultingweb) |

Po zmianie treści w `wspolne.py` wystarczy uruchomić generator – zmiana trafi do wszystkich czterech stron. `index.html` jest pisany ręcznie.

## Treści i ich źródła

Teksty pochodzą z rulity.pl w wersji przeniesionej do repozytorium [`rosegoldofficial/rulityconsultingweb`](https://github.com/rosegoldofficial/rulityconsultingweb), przepisane na formę „Państwo”. Liczby, nazwy pakietów, zakresy i dane rejestrowe są bez zmian.

| Treść | Źródło w starym repozytorium |
|---|---|
| obszary oferty | `content/obszary/*.pl.md` |
| NIS2 | `src/views/Nis2.tsx` |
| pakiety i tabela zakresu | `content/pakiety/*.pl.md`, `content/strony/pakiety-tabela.pl.md` |
| sytuacje, porównanie „Zwykle / Z Rulity”, FAQ | `content/strony/glowna.pl.md` |
| rekomendacje i sprawy | `content/referencje/*.pl.md` |
| publikacje | `content/wiedza/*.pl.md` |
| partnerzy, Rulity Finance | `content/partnerzy/*.pl.md`, `content/uslugi/ksiegowosc-dla-e-commerce-rulity-finance.pl.md` |
| rynki (27 UE + NO, UA, GB) | `content/epr/*.pl.md`, `content/regulaminy/*.pl.md` |
| dane spółki, kontakt, kalendarz | `content/ustawienia/firma.json` |
| zdjęcia, logotypy klientów | `public/media/`, `public/clients/` |

## Odnośniki i elementy interaktywne

- **Rejestry EPR (A, B, C, D):** przy każdym z 27 krajów UE podany jest kluczowy rejestr lub instytucja (np. LUCID w Niemczech, BDO w Polsce), wzięte z `content/epr/*.pl.md`. W A jako tabela, w B obok kraju w tabeli i w kafelku KO1, w C i D w kafelku wybranego kraju.
- **Rekomendacje w PDF (wszystkie):** 8 pisemnych rekomendacji w `assets/rekomendacje/` – skopiowane bez zmian ze starej strony.
- **Partnerzy (wszystkie):** 15 partnerów z logotypami (`assets/partnerzy/`) i odnośnikami do ich stron, jak na rulity.pl.
- **Lista kontrolna EPR (D):** pięć pytań z FAQ; wynik orientacyjny.
- **Zapis do PDF (A, B):** przycisk otwiera drukowanie z arkuszem A4 (bez menu i przycisków, rozwinięte pytania, B – każda sekcja od nowej strony).
- **Menu B** prowadzi do sekcji raportu i podświetla bieżącą.

- **Podstrony są nieaktywne:** `<a aria-disabled="true" title="Podstrona w przygotowaniu">` bez `href`.
- **Działają:** pliki PDF rekomendacji, strony partnerów (nowa karta), e-mail (`mailto:`), telefony (`tel:`), kalendarz konsultacji (Calendly, nowa karta), odnośniki wewnątrz strony.
- **Mapa 30 rynków (B, C, D):** kraj można wskazać myszą, palcem albo klawiaturą. W B i D mapa działa razem z listą krajów.
- **Formularz zapytania (A, D):** bez serwera – otwiera program pocztowy z gotową wiadomością do biuro@rulity.pl. W D temat ustawia się według pakietu z kalkulatora. Docelowo można go podłączyć do CRM (`crmForm` w `firma.json`).
- **Kalkulator pakietu i test NIS2 (D)** – orientacyjne, z zastrzeżeniem na stronie.

Każdy wariant ma menu mobilne, link „Przejdź do treści”, widoczny fokus, obsługę „ogranicz ruch”, dane strukturalne `LegalService` i znaczniki Open Graph. Wszystkie strony sprawdzono w szerokości 1440 px i 390 px: bez poziomego przewijania i bez błędów w konsoli (przy serwowaniu przez HTTP).

## Do sprawdzenia przed publikacją

- Test NIS2 w D i liczby z sekcji NIS2 warto, aby potwierdził prawnik. Przy NIS2 stoi zastrzeżenie „Materiał informacyjny, nie stanowi porady prawnej” – skill wymaga też daty stanu prawnego, którą powinien potwierdzić człowiek.
- W A pismo NIS2 jest datowane „Poznań, 14 grudnia 2026 r.” i podpisane „Zespół Rulity Consulting” – do zmiany według uznania.
- Warianty A, B opisują sprawy Klientów (KKS Lech Poznań, Black Tree, VOKO-SMILE) na podstawie rekomendacji – warto potwierdzić zgodę na opis.
- Flagi Ukrainy nie ma w design systemach, więc Ukraina jest pokazana bez flagi.
- Mastery w Canvie (np. mapy Europy) nie były używane – strony są w HTML, zgodnie z Planem B skilla.
