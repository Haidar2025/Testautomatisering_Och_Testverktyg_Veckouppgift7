"""
Kapitel 4 – E2E-tester med Playwright för Agile Helper

Webbplats: https://lejonmanen.github.io/agile-helper/

Testfilerna täcker alla fyra user stories:
  - US1: Sprint Planning  (Första-dagen)
  - US2: Daily Standup    (Mitt-i-sprinten)
  - US3: Sprint Review    (Sista-dagen)
  - US4: Sprint Retrospective (Sista-dagen)

Kör med: pytest tests/ -v
"""

import re

from playwright.sync_api import Page, expect

# Gemensam bas-URL – återanvänds i alla tester
BASE_URL = "https://lejonmanen.github.io/agile-helper/"


# ---------------------------------------------------------------------------
# User Story 1 – Sprint Planning (Första dagen)
# ---------------------------------------------------------------------------

def test_view_sprint_planning(page: Page):
    """
    US1: Som en ny teammedlem vill jag kunna läsa om Sprint Planning
    så att jag vet vad som händer på sprintens första dag.

    Scenario:
      1. Navigera till sidan
      2. Klicka på "Första"
      3. Klicka på knappen som innehåller "Sprint planning"
      4. Kontrollera att rubriken "Sprint planning" syns
    """
    # Steg 1 – Surfa till sidan
    page.goto(BASE_URL, timeout=5000)

    # Steg 2 – Klicka på dag-knappen "Första"
    first_btn = page.get_by_role("button").get_by_text("Första")
    first_btn.click()

    # Steg 3 – Hitta och klicka på mötes-knappen "Sprint planning"
    sp_button = page.get_by_role("button").get_by_text(
        re.compile("Sprint planning", re.IGNORECASE)
    )
    expect(sp_button).to_be_visible(timeout=2000)
    sp_button.click()

    # Steg 4 – Explicit: rubrik "Sprint planning" ska synas i dialogen
    sp_heading = page.get_by_role("heading").get_by_text(
        re.compile("Sprint planning", re.IGNORECASE)
    )
    expect(sp_heading).to_be_visible(timeout=2000)


# ---------------------------------------------------------------------------
# User Story 2 – Daily Standup (Någonstans mitt i sprinten)
# ---------------------------------------------------------------------------

def test_view_daily_standup(page: Page):
    """
    US2: Som Scrum Master vill jag kunna se Daily Standup-frågorna
    så att jag kan leda mötet strukturerat.

    Scenario:
      1. Navigera till sidan
      2. Klicka på "Någonstans mitt i"
      3. Klicka på knappen som innehåller "Daily standup"
      4. Kontrollera att rubriken "Daily standup" syns
    """
    # Steg 1 – Surfa till sidan
    page.goto(BASE_URL, timeout=5000)

    # Steg 2 – Klicka på dag-knappen "Någonstans mitt i"
    middle_btn = page.get_by_role("button").get_by_text("Någonstans mitt i")
    middle_btn.click()

    # Steg 3 – Hitta och klicka på mötes-knappen "Daily standup"
    ds_button = page.get_by_role("button").get_by_text(
        re.compile("Daily standup", re.IGNORECASE)
    )
    expect(ds_button).to_be_visible(timeout=2000)
    ds_button.click()

    # Steg 4 – Explicit: rubrik "Daily standup" ska synas i dialogen
    ds_heading = page.get_by_role("heading").get_by_text(
        re.compile("Daily standup", re.IGNORECASE)
    )
    expect(ds_heading).to_be_visible(timeout=2000)


# ---------------------------------------------------------------------------
# User Story 3 – Sprint Review (Sista dagen)
# ---------------------------------------------------------------------------

def test_view_sprint_review(page: Page):
    """
    US3: Som produktägare vill jag kunna läsa om Sprint Review
    så att jag förstår hur teamet presenterar sitt arbete.

    Scenario:
      1. Navigera till sidan
      2. Klicka på "Sista"
      3. Klicka på knappen som innehåller "Sprint review"
      4. Kontrollera att rubriken "Sprint review" syns
    """
    # Steg 1 – Surfa till sidan
    page.goto(BASE_URL, timeout=5000)

    # Steg 2 – Klicka på dag-knappen "Sista"
    last_btn = page.get_by_role("button").get_by_text("Sista")
    last_btn.click()

    # Steg 3 – Hitta och klicka på mötes-knappen "Sprint review"
    # Observera: vi använder "Sprint review" men vill INTE matcha "Sprint retrospective"
    sr_button = page.get_by_role("button").get_by_text(
        re.compile(r"Sprint review(?! retrospective)", re.IGNORECASE)
    )
    expect(sr_button).to_be_visible(timeout=2000)
    sr_button.click()

    # Steg 4 – Explicit: rubrik som innehåller "Sprint review" ska synas
    sr_heading = page.get_by_role("heading").get_by_text(
        re.compile(r"Sprint review", re.IGNORECASE)
    )
    expect(sr_heading).to_be_visible(timeout=2000)


# ---------------------------------------------------------------------------
# User Story 4 – Sprint Retrospective (Sista dagen)
# ---------------------------------------------------------------------------

def test_view_sprint_retrospective(page: Page):
    """
    US4: Som ny teammedlem vill jag kunna läsa om Sprint Retrospective
    så att jag vet vilka frågor som ställs och hur sprinten utvärderas.

    Scenario:
      1. Navigera till sidan
      2. Klicka på "Sista"
      3. Klicka på knappen som innehåller "Sprint retrospective"
      4. Kontrollera att rubriken "Sprint retrospective" syns
    """
    # Steg 1 – Surfa till sidan
    page.goto(BASE_URL, timeout=5000)

    # Steg 2 – Klicka på dag-knappen "Sista"
    last_btn = page.get_by_role("button").get_by_text("Sista")
    last_btn.click()

    # Steg 3 – Hitta och klicka på mötes-knappen "Sprint retrospective"
    retro_button = page.get_by_role("button").get_by_text(
        re.compile("Sprint retrospective", re.IGNORECASE)
    )
    expect(retro_button).to_be_visible(timeout=2000)
    retro_button.click()

    # Steg 4 – Explicit: rubrik "Sprint retrospective" ska synas i dialogen
    retro_heading = page.get_by_role("heading").get_by_text(
        re.compile("Sprint retrospective", re.IGNORECASE)
    )
    expect(retro_heading).to_be_visible(timeout=2000)


# ---------------------------------------------------------------------------
# Smoke-test – sidan existerar och har rätt titel
# ---------------------------------------------------------------------------

def test_page_has_correct_title(page: Page):
    """
    Smoke-test: Kontrollera att sidan laddas och har rätt titel.
    Det här testet körs alltid först för att snabbt fånga om sidan är nere.
    """
    page.goto(BASE_URL, timeout=5000)
    expect(page).to_have_title(re.compile("agile", re.IGNORECASE), timeout=2000)
