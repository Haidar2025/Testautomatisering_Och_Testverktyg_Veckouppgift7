# Kapitel 3 – User Stories: Agile Helper

Webbplats: https://lejonmanen.github.io/agile-helper/

Syftet är att täcka *all befintlig funktionalitet* – alla knappar ska klickas
minst en gång.

Sidan har tre dag-knappar: **Första**, **Någonstans mitt i**, **Sista**.
Under varje dag visas mötesbeskrivningar via ytterligare knappar.

---

## User Story 1 – Sprint Planning (Första dagen)

**Story:**
Som en ny Scrum-teammedlem, vill jag kunna läsa om hur Sprint Planning-mötet
går till på sprintens första dag, så att jag vet hur vi prioriterar och
fyller sprint backlog.

**Scenario:**
1. Navigera till webbsidan `https://lejonmanen.github.io/agile-helper/`
2. Klicka på knappen med texten **"Första"**
3. Klicka på knappen vars text innehåller **"Sprint planning"**
4. *Explicit:* Kontrollera att ett rubrikelement med texten "Sprint planning"
   syns på sidan

*Implicit (testas indirekt):*
- Sidan laddas utan fel (goto fungerar)
- Knappen "Första" är synlig och klickbar
- Knappen "Sprint planning" dyker upp efter klicket

---

## User Story 2 – Daily Standup (Mitt i sprinten)

**Story:**
Som en Scrum Master, vill jag kunna se frågorna som ska ställas på Daily
Standup, så att jag kan leda mötet strukturerat varje dag mitt under sprinten.

**Scenario:**
1. Navigera till webbsidan `https://lejonmanen.github.io/agile-helper/`
2. Klicka på knappen med texten **"Någonstans mitt i"**
3. Klicka på knappen vars text innehåller **"Daily standup"**
4. *Explicit:* Kontrollera att ett rubrikelement med texten "Daily standup"
   syns på sidan

*Implicit (testas indirekt):*
- Knappen "Någonstans mitt i" är klickbar
- Knapparna för mötena som hör till mitten av sprinten visas

---

## User Story 3 – Sprint Review (Sista dagen)

**Story:**
Som en produktägare, vill jag kunna läsa om hur Sprint Review-mötet går till
på sprintens sista dag, så att jag förstår hur teamet presenterar sitt arbete.

**Scenario:**
1. Navigera till webbsidan `https://lejonmanen.github.io/agile-helper/`
2. Klicka på knappen med texten **"Sista"**
3. Klicka på knappen vars text innehåller **"Sprint review"**
4. *Explicit:* Kontrollera att ett rubrikelement med texten "Sprint review"
   syns på sidan

*Implicit (testas indirekt):*
- Knappen "Sista" är klickbar
- Sprint review-knappen visas under "Sista"-dagen

---

## User Story 4 – Sprint Retrospective (Sista dagen)

**Story:**
Som en ny Scrum-teammedlem, vill jag kunna läsa om hur ett Sprint Retrospective
genomförs, så att jag vet vilka frågor som ställs och hur teamet utvärderar
sprinten.

**Scenario:**
1. Navigera till webbsidan `https://lejonmanen.github.io/agile-helper/`
2. Klicka på knappen med texten **"Sista"**
3. Klicka på knappen vars text innehåller **"Sprint retrospective"**
4. *Explicit:* Kontrollera att ett rubrikelement med texten "Sprint retrospective"
   syns på sidan

*Implicit (testas indirekt):*
- Knappen "Sista" är klickbar
- Sprint retrospective-knappen visas under "Sista"-dagen

---

## Täckningsanalys

| Knapp            | Täcks av story |
|-----------------|----------------|
| Första           | Story 1        |
| Någonstans mitt i | Story 2      |
| Sista            | Story 3 & 4    |
| Sprint planning  | Story 1        |
| Daily standup    | Story 2        |
| Sprint review    | Story 3        |
| Sprint retrospective | Story 4   |

Alla knappar på webbsidan klickas minst en gång i de fyra user stories ovan.
