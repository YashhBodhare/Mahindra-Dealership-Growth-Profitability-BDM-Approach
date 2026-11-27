# Business decision to implementation handoff

## Business Analyst

Use Miro to validate stakeholders, the actual enquiry-to-delivery process, exception paths and ownership. Translate the agreed need into a proportionate BRD and functional requirements where CRM behavior changes. Jira should track implementation work and acceptance evidence. The full BA artifacts are planned, not supplied as completed work in this release.

| Need | Required behavior | Acceptance example |
|---|---|---|
| Stable customer and purchase intent | Separate customer/opportunity keys; deduplicate repeat enquiries | A repeat contact about the same intent does not increase the unique enquiry count |
| Correct ownership | One accountable owner plus delegation/escalation | An unavailable owner can be reassigned without losing the enquiry timestamp |
| Clear next decision | Designated next action, due date and outcome | Completing a task without replacement exposes a gap for an open case |
| Appropriate response clock | Calendar-aware first attempt and separate two-way response | Sunday-to-Monday timing counts staffed minutes only |
| Current matched terms | Quote version, validity, components and evidence | An expired quote remains visible after a new follow-up task is assigned |
| Reliable delivery status | Booking, finance, allocation, promised and actual handover | Approved finance/allocated stock does not itself mark a vehicle Delivered |
| Consistent economics | Complete delivered finance inputs and cancellation/reversal treatment | Missing economics prevents a complete contribution result; a valid zero stays numeric |
| Trial traceability | Eligibility, assignment, arm, events and outcome window | Cancelled and non-compliant cases retain original assignment and denominator membership |

## Data Analyst

Validate the canonical keys and event chronology, then build the dedicated SQL/Power BI investigation. Retain enquiry cohorts separately from delivery periods and trial-assignment cohorts. Reproduce the 26-case union, historical/active response distinction, three apparently ready bookings and two pending-dependency bookings.

The later analysis should examine loss explanations, event completeness, source/profile mix and finance/stock timing. The current source outcomes are constructed; they cannot validate a real marketing allocation or causal sales effect.

For a prospective pilot, specify the assignment export, observation-window maturity, uncertainty reporting, missing outcomes, contribution reconciliation and cost normalization before results are interpreted.

## Marketing Analyst

Retain original source/campaign and buyer-profile fields. Validate customer objections and the relevant proposition. Add authorized campaign spending and attribution rules before estimating acquisition economics. Marketing opt-in is separate from enquiry follow-up permission.

Additional paid demand is not the selected first intervention. After conversion and delivery constraints are understood, test audience/message propositions against qualified demand, delivered contribution and incremental acquisition cost.

## BDM

Confirm the local business problem, operating capacity, competing terms and finance-approved economics. Sponsor the process validation and the pilot decision. The recommendation is prepared; stakeholder agreement, implementation and measured business outcomes remain open.
