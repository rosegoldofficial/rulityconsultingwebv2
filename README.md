# Rulity Consulting – warianty strony głównej

Cztery alternatywne projekty strony głównej **rulityconsulting.pl**. Każdy jest samodzielnym plikiem HTML: style są w środku, bez frameworka i bez kroku budowania. Wystarczy otworzyć `index.html` w przeglądarce i wybrać wariant.

Podgląd online: **https://rosegoldofficial.github.io/rulityconsultingwebv2/**

| Plik | Wariant | Główny pomysł |
|---|---|---|
| `index.html` | wybór wariantu | karty z prawdziwymi podglądami (`assets/podglad/`) |
| `a-kancelaria.html` | A · Kancelaria | **pismo kancelarii**: Libre Caslon + Public Sans, kość słoniowa `#f7f2e8` i granat `#1a3c58`, mosiądz `#8a6a3b` tylko w liniach i numeracji. NIS2 jako notatka służbowa z paragrafami § 1–4, zakres praktyki jako indeks, rekomendacje jako listy z miejscem, datą i podpisem, pełne porównanie pakietów w rozwijanym bloku |
| `b-editorial.html` | B · Editorial | **wydanie magazynu**: Newsreader + Schibsted Grotesk. Spis treści na okładce (odnośniki wewnątrz strony), rozdziały 01–08, typograficzna lista 27 państw UE, zestawienie „Zwykle / Z Rulity”, studium przypadku Lecha Poznań, pytania w formie wywiadu, stopka redakcyjna z danymi spółki |
| `c-ciemny.html` | C · Ciemny premium | **wieczorne wnętrze kancelarii**: Bodoni Moda + Hanken Grotesk, granat nocny `#0b1824`, złoto szampańskie `#cdb68a`. Pełnoekranowe zdjęcie z jedną animacją wejścia, usługi rozwijane na kliknięcie, sytuacje „w których pomagamy”, blok o ekspansji DACH, rekomendacje w zakładkach |
| `d-struktura.html` | D · Struktura | **narzędzia zamiast ozdób**: Archivo w różnych szerokościach, widoczna siatka, sekcje A.1–A.8. Dobór pakietu w hero podświetla kolumnę w pełnej tabeli START / CORE / PRO; orientacyjny test NIS2 (pracownicy, przychody, sektor); siatka 27 państw z kodami |

Każdy wariant ma menu mobilne, link „Przejdź do treści”, widoczny fokus klawiatury, obsługę ustawienia „ogranicz ruch”, dane strukturalne `LegalService` (JSON-LD), znaczniki Open Graph i przycisk do kalendarza konsultacji (Calendly). Wszystkie były sprawdzone w szerokości 1440 px i 390 px, bez poziomego przewijania i bez błędów w konsoli.

### Elementy interaktywne

| Element | Warianty | Działanie |
|---|---|---|
| Mapa 30 rynków | B, C, D | Najechanie, kliknięcie lub klawiatura pokazuje kraj i zakres usług: 27 państw UE – EPR i regulamin; Norwegia, Ukraina, Wielka Brytania – regulamin. W D mapa jest połączona z siatką kodów krajów. Dane konturów: `src/data/europe-map.json` ze starej strony. |
| Formularz zapytania | A, D | Bez serwera: po wysłaniu otwiera program pocztowy z gotową wiadomością do biuro@rulity.pl. W D temat ustawia się według pakietu z kalkulatora. Docelowo można go podpiąć do CRM (`crmForm` w `content/ustawienia/firma.json`). |
| Dobór pakietu | D | Przychody i liczba rynków → START / CORE / PRO, podświetlenie kolumny w tabeli. |
| Test NIS2 | D | Orientacyjna ocena progów (pracownicy, przychody, sektor). |
| Usługi rozwijane, rekomendacje w zakładkach | C | Przyciski z `aria-expanded` i zakładki obsługiwane strzałkami. |

## Zawartość każdego wariantu

Wszystkie warianty mają te same treści, w innej kolejności i formie:

1. Nagłówek z menu: Oferta, NIS2, Pakiety, Klienci, O nas / O kancelarii, Kontakt.
2. Hero: kancelaria prawna dla e-commerce, wezwanie do bezpłatnej konsultacji, liczby (27 krajów UE, 30 rynków, 24 h, 16 partnerów).
3. Trzy obszary oferty: obsługa prawna e-commerce, doradztwo cross-border, obsługa biznesu.
4. NIS2: data wejścia w życie nowelizacji UKSC (3.04.2026), podmioty kluczowe i ważne, obowiązki, kary, trzy etapy współpracy.
5. Pakiety START / CORE / PRO: grupa docelowa, czas odpowiedzi, zakres; w wariancie D pełna tabela usług.
6. Przebieg współpracy w czterech krokach.
7. Klienci: 16 logotypów i dosłowne fragmenty pisemnych rekomendacji (KKS Lech Poznań, Pompujemy, Lewer, Atmos, Blueberry, MW Shops Group).
8. Ekosystem Rulity: Rulity Finance i 16 partnerów kancelarii pogrupowanych według kategorii.
9. Publikacje: najnowsze artykuły z rulity.pl (tytuł, data, kategoria, streszczenie w formie „Państwo”); w A także trzy „wybrane sprawy” opisane na podstawie rekomendacji.
10. Najczęstsze pytania (FAQ).
11. Kontakt (Michał Foryś, biuro) i stopka z danymi spółki: Rulity Consulting sp. z o.o., ul. Chełmońskiego 22/1, 60-756 Poznań, KRS 0000893846, NIP 7812019625, REGON 388644521, sąd rejestrowy, kapitał zakładowy 5 000 zł.

Ton jest formalny: zwracamy się do odbiorcy per „Państwo”.

## Odnośniki

- **Podstrony są nieaktywne.** Każdy link do podstrony to `<a aria-disabled="true" title="Podstrona w przygotowaniu">` bez atrybutu `href`: wygląda jak element menu, ale nigdzie nie prowadzi. Po przygotowaniu podstron wystarczy dopisać `href` i usunąć `aria-disabled`.
- **Działają tylko odnośniki kontaktowe**, które nie prowadzą do podstron: `mailto:biuro@rulity.pl` (przyciski konsultacji i „Zapytaj o pakiet” z tematem wiadomości), `mailto:m.forys@rulity.pl` i numery telefonów `tel:`.

## Zasoby

```
assets/
  logo.png, logo-white.png     logo granatowe i białe (PNG 1920×528, przezroczyste tło)
  logo.svg, logo-white.svg     te same logo w wektorze
  sygnet.svg, sygnet-white.svg sam znak (w wariancie C jako znak wodny w hero)
  klienci/*.webp               16 logotypów klientów
  foto/*.webp                  zdjęcia ze strony rulity.pl (zmniejszone do 1280–1600 px)
  podglad/*.webp               podglądy wariantów na stronie wyboru
```

Fonty ładują się z Google Fonts, więc podgląd wymaga internetu. Bez sieci strony działają na fontach systemowych.

## Źródła treści

Teksty pochodzą z rulity.pl, w wersji przeniesionej już do repozytorium [`rosegoldofficial/rulityconsultingweb`](https://github.com/rosegoldofficial/rulityconsultingweb):

| Treść | Plik źródłowy |
|---|---|
| obszary oferty | `content/obszary/*.pl.md` (rulity.pl/oferta/…) |
| NIS2 | `src/views/Nis2.tsx` (rulity.pl/cyberbezpieczenstwo/) |
| pakiety i tabela pakietów | `content/pakiety/*.pl.md`, `content/strony/pakiety-tabela.pl.md` |
| klienci i rekomendacje | `public/clients/`, `content/referencje/*.pl.md` |
| sytuacje problemowe, porównanie „Zwykle / Z Rulity”, FAQ | `content/strony/glowna.pl.md` |
| Rulity Finance, partnerzy | `content/uslugi/ksiegowosc-dla-e-commerce-rulity-finance.pl.md`, `content/partnerzy/*.pl.md` |
| zdjęcia | `public/media/` |
| publikacje | `content/wiedza/*.pl.md` |
| mapa Europy | `src/data/europe-map.json`, kody ISO z `content/epr/*.pl.md` |
| dane spółki i kontakt | `content/ustawienia/firma.json` |
| logo | `public/brand/logo.svg` (wyrenderowane do PNG) |

Teksty skróciliśmy do formy strony głównej i przepisaliśmy z „Ty” na „Państwo”. Liczby, nazwy pakietów, zakresy i dane rejestrowe są bez zmian.

## Do sprawdzenia

- Test NIS2 w wariancie D jest orientacyjny (progi wielkości i sektor) i tak jest opisany na stronie. Przed publikacją warto, aby prawnik potwierdził jego treść.
- Wariant B ma w nagłówku datę „grudzień 2026” – przy publikacji należy ją zaktualizować albo usunąć.
- Wariant A opisuje trzy sprawy (KKS Lech Poznań, Black Tree, VOKO-SMILE) na podstawie rekomendacji. Przed publikacją warto potwierdzić z tymi Klientami zgodę na opis.
- Cytaty z rekomendacji są dosłownymi fragmentami z rulity.pl. Przed publikacją warto potwierdzić z klientami zgodę na użycie nazwisk.
- Projekty nie przeszły jeszcze porównania z wzorem `16.SubMarkiRulity/E.RulityFinance` (nie był dostępny przy pracy nad tą wersją).
