# Verified Profound status — updated 2026-12-17

## 17 December 2026 — Agent Analytics and brief follow-up

- **Account state (seen in the platform):** Reviewell workspace, getting-started checklist 4/5; the open step was *Agent Analytics installation*. AI features (Aim chat, agents) need a wallet: "Je organisatie heeft een wallet nodig om door te gaan". No credits were used or bought.
- **Why not the native Vercel route:** the Vercel team is on the Hobby plan; Profound's Vercel route is a Vercel Log Drain. Chosen instead: Profound's *Custom* log integration (`POST https://artemis.api.tryprofound.com/v1/logs/custom`, header `x-api-key`).
- **Built and live on www.reviewell.com** (reviewell-removal main `575973e`): `proxy.ts` sends one log line per public page request (including robots.txt, llms.txt, sitemap.xml) via `event.waitUntil`, only when `PROFOUND_LOG_TOKEN` is set. Private/token routes are never sent; human IPs are truncated, full IPs only for crawler user agents; the referrer is cut to its origin; only `utm_*`/`ref`/`source` query params are kept. Status code is always 200 (the proxy runs before routing). Public pages no longer run the Supabase session check. The privacy notice lists Profound (version 17 December 2026). 4 new tests; 629/629 tests pass; preview and production checked.
- **Activated 17 Dec 14:10–14:20 CET:** owner set `PROFOUND_LOG_TOKEN` (production) via `pbpaste | vercel env add`; production redeployed. `22b3716` writes a `[profound-agent-analytics]` warning to Vercel runtime logs when a send is rejected (status/error name only, never the token). Test requests (GPTBot UA on /, /pricing, /llms.txt, /robots.txt; a Safari visit with chatgpt.com referrer + utm_source) ran through the proxy (`serverless-middleware`) with no warning, so Profound accepted them. Profound's *Nu controleren* still said "Geen data ontvangen" right after; Profound states up to 24 h. Check again on 18 Dec.
- **Briefs follow-up:** of the 20 briefed URLs, 13 already had FAQPage schema after the December site work. The verified FAQs for `/what-we-cannot-remove` and `/how-we-assess-cases` are now live with FAQPage schema (`984a441`), reworded for the current pay-only-if-removed terms. Still without FAQ: /about, /contact, /engagement-policy, /services (their briefs have open business points). IndexNow sent for 186 URLs.
- **Google Analytics (GA4) connection:** not done. The site uses Vercel Web Analytics and no GA4; adding GA4 would need a cookie consent change.

# Earlier status — 2026-11-16

## Latest verified status — 16 November 2026

- **Credits:** all 48 existing credits available at resumption were spent. Final refreshed UI: **0 remaining, 100% used**. Observed sequence: 48 → 33 → 17 → 15 → 11 → 0. No purchase or upgrade. There is no verified per-tool ledger; saved-agent runs and chat/research credit use are distinct.
- **20 briefs finished and reread:** full cells, both NL/EN articles and the three reports were checked. Content status: 14 verified, 5 verified with restricted claims or removed process details, 1 partly verified manager/process row. The native [CSV export](./deliverables/reviewell-20-briefs-2026-11-16.csv) has 20 unique URLs, 17 columns, all 60 FAQ fields populated, max title 58 characters and max meta 154; [independent completeness check](./deliverables/briefs-export-verification-2026-11-16.json). These drafts have not been published as a complete content package on reviewell.com.
- **Business confirmation:** Philippe confirmed review removal from €99 excluding VAT, 20% discount from five reviews, urgent surcharge €49 before 15:00 for assessment/filing on business days, 14-day payment term, 30-day repost guarantee and no password sharing with optional Google manager access by agreement. These terms do not confirm prices for unrelated photo/video/profile/social services and do not guarantee a platform outcome. Full written guarantee terms and the manager process remain explicit gaps.
- **Profound records:** the [master index](https://platform.tryprofound.com/documents/01a1c3a6-e37f-73f0-9354-75c19897e82f) now says seven agents, with dated sources and real links. [Completion report](https://platform.tryprofound.com/documents/01a1e1d8-4ad6-7781-a886-f3d9eb608ebb), [publication package](https://platform.tryprofound.com/documents/01a1e4cd-e4aa-7db1-9984-742e010ad7ac) and [previous final QA](https://platform.tryprofound.com/documents/01a1dfa7-8c86-7782-8261-baae26ae70c1). The final QA ran 12m52s, corrected 11 cells and repaired content/FAQ issues. After credits ran out, direct editor actions restored the cost article's empty title and six NL/EN source links; persistence was checked after reload. The master index's final addendum records zero credits, live technical verification and the two earned diplomas without another AI run.
- **Existing native agents:** all six existing work-package agents have directly observed completed records; none was rerun. [Run verification](./deliverables/native-run-verification-2026-11-16.md).
- **New native agent:** private [Citation Opportunity Qualifier](https://platform.tryprofound.com/agents/a/564b6500-4c4c-4196-8f6f-427fab976322), no schedule/trigger. [One real test](https://platform.tryprofound.com/agents/a/564b6500-4c4c-4196-8f6f-427fab976322/chats/c/2fe3dd0e-0361-45b4-8b18-a39cc0d26199) completed in 2m00s; eight NL/BE sources, [Sheet](https://platform.tryprofound.com/sheets/s/01a1e4db-1ff2-7a53-9656-50b41afa94b8) and [Doc](https://platform.tryprofound.com/documents/01a1e4db-5277-7522-9ea8-9a7b645c9f3d). This is prospective web research, not measured AI citations. It has no persistent memory; deduplication requires an actual previous Sheet. Some source text was truncated; absence in a read portion does not establish absence across an entire page. [Evidence](./deliverables/citation-qualifier-run-2026-11-16.md).
- **Technical website fix live:** production source was matched through the existing Vercel CLI login to the exact base commit 15036ec. [PR #3](https://github.com/phlppgdfry/reviewell-removal/pull/3), merge 13be514, production READY, then [independent live verification](./deliverables/technical-production-verification-2026-11-16.md): all 66 sitemap pages return direct 200 on www and have matching self-canonicals; About/Contact, robots sitemap and Bruges in both llms files are correct. Build, 22 relevant checks and the complete GitHub CI including browser tests passed. [Before-fix evidence](./deliverables/technical-verification-2026-11-16.md) is retained.
- **Website claim corrections live:** [PR #4](https://github.com/phlppgdfry/reviewell-removal/pull/4), merge 9309d0d, production READY and [independently verified](./deliverables/website-claims-production-verification-2026-11-16.md) on eight representative pages, both llms files and the expanded extortion-helper panel. Missing-record evidence, removal promises, optional manager access and business-day urgency are qualified. Confirmed prices/fees/guarantee and consumer-withdrawal text were preserved. Final source passed typecheck, all 326 unit tests and 33 browser checks; Vercel preview passed.
- **Certifications verified:** [AEO Foundation](https://university.tryprofound.com/diplomas/08c0cfe5-4bea-4843-a9d7-46adcc2de92f) and [Agent Engineering](https://university.tryprofound.com/diplomas/247c8455-46b8-4af5-8462-a0ba0e37813a) are valid issuer diplomas for Philippe Godfroy, issued 9 November 2026 and valid through 9 November 2027. Marketing Engineering and AEO Analytics have receipt emails from 8 November; no results found in the targeted info@reviewell.com search. Marketing's email states results within 14 days, a window ending 22 November. [Evidence](./deliverables/certification-verification-2026-11-16.md). The old JSON import failure concerns that artifact, not the validity of an earned credential. Partner status remains unconfirmed.
- **Measurement limits:** the trial category is US/en-US and cannot configure a real BE/NL baseline. No BE/NL visibility measurement was executed. Citation Watchlist was not created. Agent Analytics has a registered domain without measured data; GA4 is not connected. External pages omitting Reviewell are distinct from AI citing Reviewell without naming it. Comparisons with an unrecoverable historical citation window omit numeric citation counts.
- **API/MCP limits:** the actual signed-in Kippieg Chrome session was used for live platform work. Official MCP tools were not exposed as an authenticated data call in this Codex session. A fresh CLI check reports no API credentials and offline benchmark mode; the MCP endpoint is reachable and returns 401 to an unauthenticated health check. The public prototype is not a live Profound bridge.
- **Useful unused functions:** [prioritized feature roadmap](./deliverables/PROFOUND_NEXT_FEATURES_2026-11-16.md), based on the native template menu and current documentation. These recommendations are not claimed as configured or executed.

The remaining sections preserve the earlier 9 November evidence and its original dates.

This record supersedes earlier claims that a local strategy automatically activated platform monitoring.

## Actual platform work

- Created **Reviewell — AEO Growth & Evidence** in the signed-in Reviewell workspace.
- Project: https://platform.tryprofound.com/projects/p/95bfc884-a9fa-45db-8f90-f366ee349b07
- Research chat: https://platform.tryprofound.com/projects/p/95bfc884-a9fa-45db-8f90-f366ee349b07/c/27d80091-adba-4840-ae17-92762f1993bd
- Requested a sourced baseline, ten prioritized gaps, NL/EN homepage and FAQ drafts, a 30-day plan and an account-capability assessment.
- The live UI showed Profound retrieving baseline prompts, visibility and citations, reading the GitHub repository and Reviewell pages, and researching plan limits.
- Verified created baseline document: https://platform.tryprofound.com/documents/01a1c285-7532-75d3-9717-24335269dd49
- Verified created brand-visibility Sheet: https://platform.tryprofound.com/sheets/s/01a1c285-8794-7491-989a-8c8694ef8f46
- Verified created gap-analysis document: https://platform.tryprofound.com/documents/01a1c286-204f-7800-bc4b-b65bf107af72
- Verified completed research package: five Docs and four Sheets, visible in the project chat.
- NL/EN homepage answer block and eight FAQs: https://platform.tryprofound.com/documents/01a1c287-13e1-75c2-bbd1-bb57fb3a8017
- 30-day plan with 18 tasks: https://platform.tryprofound.com/documents/01a1c287-19a6-7a23-802d-9a1267332917
- Account limitations: https://platform.tryprofound.com/documents/01a1c287-88b7-7543-8331-ac6db21788d6
- The baseline document reports 0% Reviewell visibility and zero reviewell.com citations for 2026-11-06 through 2026-11-08 Eastern Time. Scope: 50 en-US/US prompts, ChatGPT, Gemini and Google AI Overviews. Only 14 prompts concern review removal. This is not a BE/NL measurement or a trend.
- Starting balance displayed: **97 trial credits**. Authorized task limit: up to 90 existing credits, no purchase or upgrade. This is not evidence that 90 credits have been spent.

## Access and tooling

- `codex mcp login profound` completed successfully with OAuth for the configured endpoint `https://mcp.tryprofound.com/mcp`.
- This confirms login, not a successful data-tool call in this Codex session. A fresh session may be needed to expose the tools.
- The local `profound` CLI and both SDK packages are installed. CLI status reports no API credentials and offline benchmark mode. Browser login and MCP OAuth do not automatically authenticate this custom CLI.
- Never request a password or API secret in chat. Use the service's supported OAuth or secure local credential workflow.

## Limits and unverified claims

- **Actual import test:** `certifications/04-agent-engineering/reviewell-autonomous-aeo-agent.json` was rejected by Profound: `nodes.0.type: Invalid input`. It is an architecture proposal, not a valid platform export. Local rubric checks do not establish importability or certification readiness.
- Replacement native agent **Reviewell AEO Evidence Monitor** was created and saved in Profound: https://platform.tryprofound.com/agents/a/c67a323b-5596-4568-b619-167f533e9b47 . It has two optional inputs, 12 execution steps, Profound tools, project-document context, and Doc/Sheet outputs. No scheduled trigger is configured.
- First actual test run: https://platform.tryprofound.com/agents/a/c67a323b-5596-4568-b619-167f533e9b47/chats/c/5277755c-af91-4412-a534-44d3f2dcf796 . Started manually using default inputs and visibly **completed in 4m14s**, producing a report and an action Sheet.
- Test report: https://platform.tryprofound.com/documents/01a1c28f-72b5-77b1-9681-00fb0d6ef9b4 . The run contains an 8-prompt relevant cohort and a separate 10-prompt comparison-topic cohort. A topic label alone does not establish branded status. The saved agent instructions were corrected to classify future runs from actual brand names in prompt text; no data was rerun for this correction.
- Ending displayed balance after this test: **95 remaining credits**, down from 97 at session start. This balance change is verified; attributing each credit to an individual action would require the usage ledger.
- The UI displayed 96 remaining credits before the test (starting balance 97).
- Additional created document with 20 NL/EN BE/NL/EU prompts: https://platform.tryprofound.com/documents/01a1c28b-7ede-7cb0-a9f7-3486046d0213 . This is a prepared prompt set, not activated tracking.
- The existing platform chat **Prompts Audit en Optimalisatie** reported 50 active US prompts across ChatGPT, Gemini and AI Overviews, 0% Reviewell visibility for its stated short date range, and trial restrictions on editing tracked prompts. Treat this as the earlier analysis, not a new EU baseline.
- The 22-prompt JSON/CSV is a proposal, not a confirmed platform import. The tier credit breakdown is not verified pricing.
- `npm run strategy` now only prints the local proposal; it no longer writes planned monitoring counts into persistent measurement baselines or claims platform synchronization.
- The local audit's 100/100 is a custom checklist score, not a Profound certification, Google endorsement or measured visibility result.
- Certification submission records are not proof of approval or earned diplomas. No certificate or partner status should be claimed without issuer confirmation.

## Scope

Focus: reviewell.com and evidence-led Google review removal for European B2B clients, especially Belgium and the Netherlands. RingSizer and Mirror Mate are outside this task. Drafts stay in Profound until their factual claims are reviewed before publication.
