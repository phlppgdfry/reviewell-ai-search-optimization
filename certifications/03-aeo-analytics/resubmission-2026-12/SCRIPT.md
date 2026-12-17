# AEO Analytics: recording script (target 11–13 min, live in Profound)

**Why the first attempt failed (33%):** one static slide read aloud for 5 minutes. The graders never saw the tool being used. Every criterion scored 1/3 for that reason.

**This time:** record your screen **inside Profound** the whole way through, and click while you talk. All numbers below are real, from the workspace (see `FINDINGS.md`). The config clean-up has already been done (17 Dec). In the video you **show and explain** it, you don't need to redo it.

## Before recording
1. Chrome **Kippieg** profile → platform.tryprofound.com → Analytics → *Inzichten in answer engines* (Answer Engine Insights).
2. Optional: switch the UI language to English (profile menu bottom left). That's nicer for English-speaking graders, but not required.
3. Date range: **Gehele periode** (whole period, 6–12 Nov). Close the Aim chat panel on the right if it gets in the way.
4. QuickTime → New Screen Recording, with your own microphone. Speak in English, freely, as an analyst ("I looked here because…").
5. Practise once without recording. Then record in one take; small slips are fine.

---

### 0:00–0:40 · Context (Visibility tab)
> "I'm Philippe from Reviewell. We help businesses get policy-violating Google reviews removed. This is our Answer Engine Insights workspace: 50 prompts, 3 platforms, one 7-day run in November, so 1,050 answers. Reviewell shows 0% visibility. Before I trust any number here, I'm going to clean the lens."

### 0:40–3:30 · Config hygiene (Settings, gear icon top right)
**Citation categories**
> Scroll to *Verwijzingscategorieën* (citation categories). "Out of the box, competitor pages and Google's own policy pages all landed in 'Other'. I added fifteen review-removal competitors as *Competitor*. Two manual reclassifications: support.google.com goes to *Institution*, because Google's policy pages are a primary source like the FTC. And this one: streetinsider.com/MarketMediaWire. It was labelled *earned media*, but it's a paid press-release wire, so I moved it to *PR Wire*. That matters, because one of our key findings runs through it."

**Citation tags**
> "I tag pages on two axes: FORMAT (comparison listicle, how-to guide, policy source, service page) and STRATEGY (earned or PR target). That lets me filter the supply chain with AND/OR later."

**Name matching**
> Type `DeleteGoogle` in the name-matching filter. "Brand variants create ghost mentions. DeleteGoogleReviews and DeleteGoogleReviews.com were two separate assets; I merged them. Same for BirdEye/Birdeye and Guaranteed Removal/Removals. I also checked our own name: Reviewell has no variants."

**Prompt tags (be upfront)**
> "On this trial, editing and tagging prompts is locked; it's an Enterprise feature. So my alternative is to use the five topics as intent groups. Two are commercial and core for us: Fake Reviews, and Reviewell vs Competitors. Three are informational or a different market: personal data, deepfakes, impersonation."

**Competitors**
> Back to Visibility → *Weergaven* (Views) → **"Curated competitors - review removal (8)"**. "The default competitor list was the auto-discovered one. Number two to four were DeleteMe, Incogni and Optery. Those remove personal data from broker sites. That's not our market. My curated set is the eight players that actually sell review removal or review defence."

### 3:30–4:00 · Platforms
> Open *Platforms*. "ChatGPT, AI Overviews and Gemini: three of the big four. AI Mode isn't in this trial. I keep all three, because these are the engines small business owners use."

### 4:00–5:00 · Rank scan by topic
> Clear the competitor view (*Filters resetten*), scroll to the matrix *Visibility-ranking*, rows = Topics. "Reviewell has no rank anywhere, so I read rank through the competitors. In Personal Data Privacy, DeleteMe and Incogni sit at 88%: different market, so not our fight. In **Fake Reviews and Coordinated Review Attacks**, the players are review specialists: Birdeye 31%, Removify 21%, Reputation Resolutions 19.5%, while DeleteMe is at zero. That's our core service, and specialists can rank there. So that's the topic I drill into."

### 5:00–6:00 · Platform matrix (extra dimension)
> Filter *Onderwerpen* (Topics) = Fake Reviews only. Matrix: rows → **Platforms**. "Same topic, split by platform. On ChatGPT a specialist leads: Birdeye 34%, ReviewTrackers 21%, Removify 19%. Google itself is only 17%. On AI Overviews and Gemini the platforms dominate: Google at 73–76%, Yelp 53–63%. So ChatGPT is where a specialist can win a position."

### 6:00–8:00 · Prompt drill-down
> Tab *Prompts*, expand Fake Reviews. "The topic aggregate hides two different kinds of question."
> Open **"Which fake review removal services actually work for small businesses?"**
> "This is someone picking a vendor. Removify is named in 71% of the 21 answers." Click *Citatiedeel* (citation share). "But look at who's cited: google.com, then **business.com at 15.6%**, and **streetinsider at 4.2%**: listicles. Removify's own site isn't in the top sources. That's a visibility-citation gap on the competitor's side: they're in the answer because *other people's* lists name them."
> Close it. Open **"Who can help me dispute fake reviews posted by competitors?"**
> "This is a how-to question. No specialist in the top four: Google 71%, Yelp, Trustpilot, the FTC. Citations: Google's policy pages 20%, FTC 9%. Completely different supply chain from the prompt above, even though they share a topic."

### 8:00–10:00 · Citation supply chain + platform isolation
> Tab *Verwijzingen* (Citations), topic = Fake Reviews. "1,354 citations, 266 domains. After my clean-up, the category bar reads: competitors 22%, institutions 18%, social 14%, earned 10%. Before, two-thirds was just 'Other'." Switch to *Pagina's* (Pages). "Winning formats: comparison listicles, how-to guides and primary policy pages."
> Platforms → *only* **ChatGPT**: "Institutions 18%, Google and FTC on top, plus the reviewtactic 'services compared' listicle as the number-one page."
> *only* **AI Overviews**: "Social is 32%. YouTube alone is 15%, plus Reddit and Facebook."
> *only* **Gemini**: "Earned media is 22%: business.com and the MarketMediaWire 'Top 5' list."
> "Three engines, three supply chains. One fix wouldn't cover them."

### 10:00–10:30 · Tag-filtered slice
> *Weergaven* (Views) → **"Fake reviews - earned / PR targets"**. "My STRATEGY tag isolates the three pages I could realistically get onto: business.com, the PR wire, and a Reddit thread in r/localseo. 49 citations in this topic, and on Gemini business.com alone is almost 7%."

### 10:30–12:30 · Root cause and recommendation (speak as the analyst)
> "Root cause: we're not in the answer *and* we're not a source. Vendor questions are decided by third-party comparison lists we're not on. How-to questions are decided by policy sources and a guide we don't have. And AI Overviews runs on YouTube and Reddit, where we have nothing."
> "Recommendation, in priority order:
> One, **earned**: get Reviewell into the business.com article and similar comparison lists. That targets the vendor prompt on Gemini and ChatGPT. The MarketMediaWire placement is paid PR; it's an option, but I'd label it honestly and weigh the budget.
> Two, **owned**: one policy-to-evidence guide, a how-to format that cites Google's policy and the FTC rule, with a table: policy category, the evidence you need, and what is *not* enough. That targets the dispute prompt on ChatGPT.
> Three, **social**: a short YouTube walkthrough for AI Overviews.
> And one structural limit: this is US English data from one trial week, and our market is Belgium and the Netherlands. So step zero, before spending, is a Belgian/Dutch prompt set."

---

## Check before submitting
- [ ] Profound is on screen the **whole time** (no static slides)
- [ ] Config shown before analysis: categories, 2 reclassifications, tags, name matching, curated competitors, and the prompt-tag limitation explained
- [ ] Full loop: platforms → rank → prompts → citations → platform isolation
- [ ] At least one extra dimension: platform matrix + tag-filtered view
- [ ] Root cause + recommendation with format, target and priority
- [ ] 5–15 min, your own voice
- [ ] Submit at university.tryprofound.com/certifications/aeo-analytics
