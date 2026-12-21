# Worked examples

### Example 1: Choosing Task-Focused Test

**User Context:**
- **Hypothesis:** "Users can complete our checkout flow in under 3 minutes"
- **Risk:** High cart abandonment on mobile
- **Timeline:** 3 days
- **Resources:** UsabilityHub account, 20 users from waitlist

**Agent Reasoning:**
- Core question: "Can users complete this job without friction?"
- Risk is task completion (observable behavior), not technical feasibility
- Timeline fits Task-Focused Test (2-5 days)

**Recommendation:** Task-Focused Test using UsabilityHub
- Method: Maze prototype testing with mobile users
- Success criteria: 80%+ complete checkout in <3 minutes
- Disposal: Delete prototype after analyzing heatmaps

---

### Example 2: Choosing Feasibility Check

**User Context:**
- **Hypothesis:** "We can auto-tag support tickets using GPT-4 with <5% error rate"
- **Risk:** Unknown if AI can handle industry-specific jargon
- **Timeline:** 1 day
- **Resources:** 100 past support tickets, ChatGPT API access

**Agent Reasoning:**
- Core question: "Can we build this?"
- Risk is technical feasibility (AI capability), not user behavior
- Timeline is short (1 day = spike territory)

**Recommendation:** Feasibility Check using prompt engineering spike
- Method: Run 100 tickets through GPT-4 prompt chain, measure error rate
- Success criteria: <5% misclassified tickets
- Disposal: Delete spike code after documenting findings

**Outcome:** Error rate was 18%. Decided NOT to build feature. Saved 6 weeks of development.

---

### Example 3: Choosing Narrative Prototype (NOT Vibe-Coded)

**User Context:**
- **Hypothesis:** "Enterprise buyers will understand our multi-tenant security model"
- **Risk:** Complex technical concept needs explanation
- **Timeline:** 2 days
- **Resources:** Loom, 5 enterprise prospects

**Agent Reasoning:**
- Core question: "Does this workflow earn stakeholder buy-in?"
- Risk is comprehension/alignment, not task completion
- Building a functional prototype would over-invest (2 days = just explain it)

**Recommendation:** Narrative Prototype using Loom walkthrough
- Method: 5-minute Loom explaining security model with diagrams
- Success criteria: 4/5 prospects say "I understand this" without follow-up questions
- Disposal: Archive video after 5 sessions

**Why NOT Vibe-Coded Probe:** You don't need users to interact with security settings—you need them to *understand* the concept. Narrative is cheaper and faster.

---

### Example 4: Avoiding Prototype Theater

**User Context:**
- **Hypothesis:** "Executives will approve budget if we show a polished demo"
- **Risk:** Internal politics
- **Timeline:** 3 weeks
- **Resources:** Full design team

**Agent Response:**

⚠️ **This is prototype theater, not a PoL probe.**

You're testing internal politics, not user behavior or technical feasibility. PoL probes eliminate product risk, not organizational risk.

**Recommendation:** Skip the prototype entirely. Instead:
1. Use a **Narrative Prototype** (1-day Loom walkthrough) to explain the concept
2. Test with **5 target users** (not executives) to validate the hypothesis
3. Present user feedback to executives, not a polished demo

If executives need a demo, build it *after* you've validated the hypothesis with real users.
