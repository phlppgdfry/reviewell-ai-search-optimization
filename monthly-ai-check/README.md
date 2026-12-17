# Maandelijkse AI-check (gratis, ±30 min)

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
