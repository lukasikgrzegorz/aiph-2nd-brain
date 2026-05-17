# Pre-Mortem: Smart Trends (DaaS) - Eksperyment 4.2

**Data:** Sierpień 2026 (perspektywa post-factum)
**Status testu:** ZAKOŃCZONY PORAŻKĄ. Metryka primary (konwersja na płatną betę) wyniosła blisko 0%, a Trophy Sellers nadal odchodzą do Forte. Maja pyta: "Dlaczego to nie zadziałało?"

---

## Faza 1: Burza mózgów (Dlaczego się nie udało?)

**A. Hipoteza**
1. Sellerzy uważają, że sami lepiej znają trendy niż jakikolwiek algorytm platformy, bazując na swojej 15-letniej intuicji.
2. Informacje w dashboardzie (np. "najczęściej wyszukiwane kategorie") okazały się zbyt ogólne, by podjąć na ich podstawie decyzje o zakupie kontenera towaru za setki tysięcy złotych.
3. Przeszacowaliśmy potrzebę "wczesnego ostrzegania" – cykl produkcyjny to często 3-6 miesięcy, więc pokazywanie dzisiejszych trendów jest bezużyteczne dla zatowarowania.

**B. Pomiar**
4. Zły próg wejścia: W dobie wojny cenowej (Forte 0%) zażądaliśmy opłaty za niesprawdzoną Betę, co natychmiast zabiło konwersję (mierzyliśmy wrażliwość cenową, a nie faktyczną potrzebę).
5. Mierzyliśmy deklaratywną chęć dostępu, zamiast wpływu na ostateczne decyzje zakupowe i utrzymanie marży.

**C. Wdrożenie**
6. Panel danych był zbyt "analityczny" (wyglądał jak narzędzie dla Data Scientistów, a nie dla handlowców podejmujących szybkie decyzje).
7. Dane o trendach były opóźnione o tydzień, co w "fast fashion" czyniło je całkowicie nieprzydatnymi.

**D. Adresaci**
8. Testowaliśmy na gigantach (Bartek), którzy mają własne zespoły analityków i lepsze narzędzia wewnętrzne, zamiast na aspirującym "middle-class" sellerze.
9. Trophy Sellers, z którymi rozmawialiśmy, sprzedają głównie "basic" (np. proste koszulki), gdzie popyt jest stabilny i nie potrzebują narzędzi trendowych.

**E. Zewnętrzne czynniki**
10. Forte Fashion oprócz 0% prowizji rozesłało swoim sellerom darmowe maile z raportami rynkowymi.
11. Gwałtowna zmiana makro (np. inflacja) sprawiła, że jedynym trendem stała się najniższa cena, niezależnie od fasonu.

---

## Faza 2: Top 3 Kill Risks i Akcje Zapobiegawcze (Przed startem)

Wybrałem 3 najbardziej prawdopodobne ryzyka, które możemy zabić zanim wtopimy zasoby.

### Ryzyko 1: Zły timing cyklu zakupowego (Niedopasowanie hipotezy)
*   **Problem:** Pokazujemy dane "real-time", podczas gdy decyzje zakupowe Trophy Sellers (importerów) są podejmowane z 3-miesięcznym wyprzedzeniem. Nasze dane są "musztardą po obiedzie".
*   **Akcja zapobiegawcza:** Przed startem testu wykonuję 3 szybkie telefony do topowych sellerów z jednym pytaniem: "Z jakim wyprzedzeniem podejmujecie 80% swoich decyzji zakupowych / zlecacie produkcję?".
*   **Pivoting (jeśli się potwierdzi):** Zmieniamy obietnicę z "Zobacz co sprzedaje się dziś" na "Prognoza (Forecasting) na Q4 2026", dostosowując dashboard pod długi cykl.

### Ryzyko 2: Konkurencja z ego i wewnętrzną analityką (Adresaci)
*   **Problem:** Bartek ma swój dział analiz, arkusze w Excelu i 10 lat doświadczenia. Traktuje nasz algorytm jako "zabawkę z korpo", która nie ma szans przebić jego intuicji.
*   **Akcja zapobiegawcza:** Zamiast wysyłać generyczne demo, przygotowujemy "Data Moat Audit". Podczas rozmowy z Bartkiem pytamy: "Na jakich danych zewnętrznych opieracie się dzisiaj przy zamówieniach?". Szukamy "ślepego punktu" w jego obecnym procesie.
*   **Pivoting (jeśli się potwierdzi):** Jeśli jest w 100% zadowolony ze swoich analiz, celujemy z testem szczebel niżej – w sellerów, którzy szybko rosną, ale brakuje im zasobów na własnych analityków.

### Ryzyko 3: Bariera Płatnej Bety w czasie wojny cenowej (Błąd Pomiaru)
*   **Problem:** Oczekujemy opłaty (Pre-sell) za coś, czego jeszcze nie używali, dokładnie w momencie, gdy konkurencja (Forte) zdejmuje im z głowy największy koszt. Reakcja psychologiczna: "Oni dają za darmo, wy każecie płacić za betę. Spadam."
*   **Akcja zapobiegawcza / Zmiana Designu:** Rezygnujemy ze sprzedaży "tu i teraz". Mierzymy zaangażowanie poprzez "Skin in the game", ale zdejmujemy barierę cenową na wejściu.
*   **Pivoting (jeśli się potwierdzi):** Zmieniamy A/B test design. Zamiast prosić o przelew za betę, dajemy darmowy dostęp na 2 miesiące w zamian za podpisanie "Letter of Intent" (Listu Intencyjnego): *Zobowiązuję się płacić 999 PLN/m-c od Q4, jeśli wykażemy, że z pomocą Smart Trends wasz wskaźnik Sell-Through (odsprzedaży) bez obniżek cen wzrósł o minimum 10%.* To filtruje tych, którzy widzą wartość, ale niweluje szok cenowy w złym momencie.

---

## Faza 3: Aktualizacja A/B Test Design (Quest 4.2)

Ze względu na zidentyfikowane Ryzyko 3 (Bariera Płatnej Bety), zmieniamy design eksperymentu z Questu 4.2 dla Smart Trends:

*   **Cel (Hipoteza):** Jeśli zaoferujemy Trophy Sellers darmowy dostęp do Bety w zamian za podpisanie warunkowego zobowiązania (LOI), uznają FashionHero za strategicznego partnera i zignorują wojnę prowizyjną Forte.
*   **Sample:** 10 "Trophy Sellers" i 10 szybko rosnących "Middle-Class Sellers" (aby zaadresować Ryzyko 2).
*   **Mechanika:** Zamiast płatności upfront, używamy modelu "Pay on Success / Letter of Intent".
*   **Metryka sukcesu:** >30% zapytanych sellerów podpisuje Letter of Intent (warunkową chęć zapłaty).
