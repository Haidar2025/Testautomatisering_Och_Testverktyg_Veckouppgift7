# Kapitel 1 – Diskussion: Reguljära uttryck & User Stories

## Del 1 – Reguljära uttryck

### 1a – Vilka strängar matchas av `"ab"` ?

| Sträng       | Matchas? | Förklaring                                              |
|-------------|----------|---------------------------------------------------------|
| `"a b"`     | ❌ Nej   | Det finns ett mellanslag mellan a och b, matchar inte "ab" som sammanhängande |
| `"aBBa"`    | ❌ Nej   | Regex är skiftlägeskänsligt, "aB" ≠ "ab"               |
| `"sabotör"` | ✅ Ja    | Strängen innehåller "ab" (s**ab**otör)                  |

*Testat på https://regex101.com/*

---

### 1b – Matcha `"Nisse"`, `"NISSE"` och `"nisse"` med uttrycket `"nisse"`

Lägg till flaggan för skiftlägesokänslighet:

```
/nisse/i
```

Flaggan `i` (case-insensitive) gör att stora och små bokstäver behandlas som
likadana. Uttrycket `(?i)nisse` fungerar också i Python-regex-syntax.

---

### 1c – Vilka strängar matchas av `"a*n"` ?

Mönstret `a*n` betyder: noll eller flera 'a', följt av ett 'n'.

| Sträng       | Matchas? | Förklaring                                              |
|-------------|----------|---------------------------------------------------------|
| `"an"`      | ✅ Ja    | Innehåller "an" (ett a följt av n)                      |
| `"amerikan"` | ✅ Ja   | Innehåller "an" i slutet (amerik**an**)                 |
| `"naturlig"` | ✅ Ja   | Innehåller "n" (a* = noll a:n är OK, sen 'n' i starten) |
| `"annandag"` | ✅ Ja   | Innehåller "ann" → har 'an' och 'n' vid flera ställen   |

*Alla matchas eftersom `a*` tillåter noll förekomster av 'a', och alla strängar
innehåller minst ett 'n'.*

---

### 1d – Vilka strängar matchas av `"[ae]n"` ?

Mönstret `[ae]n` betyder: antingen 'a' eller 'e', följt av 'n'.

| Sträng              | Matchas? | Förklaring                                         |
|--------------------|----------|----------------------------------------------------|
| `"naiv"`           | ❌ Nej   | Innehåller inte 'an' eller 'en'                    |
| `"inconsequential"` | ✅ Ja   | Innehåller "en" (consequ**en**tial)                |
| `"bae"`            | ❌ Nej   | Innehåller 'a' och 'e' men inte i rätt ordning (an/en) |

---

### 1e – Vilka strängar matchas av `"je.+e"` ?

Mönstret `je.+e` betyder: "je", sedan ett eller flera valfria tecken (`.+`), sedan 'e'.

| Sträng    | Matchas? | Förklaring                                                    |
|----------|----------|---------------------------------------------------------------|
| `"je"`   | ❌ Nej   | `.+` kräver minst ett tecken efter "je", och inget 'e' i slutet |
| `"jee"`  | ✅ Ja    | je + '.' matchar 'e' + 'e' i slutet → "jee" (j**ee** matchar) |
| `"jeppe"` | ✅ Ja   | je + 'pp' (`.+`) + 'e' → matchar                              |
| `"je je"` | ✅ Ja   | Innehåller "je je" → je + ' j' (`.+`) + 'e' → matchar        |

---

### 1f – Vilka strängar matchas av `"\san?\s"` ?

Mönstret `\san?\s` betyder: whitespace, 'a', valfritt 'n' (`n?`), whitespace.

| Sträng            | Matchas? | Förklaring                                              |
|------------------|----------|---------------------------------------------------------|
| `"sansad"`       | ❌ Nej   | Inget mellanslag runt 'a'                               |
| `" annan "`      | ✅ Ja    | Innehåller " an" + " " → " an " matchar                |
| `"    an   na   an   "` | ✅ Ja | Innehåller " an " med mellanslag runt (tredje förekomsten) |
| `"be a darling"` | ✅ Ja    | Innehåller " a " → `\sa?\s` matchar                    |

---

### 1e (fördjupning) – Beskriv med egna ord vad uttrycken matchar

**A. `"lines?"`**
Strängar som innehåller antingen "line" eller "lines" – s:et är valfritt
tack vare frågetecknet.

**B. `"^a*ö$"`**
Strängar som *enbart* består av noll eller flera 'a' följt av ett 'ö'.
Dvs. hela strängen är: "ö", "aö", "aaö", "aaaö" osv. (^ = början, $ = slutet).

**C. `"[aeiouyåäö]+"` **
Strängar som innehåller minst en eller flera vokaler i rad (svenska vokaler
inklusive å, ä, ö).

**D. `"[123456789]\d*"`**
Strängar som innehåller ett positivt heltal – dvs. börjar med en siffra 1-9
(ingen nolla i början) följt av valfritt antal siffror. Matchar t.ex. "1",
"42", "2025" men inte "0" eller "007".

**E. `"\d{4}-\d{2}-\d{2}"`**
Strängar som innehåller ett datum i formatet ÅÅÅÅ-MM-DD – exakt fyra siffror,
bindestreck, två siffror, bindestreck, två siffror. T.ex. "2025-04-20".

---

## Del 2 – User Story & Testscenario

### 2a – User story: Sprint Retrospective

> **Som** en ny Scrum-teammedlem,
> **vill jag** kunna läsa om hur man genomför ett Sprint Retrospective-möte,
> **så att** jag vet vilka frågor som ställs och hur mötet går till.

---

### 2b – Testscenario för user storyn

**Vad testas implicit (underförstått):**
- Att sidan kan laddas (goto fungerar utan fel)
- Att knappen "Sista" är klickbar (implicit test när vi klickar)
- Att knappen "Sprint retrospective" är klickbar (implicit test vid klick)

**Vad testas explicit (direkt kontrollerat):**
- Att rubriken "Sprint retrospective" syns i dialogen

**Scenariot:**

1. Navigera till `https://lejonmanen.github.io/agile-helper/`
2. Klicka på knappen med texten "Sista" (sista dagen i sprinten)
3. Klicka på knappen vars text innehåller "Sprint retrospective"
4. **Kontrollera explicit:** att ett `<dialog>`-element syns på sidan med
   en rubrik (`<h2>`) som innehåller texten "Sprint retrospective"

---

## Del 3 – Kodexempel: Frågor & Svar

### Kodexempel från lektionen

```python
def test_view_sprint_planning(page: Page):
    """Testa att det går att se Sprint planning"""
    page.goto("https://lejonmanen.github.io/agile-helper/")
    locator = page.get_by_role("button")
    first_button = locator.get_by_text("First")
    first_button.click(timeout=100)
    sp_button = page.get_by_role("button").get_by_text(re.compile("Sprint planning"))
    expect(sp_button).to_be_visible()
    sp_button.click(timeout=100)
    sp_heading = page.get_by_role("heading").get_by_text("Sprint planning")
    expect(sp_heading).to_be_visible()
```

### Saker jag var osäker på – och förklaringar

**1. Varför importeras `Page` från `playwright.sync_api` och inte `async`?**
I vanlig Python-kod föredrar man asynkron kod (async) för att saker ska
ske parallellt. Men i E2E-tester vill vi att varje steg *ska vänta* på
föregående steg innan vi fortsätter – annars kan vi inte lita på att sidan
har laddat. Synkront API passar bättre för teständamål.

**2. Vad är `re.compile("Sprint planning")`?**
`re` är Pythons standardbibliotek för reguljära uttryck. `re.compile()`
skapar ett regex-mönster. Här används det för att hitta en knapp vars text
*innehåller* "Sprint planning" (delmatchning), istället för exakt matchning.

**3. Vad är skillnaden mellan `page.get_by_role("button")` och
`locator.get_by_text("First")`?**
`get_by_role("button")` väljer ut *alla* knappar på sidan – vi får en locator
som pekar på 0 eller flera element. Sedan kedjar vi `.get_by_text("First")`
för att filtrera ut just den knapp vars text är "First".

**4. Varför testas `sp_button.to_be_visible()` innan vi klickar?**
Det är en explicit kontroll – vi vill vara säkra på att knappen faktiskt syns
innan vi försöker klicka. Om den inte syns ger expect ett tydligare
felmeddelande. (Dock kan man hoppa över det – ett misslyckande klick ger också fel.)

**5. Varför används `timeout=100` i `.click()`?**
Timeout på click anger hur länge Playwright väntar på att elementet ska bli
klickbart. 100 ms räcker här eftersom sidan redan är laddad. En kortare
timeout gör testet snabbare men man riskerar fel på långsamma maskiner.
