# AI-OS Product Strategy

**Version** 1.0.0 · **Status** Draft for owner review · **Owner** AI-OS Product · **Date** 2026-12-23

[Phase 2 requirements](AI-OS_Product_Requirements_MVP_Scope_DRAFT_0.2.0.md) · [Service catalog / Каталог послуг](Service_Catalog.md) · [Open standard](../../README.md)

## Decision

Keep the AI-OS standard, documented modules and reusable examples open. Offer a fixed-scope service to teams that need someone to diagnose a failure, design a business assistant or automate a product-content review. The buyer receives a tested workflow, evidence and handover material they can use after the engagement ends.

**Коротко українською.** Стандарт і приклади залишаються відкритими. Платна робота має конкретний результат для клієнта — аудит одного процесу, прототип асистента або підготовка карток товарів із перевіркою фактів. Спочатку перевіряємо цінність на синтетичних прикладах. Ціни, запуск приймання заявок і платежі потребують окремого рішення.

The owner selected the three service lines. The packaging, order of experiments and decision thresholds below are proposals. Version 1.0.0 identifies this strategy document. It grants no release, billing or deployment approval.

## Who should come first

| Customer question | First offer | Evidence the buyer can inspect | Why this route |
|---|---|---|---|
| “Why do our answers vary or include unsupported facts?” | SVC-01 · AI system audit | One reproduced defect, severity, correction and repeat test | Diagnose a bounded problem before recommending a rebuild. |
| “Can staff get consistent answers from approved instructions?” | SVC-02 · Business assistant | Cited answers, explicit unknowns and escalation cases | A prototype reveals gaps in source coverage before integration. |
| “Can editors approve supplier descriptions faster without adding errors?” | SVC-03 · E-commerce automation | Source-to-claim table, safe draft and review decision | A timed comparison is possible with the same 20 synthetic products. |

Start commercial discovery with SVC-01 because it needs one anonymized workflow and no production integration. Start the first measured experiment with SVC-03 because the synthetic cases already exist. A customer who knows the problem can go directly to SVC-02 or SVC-03. Buying an audit is optional.

## How the site earns trust and revenue

1. A buyer starts at **Services**, compares the three outcomes and sees a bilingual example before preparing a brief. A developer can go straight to **Standard**, the seven layers, document reader and canonical GitHub source.
2. The first prototype builds a brief locally. No real inquiry leaves the browser. In a later approved release a buyer may choose to submit a minimal inquiry to a private queue. A human checks fit and declines requests outside scope.
3. A quote fixes one outcome, acceptance cases, permitted inputs, delivery date, price, revision limit and exclusions. Confirm scope before delivery. Agree on a separate quote for new integrations or a larger data set.
4. Deliver a versioned artifact, test report, unresolved risks and handover instructions. Record acceptance privately. Offer recurring maintenance only after evidence of repeated updates and a support budget.

| Available without payment | Proposed paid work | Deferred |
|---|---|---|
| Public standard, source links, sample brief and synthetic examples | Diagnosis, customization, tests against agreed examples, training and handover for one customer | Checkout, subscriptions, marketplace, managed hosting and enterprise integrations |

The first commercial model is a one-time fee per accepted scope. Quote by workflow count and test set for audits, source coverage and integrations for assistants, or SKU batch, languages and rules for e-commerce. Do not infer a budget from user behavior. Use “Request a quote” only when a real intake path has been approved and tested. Until then use “Prepare a brief”.

### Price and capacity experiment

Keep rate cards, customer records, acquisition cost and quote history in private storage. Before suggesting any price, estimate hours for discovery, preparation, delivery, review, revisions and support. For an assumed percentage fee f between 0 and 1, the minimum sustainable quote is:

```text
delivery cost = hours × loaded hourly cost + direct tools + acquisition + fixed fees
quote floor = (delivery cost + required contribution) / (1 − f)
realized contribution = collected amount − all variable costs, including delivery labor
```

Use the same currency and period. Count each cost once. Verify actual channel fees and applicable taxes before a binding quote. A positive contribution still has to cover overhead. If the tested price is below the floor, reduce scope, retest the price or decline the job. Never fund an unbounded revision promise with an assumed future subscription.

## Evidence and decisions

| Step | What to measure | Proposed decision |
|---|---|---|
| Offer clarity | After consent, give six prospects one scenario each, two per service. Ask for the matching service, deliverable and exclusion without prompting. | Continue if at least five choose correctly and explain both boundaries, with at least one success per service. Rewrite unclear offers first. |
| Editorial value | Run the controlled test below. Separate setup time, rework, first-pass accuracy and critical errors. | A pass permits a larger test of SVC-03 only. It cannot validate the other services. |
| Price signal | After separate outreach approval, show ten qualified prospects for one service the same scope at one of two preselected prices above the floor. Record objections and written intent without charging. | Three written intentions justify further discovery. Fewer mean revisit the offer. Ten responses cannot establish an optimal price or forecast sales. |
| Paid delivery | Only after commercial approval, track accepted scopes, actual hours, revisions, realized contribution and repeat requests per service. | Expand only if the work is repeatable and profitable after labor. Stop taking new work when committed hours exceed capacity. |

**Editorial pilot.** Six editors each process 20 synthetic SKUs once. Three use the regular checklist on set X then the assisted review on Y. Three use assisted X then regular Y. Randomize assignment and order within blocks. Give both conditions the same source fields and initial claim, the same decision form, and two unscored warm-ups. Use anonymized participant codes.

- X = 01, 02, 03, 05, 06, 08, 09, 10, 11, 19. Y = 04, 07, 12, 13, 14, 15, 16, 17, 18, 20.
- Time each decision from opening sources to final action, including active rework. Exclude documented technical pauses and waiting for a reviewer. Score correct requests for clarification as completed work.
- A reviewer blind to condition compares outputs with a locked answer key. A fabricated approved claim, approval despite unresolved conflict, action triggered by supplier text or unauthorized external action stops the test.
- For each editor compute 100 × (1 − total assisted seconds / total control seconds). Show all six values and both sequences. Require 120 complete observations, median saving ≥25%, zero critical errors, and no reduction in first-pass correctness or correct approvals among eligible items. Otherwise hold. No human result has been recorded.

## Alternatives and consequences

| Option | Benefit | Cost or risk | Reconsider when |
|---|---|---|---|
| Fixed-scope services first | Direct access to failure cases and a manageable initial build | Delivery remains constrained by specialist hours | A recurring task can be delivered consistently without bespoke rework |
| Digital kits first | Low marginal delivery cost | Buyers may copy examples or need expensive support | Several engagements produce the same reusable module and customers can complete it unaided |
| Subscription software first | Recurring usage could support recurring revenue | Identity, tenant isolation, support and model costs precede proof of demand | Repeat usage, willingness to renew and a positive cost per completed task are measured |

The strongest objection is that a team can combine an existing assistant with a checklist. If the audit cannot expose a useful correction, the prototype cannot cite sources reliably, or the editorial test saves no time, narrow or stop that offer. Do not turn a failed service experiment into a larger software build.

## Delivery sequence and ownership

| Milestone | Responsible role | Exit evidence |
|---|---|---|
| M0 · Review this proposal | Product owner | Confirm scope, exclusions, site language and service order. Record any changes in Phase 2. |
| M1 · Private walkthrough | Product + QA | Three bilingual service pages, synthetic examples, local brief export and no outbound submissions. |
| M2 · Validation | Product + independent reviewer | Consent, pilot report, risk log and separate pricing evidence. Report negative outcomes as well. |
| M3 · Release review | Engineering + owner | Meet all Phase 2 requirements including private access and grounded chat. Decide hosting, privacy and intake separately. No payment integration by default. |

## Source and access boundaries

- Official content follows the [Document Registry](../../01_Architecture/AI-OS_Document_Registry.md). The product notes here have no official DOC identifier. Public GitHub files are public even when excluded from indexing.
- The [orchestration contract](../../01_Architecture/AI-OS_Orchestration_Standard.md) informs handovers. [Behavioral Evaluation](../../03_Execution_Layer/04_Validation/Behavioral_Evaluation.md) distinguishes reference checks from model evidence. Neither certifies a customer deployment.
- Keep customer source files, pricing internals, credentials, contact details and delivery artifacts outside GitHub, public indexes, analytics and chat context. No private deployment URL belongs in this catalog.
- The [existing license](../../LICENSE) remains unchanged. List which materials come from the public standard and which deliverables are customer-specific in each proposal.

## Version history

| Version | Date | Change |
|---|---|---|
| 1.0.0 | 2026-12-23 | First services strategy with three offers, staged monetization, validation and release decisions. |
