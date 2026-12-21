# Worked examples

**Opening of a protocol-honoring run (user gave target + decision inline, so no questions spent):**

> **Search plan** (say "revise" to change it):
> - Search [TARGET]'s pricing pages, release notes, and last two earnings transcripts
> - Source mix: company site, filings, credible press, review sites
> - Facts get URLs; interpretations get labeled Inference; gaps become Assumptions to validate
>
> *(research happens)*
>
> **Key finding:** [TARGET] removed its mid-tier plan in May — **Fact**
> ([pricing page diff, May 12](https://example.com/archive)). Packaging is consolidating toward
> enterprise — **Inference** (tier removal + two enterprise-only features shipped since April).
> They will raise the entry price within two quarters — **Assumption** (pattern-based; validate
> against their next pricing-page change).
>
> **Final Step — reply 1, 2, 3, 4, a combination, or "Verbose Mode":**
> 1. Build the battle card from these findings
> 2. Executive comparison matrix
> 3. Risks/opportunities for the next 2 quarters
> 4. Discovery questions to validate the assumptions

**A scheduled run with no human present:** the same skill runs quarterly from a saved invocation. The
question budget is already spent (zero questions — context was inline), the plan gate auto-continues,
and the output diffs cleanly against last quarter because the schema didn't move. The delta — not the
report — is what the team reads.

See [`examples/protocol-in-action.md`](../examples/protocol-in-action.md) for a full worked run
(fictional) showing every clause under load — including a user revising the search plan at the
gate and an honest gaps list where the do-not-invent list held.
[`examples/protocol-in-action-industrial.md`](../examples/protocol-in-action-industrial.md) shows the
conflict case: four channels agree, one disagrees, and the dig changes the strategic response.
