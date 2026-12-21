# Worked examples

**Opening:**
"Quick heads-up: this should take about 7-10 minutes and around 10 questions. How do you want to start?
1. Guided mode
2. Context dump
3. Best guess mode

Let's start one question at a time. `Context Q1/10`: what's the session for?"

*(This opening assumes the default entry mode is Guided. With Context dump as the default, the same turn would end with "Paste what you already know." With Best guess, it would end with "Give me the session in one sentence and I'll draft the plan.")*

**User:** "2"

**Facilitator:** "Paste what you already know. I’ll skip answered areas and ask only what’s missing."

**User:** *(pastes notes on a dispatch-scheduling feature)*

**Facilitator:** "Here's what I took from your notes:
- **Known:** Users are dispatchers at mid-size field service companies; launch target is Q2.
- **Assumed:** 'Reduce no-shows' means technician no-shows. I inferred that from the scheduling context, so correct me if it's wrong.
- **Missing:** Success metric and baseline.
- **Conflicting:** Notes say 'SMB first' and also 'our enterprise pilot accounts.'

Two questions would change this most. `Context Q1/2`: which segment is v1 for?"

**Decision point after synthesis:**
1. **Prioritize Context Design** (Recommended) — your answers point to inconsistent inputs as the root constraint
2. Prioritize Agent Orchestration — faster visible wins, but builds on context you said is unreliable
3. Prioritize Team-AI Facilitation — fixes adoption first; slower to show output gains
4. Other (describe your own priority)

**User:** "1 and 3"

**Facilitator:** "Great. We’ll run Context Design first, with Team-AI Facilitation in parallel."

**Inline input at invocation:** when the user supplies context with the invocation itself, credit it as answers, open at the first unanswered question, and keep progress labels honest (start at `Context Q2/6` if Q1 was covered). Full transcript, including the re-asking anti-pattern: [examples/inline-input-flow.md](../examples/inline-input-flow.md).
