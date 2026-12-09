# Marketing Engineering: resubmission script (target 10–11 min)

**Why the first attempt failed (60%):** the video was one static slide for five minutes, and the narration stopped after ~90 seconds. The decomposition scored 3/3; everything else lost points because nothing was shown or explained live.

**What changes now**
- You speak the whole time, in your own voice, over a screen share.
- The depth path is **"agent plan"** (sketch), not "agent demo". The plan is judged on detail, variable names and traps, and it does not need credits. Slide 7 shows the slice that already runs as extra proof.
- There is a 30-second explanation for a manager, with no jargon.

## Recording setup (Dutch: opnemen)

1. Open `slides.html` in Chrome, full screen (⌘⇧F). Use → / ← to move between slides.
2. In a second tab, open the Profound agent **Citation Opportunity Qualifier** and its completed run (the links are in `deliverables/citation-qualifier-run-2026-11-16.md`), signed in to the Kippieg profile.
3. Record with QuickTime: File → New Screen Recording, with the microphone set to your own mic. Face cam is optional.
4. Talk freely. The text below is a guide, not something to read word for word. Reading it aloud sounds like homework, and the rubric explicitly marks that down.
5. Check the length is between 5 and 15 minutes, upload it, and submit at `university.tryprofound.com/certifications/marketing-engineering-concepts`.

**Fill these in before recording (only you know them):** `[CASES_PER_WEEK]`, `[MINUTES_PER_CASE]`.

---

### 0:00–0:45 · Slide 1: hook
> "I'm Philippe, I run Reviewell in Belgium. Businesses come to us when they have a Google review they believe breaks Google's rules. We assess it and file it. I handle roughly [CASES_PER_WEEK] of these a week. I picked this workflow because when I actually watched myself do it, I found a step that should exist and never does: every case teaches us an answer that other business owners are looking for, and we throw it away."

### 0:45–2:00 · Slide 2: why this one
> "I looked at four recurring workflows. Invoicing is weekly, but it's mostly rules, so automating it saves time and nothing new becomes possible. Status updates are already solved: every case gets a status link. The monthly blog is low complexity and the content is generic. That's the real problem, because it isn't connected to the questions people actually ask. Case intake is every week, it's the most complex, and it's the only one where systemising it creates something new: a stream of real, specific answers. That's why I chose it. The blog problem gets absorbed into it."

### 2:00–4:00 · Slide 3: surface vs real
> "If you asked me in a meeting, I'd say three steps: the client sends the review, we check the policy, we file. When I actually followed one case end to end, it was twelve."
>
> Walk through the orange (hidden) steps and give a short reason for each one:
> - "Duplicate check: the same business sometimes sends the same review twice, or a colleague already opened it."
> - "Snapshot first: reviews get edited or deleted while you work. If you don't capture text, date and the reviewer's profile right away, your evidence is gone."
> - "Look at the reviewer, not only the review: five one-star reviews in two days from new profiles tell a different story than one."
> - "Which evidence is enough: that's a judgment call I was making on autopilot."
> - "Repost watch: after a removal, the same person sometimes posts again. We have a guarantee window, so someone has to look."
> - "And the last one never happened: turn the anonymised pattern into a public answer."

### 4:00–5:30 · Slide 4: "check policy" = five operations
> "'Check Google's policy' sounds like one step. It's five. Stripping personal data is a rule. Picking the category is judgment. Then the hard part: testing the claim against what that category needs. For example, a client says 'this person was never our customer'. Not being in your CRM doesn't prove fake engagement by itself. Or 'the review names my employee'. A name alone isn't a personal-information violation. That distinction is where most of the expertise sits. So I sorted it: rules can be automated, and the judgment stays with me but gets prepared and made consistent."

### 5:30–7:30 · Slide 5: the plan
> "Here's the plan for the step that never happened. It triggers when a case is closed." Walk left to right and say **why** each node is there:
> - "Step 2 strips personal data. It sits before any model sees anything, more on that in a second."
> - "Step 3 outputs one policy code plus the evidence list. It's a fixed set of codes, not free text."
> - "Step 4 rewrites the case as the question a business owner would ask, in English and Dutch."
> - "Step 5 checks our answer library so we don't write the same answer twice."
> - "Step 6 asks Profound who currently gets cited for that question. If we're already cited, the gate at step 7 stops the run. No gap, no work."
> - "Step 8 writes three things: a short direct answer, an evidence table, and the FAQ markup."
> - "Step 9 is a claim guardrail. We can never promise removal, because Google decides. Anything that sounds like a guarantee is blocked before I even see it."
> - "Step 10 is me: approve, edit or reject. Step 11 opens a pull request on the website. Step 12 re-checks the same question 30 days later."

### 7:30–9:00 · Slide 6: traps
> Go through the traps one by one in your own words: order (PII first), messy multilingual input, multiplication (dedup on pattern, not on case), cold start (our tracked prompts are US English, so the Belgian baseline is built over time), and legal tone.

### 9:00–10:00 · Slide 7 + switch to the Profound tab
> "Part of this already runs." **Switch to the Profound tab** and open the Citation Opportunity Qualifier run. Scroll through the result sheet.
> "This agent looked for Dutch and Belgian pages where we could be cited. It checked eight and rejected three because they were competitor service pages, which was the right call. What broke the first time: agents don't remember previous runs, so dedup only works if you hand it the previous sheet. That's exactly why step 5 in my plan has an explicit answer library."
> Back to the slides: "What isn't built yet: the stripper, the classifier and the trigger. I'm being upfront about that."

### 10:00–10:40 · Slide 8: stakeholder version (say it slowly, ~30 sec)
> Say the slide in your own words. No jargon: no "LLM", "nodes", "schema" or "API".

### 10:40–11:15 · Slide 9: what I'd still fix
> "First thing I'd build is the stripper, and I'd test it on twenty old cases before automating anything else. Then a Belgian and Dutch prompt set. And I'd measure two numbers: answers published per month, and how many of those questions cite us after 30 days. Thanks."

---

## Check before submitting
- [ ] Your own voice, all the way through; no silent stretches longer than 10 seconds
- [ ] The slides move along with the story (9 slides + the Profound tab)
- [ ] The placeholders are filled in with real numbers
- [ ] The stakeholder part is ~30 seconds without jargon
- [ ] Length 5–15 minutes
