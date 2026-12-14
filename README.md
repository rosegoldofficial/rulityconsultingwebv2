# Rulity Consulting – warianty strony głównej

Cztery alternatywne projekty strony głównej **rulityconsulting.pl**. Każdy jest samodzielnym plikiem HTML: style są w środku, bez frameworka i bez kroku budowania. Wystarczy otworzyć `index.html` w przeglądarce i wybrać wariant.

| Plik | Wariant | Charakter |
|---|---|---|
| `index.html` | wybór wariantu | karty z opisem i odnośnikami do czterech projektów |
| `a-kancelaria.html` | A · Klasyczna kancelaria | Cormorant Garamond + Source Sans 3, kość słoniowa `#f8f4ec`, granat `#1a3c58`, mosiężne akcenty `#9b7d4e`, cienkie linie, numeracja rzymska |
| `b-editorial.html` | B · Editorial | Source Serif 4 + Archivo, układ magazynowy, sekcje numerowane 01–06, inicjał, łamanie na kolumny, cytat wyróżniony, studium przypadku |
| `c-ciemny.html` | C · Ciemny premium | tło `#0a1520`, złote akcenty `#d3bb8a`, jasnoniebieski `#93b9f5`, karty z zaokrągleniami, gradienty, białe logo |
| `d-struktura.html` | D · Struktura | Archivo + IBM Plex Mono, widoczna siatka, sekcje indeksowane A.1–A.5, pełna tabela porównawcza pakietów START / CORE / PRO |

## Zawartość każdego wariantu

Wszystkie warianty mają te same treści, w innej kolejności i formie:

1. Nagłówek z menu: Oferta, NIS2, Pakiety, Klienci, O nas / O kancelarii, Kontakt.
2. Hero: kancelaria prawna dla e-commerce, wezwanie do bezpłatnej konsultacji, liczby (27 krajów UE, 30 rynków, 24 h, 16 partnerów).
3. Trzy obszary oferty: obsługa prawna e-commerce, doradztwo cross-border, obsługa biznesu.
4. NIS2: data wejścia w życie nowelizacji UKSC (3.04.2026), podmioty kluczowe i ważne, obowiązki, kary, trzy etapy współpracy.
5. Pakiety START / CORE / PRO: grupa docelowa, czas odpowiedzi, zakres; w wariancie D pełna tabela usług.
6. Przebieg współpracy w czterech krokach.
7. Klienci: 16 logotypów i fragmenty pisemnych rekomendacji (KKS Lech Poznań, Pompujemy, Lewer, Atmos).
8. Kontakt i stopka z danymi spółki: Rulity Consulting sp. z o.o., ul. Chełmońskiego 22/1, 60-756 Poznań, KRS 0000893846, NIP 7812019625, REGON 388644521, sąd rejestrowy, kapitał zakładowy 5 000 zł.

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
| dane spółki i kontakt | `content/ustawienia/firma.json` |
| logo | `public/brand/logo.svg` (wyrenderowane do PNG) |

Teksty skróciliśmy do formy strony głównej i przepisaliśmy z „Ty” na „Państwo”. Liczby, nazwy pakietów, zakresy i dane rejestrowe są bez zmian.

## Do sprawdzenia

- Na telefonie menu jest ukryte (zostaje logo i treść). Jeśli wybrany wariant ma trafić na produkcję, trzeba dodać menu mobilne.
- Cytaty z rekomendacji są dosłownymi fragmentami z rulity.pl. Przed publikacją warto potwierdzić z klientami zgodę na użycie nazwisk.
- Projekty nie przeszły jeszcze porównania z wzorem `16.SubMarkiRulity/E.RulityFinance` (nie był dostępny przy pracy nad tą wersją).
