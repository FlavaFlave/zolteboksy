# Żółte Boksy – kierunki rozwoju

Prywatne repozytorium roboczne. Stan na 14.12.2026.

Zawiera stronę do wspólnej rozmowy z zespołem (`index.html`), materiały źródłowe, research i bazę wiedzy. Strona **nie jest** publiczną stroną fundacji i nie powinna być publikowana pod domeną zolteboksy.pl przed porozumieniem z m.st. Warszawą w sprawie nazwy.

## O co chodzi

„Żółte Boksy” to program rehabilitacji behawioralnej psów agresywnych i lękowych, prowadzony od 2014 r. w Schronisku na Paluchu w Warszawie (jednostka budżetowa m.st. Warszawy). Nazwa pochodzi od sześciu boksów pomalowanych na żółto. Behawiorystki pracują z psami miesiącami, aż te są gotowe do adopcji, zamiast je usypiać.

Zespół rozważa przeniesienie tej pracy do własnej struktury: fundacji (misja, granty, 1,5%) i spółki (szkolenia, certyfikacja, licencje), z możliwością powielania modelu w innych schroniskach w Polsce i za granicą.

## Zespół

| Osoba | Rola dziś | Kwalifikacje |
|---|---|---|
| Jolanta Łapińska | Twórczyni grupy Żółte Boksy (od 2014 r.); planowała zostać na Paluchu jeszcze rok przed zwolnieniem tempa | Lekarka weterynarii, zoopsycholożka |
| Dorota Ślusarczyk | Wykonawczyni usług behawioralnych na Paluchu, część 2 (psy agresywne) | Certyfikowana behawiorystka, wieloletnie doświadczenie |
| Klaudia Socka (HAU BEHAVE) | Wykonawczyni usług behawioralnych na Paluchu, część 1 (psy lękowe i dzikie) | Certyfikowana behawiorystka, wieloletnie doświadczenie |

Jakub (mąż Doroty) koordynuje analizy i próbuje przekonać zespół do kierunku. Strona jest pisana w rodzaju żeńskim, partnersko, w formie pytań „A co gdybyśmy…?”.

## Ustalenia (stanowisko zespołu)

- Dziewczyny **nie składają oferty** w przetargu Palucha na 2027 r. (postępowanie 2026-20, termin 18.12.2026, 9:00).
- **Własne schronisko lub ośrodek: sprawa otwarta.** Nie brały tego dotąd pod uwagę.
- Domeny zolteboksy.pl, fundacjazolteboksy.pl i inne są wykupione.
- Wybrany znak: pies wychodzący z żółtego boksu („Własnym krokiem”), kolory #FFC21A, #D1127B, #1D1A14 (`brand/`).
- Badania rynku zleca się Grokowi; Claude pisze prompty i ocenia wyniki.

## Struktura repozytorium

| Ścieżka | Co zawiera |
|---|---|
| `index.html` | Gotowa strona (otwórz w przeglądarce) |
| `src/page.html`, `src/geo.json`, `src/build.py` | Źródło strony; `python src/build.py` buduje `index.html` |
| `brand/` | Wybrany znak (PNG) i koncepcje logo (PDF) |
| `research/01…` | Analiza przetargu Palucha 2027, warianty cenowe, weryfikacja twierdzeń ChatGPT |
| `research/02…` | Rynek, konkurencja w Polsce i za granicą, budżety gmin, finansowanie |
| `research/03…` | Autorstwo, ochrona własności intelektualnej, model licencyjny i model 5-letni |
| `research/04…` | 69 gmin w promieniu 50 km: budżety, tereny, mechanizmy finansowania, ranking |
| `research/05…` | Due diligence schroniska w Czaplinku (gm. Góra Kalwaria) |
| `docs/baza-wiedzy.md` | Skrót najważniejszych ustaleń i wniosków |
| `REVIEW_PROMPT.md` | Prompt do niezależnej oceny całości (np. przez ChatGPT) |

## Opcje na stronie

| # | Opcja | Kogo potrzeba | Na start | Może przynieść |
|---|---|---|---|---|
| 1 | Okres przejściowy z Paluchem (3–6 mies.) | Zespół jak dziś | nic | jak dziś |
| 2 | Czyste wyjście od 1.01.2027: fundacja, kursy, konsultacje | 0,5–1 etatu organizacji | ≈ 20–30 tys. zł | ≈ 100 tys. zł w 1. roku |
| 3 | Ośrodek 6–10 boksów w cudzym schronisku | 2–3 behawiorystki | ≈ 20–100 tys. zł | ≈ 250–370 tys. zł rocznie |
| 4 | Własny mały ośrodek (do 15 psów) | 5–6 osób | 0,3–2 mln zł | ≈ 0,9 mln zł rocznie potrzebne |
| 5 | Akademia i licencje (warstwa do każdej opcji) | 0,5 etatu | ≈ 185 tys. zł na 2 lata | ≈ 100 tys. zł → ≈ 460 tys. zł (2031) |

Wszystkie kwoty w kolumnach „na start” i „może przynieść” to szacunki.

## Złożoności i haczyki

1. **Okres przejściowy nie da się wynegocjować wprost.** Schronisko jest jednostką miasta i podlega Pzp. Po przetargu bez ofert realna ścieżka to nowy przetarg ze zmienionymi warunkami (precedens: 2025-9 → 2026-1). Negocjacje bez ogłoszenia (art. 301 ust. 1 pkt 2 Pzp) wymagają niezmienionych warunków. Mała umowa poniżej 170 tys. zł netto grozi zarzutem dzielenia zamówienia.
2. **Jeśli w przetargu 2026-20 ktoś złoży ofertę**, cała strategia „schronisko musi przyjść do nas” upada.
3. **Poufność danych.** Projekt umowy na 2027 r. (§7) zakazuje bezterminowo wykorzystania dokumentacji i danych statystycznych o zwierzętach. Trzeba sprawdzić umowy z 2025 i 2026 r. Bez danych o wynikach nie ma argumentów dla gmin ani licencji.
4. **Zakaz działalności komercyjnej** z udziałem zwierząt objętych umową (§2 ust. 12), z karą za każdy przypadek. Dotyczy tylko zwierząt objętych umową.
5. **Nazwa „Żółte Boksy” jest używana oficjalnie przez schronisko** (karty psów na napaluchu.waw.pl). Zgłoszenie znaku grozi sprzeciwem miasta (art. 132¹ Prawa własności przemysłowej) i zarzutem złej wiary (art. 129¹ PWP). Rekomendacja: znak słowno-graficzny z nowym logo, zgłoszony wspólnie przez trzy fundatorki, potem aport do spółki. Zgłoszenie jest publikowane w biuletynie UPRP, więc plan przestaje być tajemnicą.
6. **Autorstwo**: jedyne publiczne wskazanie Joli jako twórczyni to wywiad w Onecie (20.03.2024); te same źródła przypisują rozwój zespołowi. Forma zatrudnienia Joli na Paluchu (etat czy umowa cywilna) decyduje o prawach autorskich do materiałów (art. 12 pr. aut.).
7. **Metody nie da się opatentować** (art. 29 PWP, art. 53 lit. c EPC). Chronić można znak, materiały (prawo autorskie) i know-how.
8. **Luka finansowa**: gminy płacą schronisku jednorazowo ok. 3–3,7 tys. zł za psa; pół roku rehabilitacji to ok. 17–38 tys. zł. Żadna gmina w Polsce nie ma osobnej pozycji na rehabilitację.
9. **Status OPP** (1,5% podatku, dzierżawa gruntów gminnych bez przetargu) wymaga 2 lat działalności. Transakcje fundacji ze spółką fundatorek muszą być rynkowe lub nieodpłatne i spisane.
10. **Licencje nie są lukratywne same w sobie.** Żaden znany program nie żyje z opłat licencyjnych schronisk; zarabiają kursy. Scenariusz bazowy: +69 tys. zł narastająco po 5 latach, ≈ 185 tys. zł finansowania na start.
11. **Czaplinek**: 0,79 ha, brak planu miejscowego, plan ogólny nieuchwalony (rozbudowa zablokowana), brak aktualnej oferty, nowy operator potrzebuje własnego wpisu weterynaryjnego, 70–80 zwierząt „dożywotnich”. Ocena: do zbadania. Okno: umowa Góry Kalwarii kończy się ok. 30.04.2027.
12. **Lepszy trop**: burmistrz Konstancina-Jeziorny proponuje nowe schronisko międzygminne; można wejść w projekt i zaprojektować skrzydło dla psów agresywnych. Wzór: Gaj k. Śremu (8 gmin, 1,17 mln zł w 2026 r.).
13. **Wymogi lokalowe** (Dz.U. 2026 poz. 154): 150 m od zabudowy mieszkalnej i 500 m od ujęć wody, z wyjątkiem schronisk do 15 zwierząt i obiektów istniejących. Nie jest jasne, które wymogi dotyczą zakładu, który nie jest schroniskiem.
14. **VAT**: limit zwolnienia 240 tys. zł; kontrakt powyżej tego progu zmienia kalkulację (dotyczy też okresu przejściowego).

## Czego nie wiemy

- Czy oferta sprzedaży Czaplinka jest aktualna; księga wieczysta, legalność budynków.
- Brzmienie umów z Paluchem z 2025 i 2026 r. (poufność, zakaz komercyjny, prawa autorskie).
- Forma zatrudnienia Joli na Paluchu.
- Wyniki programu w liczbach.
- Wymogi dla zakładu rehabilitacji psów, który nie jest schroniskiem.
- Czy ktoś złoży ofertę w przetargu 2026-20 (otwarcie 18.12.2026, 9:15).

## Oznaczenia w materiałach

[fakt: źródło] – z dokumentu; [szacunek: podstawa] – wyliczenie; [brak danych] – nie znaleziono. Żaden materiał nie jest opinią prawną ani podatkową.
