# Opportunity Solution Tree - FashionHero (v1)

```mermaid
graph TD
    %% Outcome
    O1["<b>OUTCOME</b><br/>Zwiększenie udziału usług Ads/SaaS/Data<br/>z 0% do 15% do końca Q4 2026"]
    style O1 fill:#f96,stroke:#333,stroke-width:4px

    %% Opportunities
    Opp1["<b>Widoczność (Kamil)</b><br/>'Czuję się niewidoczny jako nowy seller'<br/>PRES: 19/20"]
    Opp2["<b>Seryjni Zwracacze</b><br/>'Tracimy miliony na darmowych zwrotach'<br/>PRES: 17/20"]
    Opp3["<b>Ceny (Dorota)</b><br/>'Tracę czas na ręczne sprawdzanie cen'<br/>PRES: 15/20"]
    Opp4["<b>Operacje (SaaS)</b><br/>'Szukam automatyzacji opisów/zdjęć'<br/>PRES: 13/20"]
    Opp5["<b>Trendy (Bartek)</b><br/>'Chcę przestać zgadywać co się sprzeda'<br/>PRES: 17/20"]
    Opp6["<b>Benefity Premium</b><br/>'Niska stopa zwrotu nie daje mi korzyści'<br/>PRES: 10/20"]

    O1 --> Opp1
    O1 --> Opp2
    O1 --> Opp3
    O1 --> Opp4
    O1 --> Opp5
    O1 --> Opp6

    style Opp1 fill:#fff4dd,stroke:#d4a017,stroke-width:2px
    style Opp2 fill:#fff4dd,stroke:#d4a017,stroke-width:2px
    style Opp3 fill:#fff4dd,stroke:#d4a017,stroke-width:2px
    style Opp4 fill:#fff4dd,stroke:#d4a017,stroke-width:2px
    style Opp5 fill:#fff4dd,stroke:#d4a017,stroke-width:2px
    style Opp6 fill:#fff4dd,stroke:#d4a017,stroke-width:2px

    %% Solutions
    Sol1["<b>FashionHero Ads</b><br/>Model CPC w wyszukiwarce"]
    Sol2["<b>Fair Use Fee</b><br/>Opłata za zwrot dla >70% RR"]
    Sol3["<b>Auto-Repricer Tool</b><br/>Automatyzacja cen w panelu"]
    Sol4["<b>AI Listing Creator</b><br/>Generator opisów i edycji zdjęć"]
    Sol5["<b>Market Insights Dashboard</b><br/>Płatny dostęp do danych popytu"]
    Sol6["<b>Stopniowanie Prowizji</b><br/>Bonusy za niską stopę zwrotu"]

    Opp1 --> Sol1
    Opp2 --> Sol2
    Opp3 --> Sol3
    Opp4 --> Sol4
    Opp5 --> Sol5
    Opp6 --> Sol6

    style Sol1 fill:#e1f5fe,stroke:#01579b,stroke-width:2px
    style Sol2 fill:#e1f5fe,stroke:#01579b,stroke-width:2px
    style Sol3 fill:#e1f5fe,stroke:#01579b,stroke-width:2px
    style Sol4 fill:#e1f5fe,stroke:#01579b,stroke-width:2px
    style Sol5 fill:#e1f5fe,stroke:#01579b,stroke-width:2px
    style Sol6 fill:#e1f5fe,stroke:#01579b,stroke-width:2px

    %% Tests (Dla wybranych priorytetów)
    %% Kamil / Ads
    Test1a["<b>* Fake Door *</b><br/>% zapisu na betę<br/>Sukces: >15%"]
    Test1b["<b>Ad Budget Survey</b><br/>Deklarowany budżet >200 PLN<br/>Sukces: >20% odp."]
    Test1c["<b>Manual Boost Test</b><br/>Wzrost GMV dla 5 sellerów<br/>Sukces: >10% lift"]

    Sol1 --> Test1a
    Sol1 --> Test1b
    Sol1 --> Test1c

    %% Dorota / Repricer
    Test3a["<b>* Wywiady Figma *</b><br/>Ocena zaufania 1-5<br/>Sukces: >4.0"]
    Test3b["<b>Scraping Spike</b><br/>Pobranie cen 3 konkurentów<br/>Sukces: 90% poprawności"]
    Test3c["<b>Wizard of Oz</b><br/>Ręczna zmiana cen dla 3 sklepów<br/>Sukces: Satysfakcja >4.5"]

    Sol3 --> Test3a
    Sol3 --> Test3b
    Sol3 --> Test3c

    %% Bartek / Dashboard
    Test5a["<b>* Demo Panelu *</b><br/>Zapis na Early Access po interakcji z demo<br/>Sukces: >20% konwersji (Lead Gen)"]
    Test5b["<b>Landing Page Demo</b><br/>CTR w przycisk 'Zobacz Demo'<br/>Sukces: >10% CTR"]
    Test5c["<b>Data Moat Audit</b><br/>Unikalne wglądy vs Google Trends<br/>Sukces: >3 przewagi"]

    Sol5 --> Test5a
    Sol5 --> Test5b
    Sol5 --> Test5c

    style Test1a fill:#e8f5e9,stroke:#2e7d32,stroke-dasharray: 5 5
    style Test1b fill:#e8f5e9,stroke:#2e7d32,stroke-dasharray: 5 5
    style Test1c fill:#e8f5e9,stroke:#2e7d32,stroke-dasharray: 5 5
    style Test3a fill:#e8f5e9,stroke:#2e7d32,stroke-dasharray: 5 5
    style Test3b fill:#e8f5e9,stroke:#2e7d32,stroke-dasharray: 5 5
    style Test3c fill:#e8f5e9,stroke:#2e7d32,stroke-dasharray: 5 5
    style Test5a fill:#e8f5e9,stroke:#2e7d32,stroke-dasharray: 5 5
    style Test5b fill:#e8f5e9,stroke:#2e7d32,stroke-dasharray: 5 5
    style Test5c fill:#e8f5e9,stroke:#2e7d32,stroke-dasharray: 5 5
```
