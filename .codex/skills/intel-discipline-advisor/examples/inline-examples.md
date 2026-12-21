# Worked examples

**Sample flow (fictional):**

> **Q1** → User: "1 — I think [Competitor A] is building a data-platform play."
> **Q2** → User: "Their careers page doubled, mostly data engineers."
> **Q3** → User: "Free sources, US only."
>
> "Your hiring observation means **HUMINT has already flagged once** — one discipline is an anecdote,
> so the job is corroboration from *independent* channels. Recommendations:
>
> 1. **TECHINT sweep this week** (patents.google.com + their GitHub org + arXiv affiliations, free) —
>    a paper-or-patent cluster in the same specialty as the hiring surge is the strongest fusion pair
>    available. *Pick this first: highest corroboration value per hour.*
> 2. **SIGINT check, 30 minutes** (crt.sh for new subdomains, Wayback diff on their product pages) —
>    catches launch staging if this is further along than hiring suggests.
> 3. **FININT pass at their next earnings call** — listen for capex dodges and segment-language
>    shifts; free via their IR page. *Slower, but turns hypothesis into briefable intelligence.*
> 4. **Set the watch instead** — if this can't get hours this quarter, wire [Competitor A] into
>    `competitive-intel-watch` monthly and let the cadence catch it.
>
> Reply 1, 2, 3, 4, a combination like '1 and 2', or tell me more. (Two agreeing disciplines = working
> hypothesis; three = brief your leadership.)"

**The off-ramp in action:** user picks "artifact: ICP refresh," but Q2 reveals the real question is
"why did our last three enterprise deals stall?" The honest recommendation leads with win/loss
interviews (HUMINT's ground-truth layer) and [`discovery-interview-prep`](../../discovery-interview-prep/SKILL.md)
— "no public-web sweep answers a question your own churned prospects can answer better."

See [`examples/conversation-flow.md`](../examples/conversation-flow.md) for a full end-to-end session:
inline input crediting two of the three questions, a capacity answer that gets believed, a
combination selection, and a "tell me more" that earns a teaching answer.
[`examples/conversation-flow-industrial.md`](../examples/conversation-flow-industrial.md) shows the
routing shift for a physical-world signal — permits and customs data instead of site diffs.
