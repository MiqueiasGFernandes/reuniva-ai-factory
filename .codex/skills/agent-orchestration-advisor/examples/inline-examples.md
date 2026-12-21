# Worked examples

### Example 1: Competitive Intelligence Orchestration

**Context:**
- PM at B2B SaaS company
- Tracks 10 competitors
- Manual process: 12 hours per week (research, synthesis, gap analysis)

**Goal:** Reduce to 6 hours with orchestrated workflow

**Workflow Design:**

**Agents:**
- **Agent A (Research):** Scrapes competitors' product pages, extracts features
- **Agent B (Launch Tracker):** Monitors release notes, blogs, social media for new launches
- **Agent C (Pricing Analyzer):** Tracks pricing pages, identifies changes
- **Agent D (Synthesis):** Compiles findings from A, B, C into structured report
- **Agent E (Gap Analysis):** Compares our roadmap vs. competitors, flags strategic gaps

**Topology:** Hybrid (A, B, C in parallel → D → E → PM Review)

**Strategic Intent:**
- Mission (Agent E): "Identify competitive threats that could impact Q2 roadmap"
- Constraint (Agent E): "Do not recommend features outside our strategic focus areas (enterprise security, AI-powered analytics)"
- Priority (Agent B): "Prioritize features launched in last 30 days"

**Monitoring:**
- Hybrid approach: Automated evals + weekly PM review
- Metrics: Agent completion time, output quality score (LLM-as-Judge)
- Alert: If Agent E flags >5 critical gaps (potential strategic threat)

**Evaluation:**
- Golden Datasets: 20 examples of well-synthesized competitive reports
- Code Assertions: Output must be valid JSON with required fields (competitor, features[], pricing[], launch_date)
- Human Evals: PM reviews one full workflow run per week

**Result:**
- Time: 12 hours → 6 hours (50% savings)
- Quality: Consistent format, no missed competitors
- Strategic value: Gap analysis flags threats 2 weeks earlier than manual process

---

### Example 2: Customer Feedback Synthesis

**Context:**
- PM at consumer app
- Receives 200+ pieces of feedback per week (app reviews, support tickets, NPS comments)
- Manual process: 8 hours per week (reading, tagging, synthesizing themes)

**Goal:** Reduce to 2 hours with orchestrated workflow

**Workflow Design:**

**Agents:**
- **Agent A (Ingestion):** Collects feedback from App Store, Google Play, Zendesk, NPS surveys
- **Agent B (Tagging):** Tags feedback by category (bug, feature request, usability, performance)
- **Agent C (Sentiment):** Classifies sentiment (positive, neutral, negative, critical)
- **Agent D (Theme Extraction):** Identifies recurring themes across feedback
- **Agent E (Prioritization):** Scores themes by frequency + sentiment intensity
- **Agent F (Synthesis):** Generates weekly synthesis report with top 5 themes + example quotes

**Topology:** Pipeline (A → B → C → D → E → F → PM Review)

**Strategic Intent:**
- Mission (Agent D): "Identify unmet customer needs that could become roadmap opportunities"
- Constraint (Agent E): "Do not deprioritize critical bugs, even if infrequent"
- Priority (Agent F): "Focus on themes affecting 10+ users in last 7 days"

**Monitoring:**
- Automated: Dashboard shows agent completion status, error rate
- Alerts: If Agent C flags >10 "critical" sentiment items (escalate to PM immediately)

**Evaluation:**
- Golden Datasets: 50 examples of well-tagged, well-synthesized feedback
- LLM-as-Judge: Weekly eval of Agent D's theme extraction quality
- Human Evals: PM spot-checks 10% of tagged feedback

**Result:**
- Time: 8 hours → 2 hours (75% savings)
- Quality: Themes now backed by quantitative data (frequency, sentiment)
- Strategic value: Identified 3 high-impact themes that became Q2 roadmap features

---

### Example 3: Risk Analysis at Scale

**Context:**
- PM at enterprise platform
- Needs to analyze 50 features for risk (security, compliance, performance, usability)
- Manual process: 15 hours (30 minutes per feature)

**Goal:** Reduce to 5 hours with orchestrated workflow

**Workflow Design:**

**Agents:**
- **Agent A (Security Risk):** Analyzes feature for security vulnerabilities (data exposure, auth issues)
- **Agent B (Compliance Risk):** Checks feature against regulatory requirements (GDPR, HIPAA, SOC2)
- **Agent C (Performance Risk):** Estimates load impact, identifies scaling concerns
- **Agent D (Usability Risk):** Flags complex workflows, accessibility issues
- **Agent E (Synthesis):** Compiles risk scores, generates risk matrix

**Topology:** Full Parallel (A, B, C, D run simultaneously → E → PM Review)

**Strategic Intent:**
- Mission (All agents): "Flag risks that could delay launch or harm customers"
- Constraint (Agent B): "Must cite specific regulatory requirements (not vague warnings)"
- Priority (Agent E): "Prioritize risks by impact × likelihood (standard risk matrix)"

**Monitoring:**
- Automated: Dashboard shows risk distribution (low/medium/high/critical)
- Alerts: If any feature scores "critical" risk (escalate to PM + leadership)

**Evaluation:**
- Golden Datasets: 30 examples of well-analyzed features with known risks
- Code Assertions: Risk scores must be {low, medium, high, critical}—no other values
- Human Evals: Security team reviews Agent A outputs monthly

**Result:**
- Time: 15 hours → 5 hours (67% savings)
- Quality: Consistent risk scoring across all 50 features
- Strategic value: Identified 3 critical risks that would have been missed in manual review
