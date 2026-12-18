# Maandelijkse AI-check (gratis, ±30 min)

> **Automatisch sinds 17 dec 2026 — je hoeft niets te doen.** reviewell.com stelt deze 10 vragen elke maandag om 05:00 UTC (06:00 Belgische tijd) aan ChatGPT (gpt-5.4-mini + web search), Gemini (gemini-3.6-flash + Google Search) en Perplexity (sonar), via de Vercel AI Gateway. Sinds 18 dec komen daar 3 wereldwijde vragen bij zonder land (W1–W3, gezocht vanuit de VS), dus 13 vragen × 3 systemen = 39 antwoorden per week. Per antwoord: genoemd/geciteerd, welke reviewell.com-pagina, top-bronnen. Opslag: Supabase-tabel `ai_visibility_checks`; resultaat deze week vs vorige week staat in de maandagmail (SEO-rapport). Code: `reviewell-removal` `lib/aiVisibility.ts` (daar staan ook W1–W3), cron `/api/cron/ai-visibility`. Kost ±€2 per maand.
> **Nulmeting 17 dec 2026:** 30 antwoorden, 0× genoemd, 0× geciteerd. Meest geciteerd: support.google.com, onlinereputation.services, truereview.co, remove-review.com, netclearer.eu, youtube.com.
> De API-antwoorden zijn een benadering van de apps (geen geheugen, geen login, locatie BE). Het **AI-overzicht van Google** zit er niet in (daarvoor bestaat geen gratis API). Doe de handmatige check hieronder daarom één keer per kwartaal als steekproef in de echte apps: januari, april, juli en oktober.

Meet elke maand of ChatGPT, Gemini en Google (AI-overzicht) Reviewell **noemen** of **citeren** bij de vragen die klanten echt stellen. Profound meet alleen de VS; dit meet jouw markt.

## Wanneer
De eerste werkdag van de maand. Eerste meting: **januari 2027** (nulmeting, vóór de gids effect kan hebben). Tweede: februari.

## Hoe (elke keer hetzelfde, anders zijn de cijfers niet vergelijkbaar)
1. Open een **privévenster** (Chrome: Cmd+Shift+N). Niet ingelogd, zodat je geschiedenis niet meetelt.
2. Gebruik deze drie systemen:
   - **ChatGPT**: chatgpt.com (zonder inloggen, of met een account zonder geheugen).
   - **Gemini**: gemini.google.com.
   - **Google**: google.be. Noteer het AI-overzicht bovenaan. Is er geen, dan vul je `geen` in.
3. Plak elke vraag uit `prompts.csv` **letterlijk**, één per nieuw gesprek.
4. Noteer per antwoord één regel in `log.csv`:
   - `named`: `ja` als Reviewell in de tekst staat, anders `nee`.
   - `cited`: `ja` als een link of bron naar reviewell.com verwijst, anders `nee`.
   - `our_url`: welke reviewell.com-pagina geciteerd werd (leeg als geen).
   - `top_named`: de eerste 1–3 bedrijven die genoemd worden.
   - `top_cited`: de eerste 1–3 geciteerde websites.
5. Draai daarna `python3 summary.py`. Het toont per maand hoe vaak Reviewell genoemd en geciteerd werd, per systeem en per vraag.

Tip: plak de vraag en het volledige antwoord ook in `answers/2027-01/` als je iets opvallends ziet. Dat hoeft niet altijd.

## Wat is succes?
1. Eerst: reviewell.com wordt **geciteerd** bij de hoe-doe-ik-het-vragen (E2, E5, N1, N3, N5), want daar staat nu de gids.
2. Daarna: Reviewell wordt **genoemd** bij de welke-dienst-vragen (E1, E4, N2, N4).
