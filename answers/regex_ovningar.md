# Kapitel 2 – Regex-övningar

Alla regex testas på https://regex101.com/ med Python-flavor (re-modulen).

---

## 1a – Matcha en längd i centimeter

**Uppgift:** Kontrollera att strängen innehåller en längd angiven i cm.
Exempelsträng: `"Fiskarna som jag fångade var 55 cm långa."`

```regex
\d+(?:[.,]\d+)?\s*cm
```

**Förklaring:**
- `\d+` – ett eller flera siffror (heltalsdelen)
- `(?:[.,]\d+)?` – valfri decimaldel med komma eller punkt (t.ex. "1,23")
- `\s*` – valfritt mellanslag mellan siffran och enheten
- `cm` – enheten centimeter

**Test:**
- ✅ `"55 cm"` → matchar
- ✅ `"12,5 cm"` → matchar
- ❌ `"55 m"` → matchar inte (fel enhet)

---

## 1b – Matcha *två* längder i centimeter

**Uppgift:** Kontrollera att strängen innehåller exakt två cm-längder.

```regex
\d+(?:[.,]\d+)?\s*cm.*\d+(?:[.,]\d+)?\s*cm
```

**Förklaring:**
Samma mönster som 1a, men upprepat med `.*` (valfri text) mellan de två
längderna. Strängen måste innehålla två cm-värden.

**Alternativ med namngivna grupper:**
```python
import re
pattern = r'(\d+(?:[.,]\d+)?)\s*cm.*?(\d+(?:[.,]\d+)?)\s*cm'
```

---

## 1c – Matcha att *samma* enhet används för båda längderna

**Uppgift:** Båda längderna ska ha samma enhet (cm + cm, eller m + m).
Exempelsträng: `"Fiskarna var 55 cm långa, så de fick plats i min 1,23 m långa låda."`

```regex
(\d+(?:[.,]\d+)?)\s*(cm|m)\b.*?\d+(?:[.,]\d+)?\s*\2\b
```

**Förklaring:**
- `(cm|m)` – fångar enheten i grupp 1
- `\2` – backreference; matchar *samma* enhet som i grupp 1
- `\b` – ordbräddsgräns (förhindrar att "cm" matchar inne i ett längre ord)

**Test:**
- ✅ `"55 cm ... 30 cm"` → matchar (samma enhet)
- ❌ `"55 cm ... 1,23 m"` → matchar inte (olika enheter)

---

## 2 – Regex för svenskt postnummer

**Format:** Fem siffror i två grupper med ett mellanslag. Exempel: `"123 45"`

```regex
\b\d{3} \d{2}\b
```

**Förklaring:**
- `\b` – ordbräddsgräns (postnumret ska inte vara del av ett längre nummer)
- `\d{3}` – exakt tre siffror
- ` ` – ett mellanslag
- `\d{2}` – exakt två siffror

**Fördjupning (Wikipedia-regler):**
- Första siffran: 1–9 (postnummer börjar aldrig med 0)
- Fullständigt mönster:

```regex
\b[1-9]\d{2} \d{2}\b
```

---

## 3 – Regex för ISO 8601-datum

**Format:** ÅÅÅÅ-MM-DD (10 tecken). Exempel: `"2025-03-10"`

```regex
\b\d{4}-\d{2}-\d{2}\b
```

**Förklaring:**
- `\d{4}` – fyra siffror (år)
- `-` – bindestreck
- `\d{2}` – två siffror (månad)
- `-` – bindestreck
- `\d{2}` – två siffror (dag)

**Mer strikt (valida månader och dagar):**
```regex
\b\d{4}-(0[1-9]|1[0-2])-(0[1-9]|[12]\d|3[01])\b
```

---

## 4 – Regex för pengavärde i kronor

**Format:** Siffror (med eventuell decimal), följt av " kr".
Exempel: `"200 kr"`, `"12,50 kr"`, `"0,35 kr"`

```regex
\b\d+(?:,\d{2})?\s*kr\b
```

**Förklaring:**
- `\b` – ordbräddsgräns
- `\d+` – minst en siffra (heltalsdelen)
- `(?:,\d{2})?` – valfri decimaldel med exakt 2 decimaler (t.ex. ",50")
- `\s*` – valfritt mellanslag
- `kr` – valutaenhet

**Test:**
- ✅ `"200 kr"` → matchar
- ✅ `"12,50 kr"` → matchar
- ✅ `"0,35 kr"` → matchar
- ❌ `"12.50 kr"` → matchar inte (punkt istället för komma i svenska format)

---

## 5a – Enkel e-postadress

**Regler:**
- Användarnamn: bokstäver, siffror, `.` och `-`
- Server: bokstäver, siffror, `.` och `-`
- Domän: bokstäver och siffror

```regex
[a-zA-Z0-9.\-]+@[a-zA-Z0-9.\-]+\.[a-zA-Z0-9]+
```

**Förklaring:**
- `[a-zA-Z0-9.\-]+` – användarnamnet (bokstäver, siffror, punkt, bindestreck)
- `@` – @-tecknet
- `[a-zA-Z0-9.\-]+` – servernamnet
- `\.` – punkt (escapet eftersom punkt annars är wildcard)
- `[a-zA-Z0-9]+` – domänen (t.ex. "com", "se", "org")

**Test:**
- ✅ `"haidar@example.com"` → matchar
- ✅ `"first.last@my-server.se"` → matchar
- ❌ `"ingen@"` → matchar inte (saknar domän)
- ❌ `"@bare.com"` → matchar inte (saknar användarnamn)

---

## 5b – Komplett e-postadress (RFC-standard)

Baserat på RFC 5321/5322-specifikation:

```regex
(?:[a-zA-Z0-9!#$%&'*+/=?^_`{|}~-]+(?:\.[a-zA-Z0-9!#$%&'*+/=?^_`{|}~-]+)*)
@
(?:[a-zA-Z0-9](?:[a-zA-Z0-9-]{0,61}[a-zA-Z0-9])?\.)+[a-zA-Z]{2,}
```

**Nyckelskillnader mot 5a:**
- Tillåter fler specialtecken i användarnamnet (`!#$%&'*+/=?^_`{|}~`)
- Punkt i användarnamnet är tillåten men *inte* i början, slutet eller dubbel
- Domänlablar har max 63 tecken vardera
- TLD (toppdomänen) måste vara minst 2 bokstäver

**Notering:** En komplett RFC-korrekt regex är extremt komplex. I praktiken
används ofta ett enklare regex kombinerat med faktisk DNS-uppslag för validering.
