# Age estimation tools: what exists and whether NameBridge can use it (research, 7 Dec 2026)

Summary from web sources (Tavily; snippets and summaries, not full papers). Not a clinical or legal recommendation.

## 1. AI age estimation from a face photo
- **Exists and is measured.** NIST's evaluations report a mean absolute error (average gap in years) of under 3 years for the best systems on visa photos (3.1 years in the GOV.UK guide). Near the 16–18 boundary the error is about 2.5 years (UK Parliament POST; Home Office).
- **Gets worse where it matters most:** error is higher for women, varies by region of birth and image quality, and is least accurate at the 16–18 line (NIST, via The Conversation; GOV.UK).
- **Used in asylum decisions.** The UK Home Office plans to use it on asylum seekers from 2027. Refugee and child-rights groups call for narrow use, with safeguards and a right to challenge (Refugee Children's Consortium; Oxford Human Rights Hub).
- **Does not fit NameBridge.** Our schema refuses face images and allows biometrics only as a pointer to an authorised system (`docs/SCHEMA.md`, rule 8; `SCOPE.md` §4). The errors fall on the people this tool is for. **Not recommended. No face-based estimator will be built or used.**

## 2. Estimate from life events (no photo)
- **Method, with safeguards.** Phillips (2010, Australian family physician, refugees without birth records) recommends three tests: biological plausibility (physical markers), historical plausibility (age matched to known local or national events and personal milestones), and corroborating documents. Interview question: "how old were you when [known event] happened?" (PubMed 20628668; read in summary only).
- **A validated local tool exists, but not for our region.** A 2019 study in Birnin Kebbi, Nigeria (288 adults with documented ages) found strong agreement between estimated and documented age (ICC 0.968). It is a historical-events scale built for Nigeria (PMC6892333). **It would need its own validation for the Great Lakes before use.**

## 3. Other tools: not suitable
- **Dental and bone X-rays:** useful for children, but the CDC advises against bone X-rays for age estimation in refugee children (CDC, nutrition and growth guidance).
- **DNA "epigenetic clocks":** about ±3–8 years in adults, needs a sample and a lab; not practical or consistent with our data rules.

## 4. What this means for the confidence model (professor's answer, 7 Dec)
- An age from any estimate, including a life-events interview, starts at **low confidence**.
- It rises only with proof: a document, or a life-events history confirmed by a second, independent source.
- **Next step (if the team wants it):** a consented intake question based on known events, validated locally before any use. Not built yet; it needs a decision on whether the intake will collect it.
