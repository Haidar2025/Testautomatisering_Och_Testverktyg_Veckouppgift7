# Veckouppgift 7 – Playwright & E2E-testning

Kurs: Testautomatisering och testverktyg 25 YHP  
Vecka: 17 (20/4)  
Webbplats testad: https://lejonmanen.github.io/agile-helper/

---

## Vad ingår i projektet

```
veckouppgift7_project/
├── answers/
│   ├── diskussion.md        ← Kapitel 1: Regex-diskussion + user story 2a-2b
│   ├── regex_ovningar.md    ← Kapitel 2: Regex-övningar 1a–5b
│   └── user_stories.md      ← Kapitel 3: User stories för agile-helper
├── tests/
│   └── test_agile_helper.py ← Kapitel 4: Playwright E2E-tester
├── pytest.ini
├── requirements.txt
├── .gitignore
└── README.md
```

---

## Kom igång

### 1. Installera beroenden

```bash
pip install -r requirements.txt
```

### 2. Installera Playwright-webbläsare

```bash
playwright install
```

### 3. Kör testerna

```bash
pytest tests/ -v
```

---

## Testerna

Fem tester täcker all funktionalitet i Agile Helper:

| Test                             | User Story | Dag-knapp         | Mötes-knapp          |
|---------------------------------|------------|-------------------|----------------------|
| `test_page_has_correct_title`   | Smoke-test | –                 | –                    |
| `test_view_sprint_planning`     | US1        | Första            | Sprint planning      |
| `test_view_daily_standup`       | US2        | Någonstans mitt i | Daily standup        |
| `test_view_sprint_review`       | US3        | Sista             | Sprint review        |
| `test_view_sprint_retrospective`| US4        | Sista             | Sprint retrospective |

---

## Teknik & verktyg

- **Python** 3.14
- **Playwright** (sync API) – E2E-testning av webbläsare
- **pytest-playwright** – pytest-integration för Playwright
- **re** (standardbibliotek) – reguljära uttryck för flexibel textmatchning

---

## Om sync vs async API

Playwright erbjuder både synkront och asynkront API. I E2E-tester används
**synk API** eftersom tester ska vänta på varje steg (navigera → klicka →
kontrollera) innan nästa steg körs. Det ger pålitliga och förutsägbara tester.

---

## Innehållsförteckning svar

- **Kapitel 1** – [Diskussion: Regex & User Story](answers/diskussion.md)
- **Kapitel 2** – [Regex-övningar](answers/regex_ovningar.md)
- **Kapitel 3** – [User Stories](answers/user_stories.md)
- **Kapitel 4** – [E2E-tester](tests/test_agile_helper.py)
