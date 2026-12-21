# Worked examples

### Example: AI-Powered Clinical Trial Matching Tool

**Context:**
- **Idea:** AI tool that matches patients to clinical trials based on EHR data
- **Stage:** Concept
- **Primary concern:** External regulatory risk
- **Customer:** Clinical operations lead

**Internal Risk Scan Results:**

*Product Outcome Metrics:*
- Desirability: Observe feedback from storyboard demos (ACT) + Track feature adoption rates (WATCH)
- Usability: Measure drop-offs in task completion workflows (WATCH) + Analyze time-to-complete for friction (WATCH)

*Business Outcome Metrics:*
- Feasibility: Test integration readiness with EHR dependencies (ACT) + Monitor failure rates across environments (WATCH)
- Viability: Examine analogous data from similar products (ACT) + Assess scalability of revenue vs. cost (WATCH)

**External Risk Scan Results:**
- Political: FDA digital health guidance evolving (WATCH — quarterly)
- Economic: Hospital IT budget pressure post-pandemic (ACT — validate willingness to pay now)
- Social: Clinician trust in AI-driven patient matching (ACT — run trust interviews)
- Technological: EHR platform API stability and access policies (ACT — test integration this sprint)
- Environmental: Minimal impact
- Legal: HIPAA compliance for AI processing of PHI (ACT — legal review before prototype)

**Risk Register Output:**

Act on immediately (5 items):
1. Desirability — storyboard demos with 5 clinical ops leads
2. Feasibility — EHR integration spike (test API access and data format)
3. Viability — analogous product benchmarking (what do similar tools charge?)
4. Economic — validate budget authority with 3 hospital IT buyers
5. Legal — HIPAA compliance review for AI processing of PHI

Start tracking (5 items):
1. Desirability — feature adoption rates (post-launch metric)
2. Usability — task completion drop-offs and time-to-complete (post-prototype)
3. Feasibility — failure rates across environments (post-build)
4. Viability — revenue vs. cost scalability (post-pilot)
5. Political — FDA digital health guidance (quarterly review)

**Biggest gap:** Legal/compliance — HIPAA review must happen before any prototype touches real patient data.
