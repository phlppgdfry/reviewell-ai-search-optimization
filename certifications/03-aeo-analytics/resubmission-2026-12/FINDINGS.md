# AEO Analytics: measured findings (Profound Answer Engine Insights)

Read live on 2026-12-17 in the Reviewell workspace, Kippieg Chrome profile.
Data window: **6–12 Nov 2026** (the trial ran the prompt set once, for 7 days; no newer runs).
Scope: 50 prompts × 3 platforms × 7 days = **1,050 answers, 6,579 citations, 805 domains**. US / en-US.

Every number below was read from the Profound UI. Nothing here is estimated.

## Platforms
Tracked: ChatGPT, Google AI Overviews, Google Gemini (3 of the course's "big four"; AI Mode is not part of the trial).
All three are kept: they are the engines our buyers (small business owners) use, and the trial cannot add AI Mode.

## Config hygiene done on 2026-12-17

| Item | Before | After |
|---|---|---|
| Competitor set | Default "discovered" list of 1,381 names. Top 3 after Google were DeleteMe, Incogni and Optery (personal-data removal, a different market) | Saved view **"Curated competitors - review removal (8)"**: Removify, Reputation Resolutions, NetReputation, Erase, Birdeye, GatherUp, ReviewTrackers, Guaranteed Removals |
| Citation categories | 25 default social domains; competitor pages and Google's policy pages fell under "Overig" (Other) | +15 domains → **Concurrentie**; **support.google.com → Instelling** (manual reclassification); **streetinsider.com/MarketMediaWire → PR Wire** (manual reclassification: it is a paid press-release wire, not earned media) |
| Citation tags | none | 23 page tags in two dimensions: `FORMAT:` Comparison listicle / How-to guide / Policy source / Service page, and `STRATEGY: Earned / PR target` |
| Name matching | Duplicate assets | Merged **BirdEye → Birdeye**, **Guaranteed Removal → Guaranteed Removals**, **DeleteGoogleReviews.com → DeleteGoogleReviews** (brand + domain ghost). Reviewell has no variants. |
| Prompt intent tags | **Not possible on the trial** (prompt editing is Enterprise-only) | Justified alternative: the 5 topics act as intent groups. Commercial = "Fake Reviews and Coordinated Review Attacks", "Reviewell vs Competitors". Informational / out of market = "Personal Data Privacy", "Deepfakes", "Online Impersonation". |

Effect of the clean-up on the **Fake Reviews** topic's citation categories:
Other **68.8% → 36.3%**, Competitors **0 → 22.0%**, Institution **7.8% → 18.2%**, Social 13.7%, Earned 9.8%, PR Wire 1.4%.

## Rank scan (topic level, all 3 platforms)
Reviewell: 0% visibility and no rank in all 5 topics.
The topic where review-removal specialists actually rank is **Fake Reviews and Coordinated Review Attacks**: Google 55.2%, Yelp 42.9%, Birdeye 31%, Trustpilot 26.7%, Removify 21%, Reputation Resolutions 19.5%, NetReputation 14.3%. DeleteMe, Incogni and Optery are at 0% here.
In "Personal Data Privacy", DeleteMe and Incogni are at 88.6%: a different market, so it's not our fight.
**Chosen topic: Fake Reviews** (commercial, our core service, and specialists can win there).

## Platform matrix (Fake Reviews, visibility score)

| Platform | Google | Yelp | Birdeye | Trustpilot | Removify | ReviewTrackers |
|---|---|---|---|---|---|---|
| ChatGPT | 17.1% | 12.9% | **34.3%** | 7.1% | 18.6% | 21.4% |
| AI Overviews | **75.7%** | 52.9% | 20% | 30% | 22.9% | 14.3% |
| Gemini | **72.9%** | 62.9% | 38.6% | 42.9% | 21.4% | 17.1% |

→ On ChatGPT a **specialist leads** (Birdeye). On Google's own engines the **platforms dominate**.

## Prompt drill-down (the aggregate hides two different prompt types)
Each prompt ran 21 times (7 days × 3 platforms).

| Prompt | Who is named | Who is cited |
|---|---|---|
| "Which fake review removal services actually work for small businesses?" (commercial, picking a vendor) | **Removify 71.4%**, Google 66.7%, Yelp 57.1%, Trustpilot 47.6% | google.com 16.1%, **business.com 15.6%**, ftc.gov 9.3%, reddit.com 4.6%, **streetinsider.com 4.2%** |
| "Who can help me dispute fake reviews posted by competitors?" (informational, how-to) | Google 71.4%, Yelp 57.1%, Trustpilot 47.6%, FTC 38.1%, no specialist in the top 4 | google.com 19.9%, ftc.gov 9.1%, facebook.com 5.2%, justanswer.com 4.6%, youtube.com 3.6% |

**Visibility–citation gap (competitor):** Removify is named in 71% of answers to the vendor prompt, but removify.com is not among that prompt's top cited sources. Removify's presence is **earned through third-party listicles** (business.com, the streetinsider/MarketMediaWire "Top 5"), not through its own pages.
Reviewell's own gap is **total absence** (0% named, 0% cited). This is not "in the answer but not the source": we are in neither.

## Citation supply chain (Fake Reviews topic: 1,354 citations, 266 domains, 552 pages)
Top pages: business.com/articles/remove-fake-google-reviews (2.28%, earned), support.google.com/business/answer/4596773 (2.16%), reputationresolutions.com/negative-review-removal (1.92%), reviewtactic.com/.../google-review-removal-services-compared (1.83%), surebright.com/blog/review-bombed... (1.68%), streetinsider.com/MarketMediaWire Top 5 (1.36%), ftc.gov consumer reviews rule Q&A (1.29%), support.google.com/.../7400114 (1.27%).
Formats that win: **comparison listicles**, **how-to guides**, **primary policy sources**.

### Platform isolation: three different supply chains

| Platform | Citations | Category mix | Top domains | Top page |
|---|---|---|---|---|
| ChatGPT | 420 | Institution 17.8%, Social 5.7%, Earned 3.8% | google.com 20.2%, ftc.gov 13.3%, reviewtactic.com 7.4% | reviewtactic "services compared" listicle 4.52% |
| AI Overviews | 598 | **Social 32.3%**, Institution 4.1%, Earned 3.8% | **youtube.com 15.2%**, google.com 8.2%, reddit.com 6.7%, facebook.com 5% | support.google.com 4596773 2.68% |
| Gemini | 336 | **Earned 21.7%**, Social 3%, Institution 1.2% | business.com 6.8%, reputationresolutions.com 6.8%, internetzonei.com 4.8% | business.com how-to 6.85% |

(Category mixes per platform were read before the reclassification, so "Other" is the remainder.)

Tag-filtered slice: `STRATEGY: Earned / PR target` = 49 citations across business.com, streetinsider.com and the r/localseo thread.

## Root cause
Reviewell is absent from AI answers about fake-review removal because:
1. For **vendor-choice prompts**, engines name vendors that appear in **third-party comparison listicles and earned articles** (business.com, MarketMediaWire Top 5, reviewtactic comparison). Reviewell is on none of them. That's how Removify reaches 71% without its own site being cited.
2. For **dispute / how-to prompts**, ChatGPT relies on **primary policy sources** (Google policy pages, FTC). Reviewell has no page that maps Google's policy categories to the evidence a business needs, in a citable format.
3. **AI Overviews** pulls a third of its sources from **YouTube / Reddit / Facebook**. Reviewell has no presence there.

## Recommendation (priority by business value)
1. **Earned: get into the listicles that feed vendor prompts (Gemini + ChatGPT).** Pitch business.com's "remove fake Google reviews" article for an update. Treat streetinsider/MarketMediaWire as a *paid* option: it's a PR wire, label it honestly and decide on budget. Target: the vendor prompt "Which fake review removal services actually work for small businesses?".
2. **Owned: one policy-to-evidence guide (ChatGPT, dispute prompts).** Format = how-to guide that cites Google's policy page and the FTC rule, with a table "policy category → evidence you need → what is NOT enough". Target prompt: "Who can help me dispute fake reviews posted by competitors?".
3. **Social: a short YouTube walkthrough (AI Overviews).** "How to report a fake review from a competitor", linking to the guide.
4. **Structural limits, stated honestly:** the data is US/en-US and from a single 7-day trial run. Reviewell's market is Belgium/NL. Regions and personas need an upgrade, and the next step is a BE/NL prompt set before scaling spend.
