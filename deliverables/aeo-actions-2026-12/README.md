# AEO-acties december 2026: van meting naar uitvoering

Gebaseerd op de Profound-meting van 6–12 nov 2026 (VS/Engels): Reviewell wordt niet genoemd en niet geciteerd. Zie `certifications/03-aeo-analytics/resubmission-2026-12/FINDINGS.md`.

| # | Actie | Doelvraag | Status |
|---|---|---|---|
| 1 | In de bronnen komen (earned / paid) | "Which fake review removal services actually work…?" | Pakket klaar: `01-earned-media.md`. **business.com-artikel is gesponsord door Erase.com.** Mail aan de redacteur klaar, niet verstuurd. |
| 2 | Gids: welk bewijs Google per regel nodig heeft | "Who can help me dispute fake reviews posted by competitors?" | **LIVE 17 dec 2026** (reviewell-removal main `789d066`, `43fcd2c`) |
| 3 | YouTube-video voor AI Overviews | idem, AI Overviews | Kanaal **@REVIEWELL** bestaat (in `sameAs` sinds 18 dec). Geanimeerde video (EN/NL/FR/DE) gebouwd in `reviewell-removal/video/evidence.html`; de stemmen wachten op een nieuwe gcloud-login. |

## Actie 2: wat er live staat
- **EN:** https://www.reviewell.com/resources/dispute-fake-google-reviews-from-competitors
  - 7 stappen (HowTo-schema) en FAQ-schema op de vraag "Who can help you dispute fake Google reviews posted by a competitor?".
  - Echte `<table>`: Google-regel → bewijs dat helpt → op zich niet genoeg. Zes regels: Rating Manipulation/conflict of interest, Fake Engagement, Off-topic, Offensive content, Personal information, Harassment.
  - Secties: de procedure van Google (Reviewbeheertool, eenmalig beroep, max. 10 reviews), wie kan helpen, de EU DSA-route, de FTC-regel als context, wat je niet moet doen.
- **NL:** https://www.reviewell.com/nl/gidsen/concurrent-valse-google-review-verwijderen, herschreven met dezelfde tabel, juiste stappen en een FAQ "Wie kan me helpen…?".
- `llms.txt`: link plus een kort antwoord. Sitemap, en hreflang EN↔NL.
- IndexNow-ping verstuurd (200, 187 URL's) naar Bing en partners.
- Bronnen: Google Maps-contentbeleid (support.google.com/contributionpolicy/answer/7400114), Google Bedrijfsprofiel melden/beroep (support.google.com/business/answer/4596773), FTC Q&A Consumer Reviews Rule (in werking 21 okt 2024).

## Wat jij nog moet doen
1. **Mail aan business.com** versturen vanuit info@reviewell.com (tekst in `01-earned-media.md`).
2. **Budget beslissen:** gesponsorde vermelding op business.com en/of een PR-wire-persbericht. Offertes opvragen, altijd als betaald labelen.
3. **YouTube-kanaal** aanmaken, video opnemen met je eigen stem (`03-youtube-video.md`) en mij de links sturen.
4. **Google Search Console:** voor beide gids-URL's "Indexering aanvragen".
5. **LinkedIn-post** op de bedrijfspagina met de bewijstabel (één afbeelding van de tabel plus de link).

## Mogelijke vervolgstappen

### Kan ik meteen doen (zeg welke)
- **Franse en Duitse versie** van de gids (/fr/guides, /de). Brussel, Wallonië en Duitstalige klanten.
- **De dunne Engelse gids** "How to Assess a Fake Google Review" (4 korte punten) uitbreiden of laten doorverwijzen naar de nieuwe gids, zodat ze niet met elkaar concurreren.
- **Gratis maandelijkse AI-check zonder Profound:** een vaste lijst van 10 vragen (EN + NL/BE) en een logbestand. Jij plakt de vragen in ChatGPT, Gemini en Google en noteert of Reviewell genoemd of geciteerd wordt. Zo meet je toch iets voor je markt.
- **Persbericht** (voor de PR-wire-optie) over de gratis bewijstabel, eerlijk en zonder "top 5".
- **Video in de gidsen zetten** met VideoObject-schema, zodra de YouTube-link er is.
- **Audio-uitleg** voor de nieuwe gids, zoals de andere gidsen hebben (nu verborgen omdat er geen bestand is).

### Vraagt een beslissing of een account
- **BE/NL-vragenset in Profound:** vereist een betaald plan of credits (regio's zitten niet in de trial). Dat is de belangrijkste meting, want alle cijfers hierboven gaan over de VS.
- **Echte klantreviews voor Reviewell zelf** op Trustpilot en Google. AI-systemen kijken ook naar de reputatie van de dienstverlener. Vraag het aan alle afgeronde klanten, niet alleen aan tevreden klanten: selectief vragen mag niet volgens Google.
- **Agent Analytics** (token staat sinds 17 dec): over een week kijken welke AI-crawlers de nieuwe gids bezoeken.

## Opnieuw meten
Over 4–6 weken (eind januari 2027) de twee doelvragen opnieuw stellen. Succes betekent eerst dat reviewell.com **geciteerd** wordt bij de dispute-vraag (ChatGPT), en pas daarna dat Reviewell **genoemd** wordt bij de vendor-vraag.

## Update 18 dec 2026
- Gids nu in **4 talen**: FR `/fr/guides/faux-avis-google-concurrent-preuves` (nieuw), DE `/de/ratgeber/wettbewerber-fake-google-bewertung-loeschen` (met tabel). Eén taalgroep voor de vier versies (`lib/guide-groups.ts`). Main `0a6f31a`.
- De oude EN-gids `/resources/how-to-report-a-fake-google-review` beantwoordt nu een eigen vraag ("is deze review nep?") en verwijst door naar de bewijsgids.
- **Maandelijkse AI-check:** `monthly-ai-check/`, met 10 vragen (5 EN, 5 NL), `log.csv` en `summary.py`. Sinds 17 dec 2026 draait dezelfde check automatisch elke maandag (plus 3 wereldwijde vragen sinds 18 dec; nulmeting 0/30); de handmatige check is nu een steekproef per kwartaal, eerste in januari 2027.
- **Platforms en prijzen:** `02-platforms-free-and-paid.md`.

## Published (18 Dec 2026)
| Where | What | Link |
|---|---|---|
| YouTube @REVIEWELL | Evidence video EN / NL / FR / DE | https://youtu.be/nPdMOEMHLCc · https://youtu.be/hiSx5sDQxsw · https://youtu.be/xP4bemiz--I · https://youtu.be/aOAKXyQ-ZuA |
| Medium | "We analysed 210 AI answers about fake reviews" (with table image + EN video) | https://medium.com/@info_37363/we-analysed-210-ai-answers-about-fake-reviews-d469a06ee1f3 |
| Google Business Profile | Update linking to the guide | (on the profile) |
| openPR | Press release, submitted 18 Dec; goes live after moderation (business hours) | link follows by email |
| LinkedIn EN / NL | Articles, posted 18 Dec | (on Philippe's profile) |

Check in the monthly AI check (January 2027) whether any of these are cited.
