# Product Sense: Automate Supplier-Vendor Manager Information Exchange for Amazon Fresh

*Source: StellarPeers*

## Question
You are a PM at Amazon Fresh. Vendor managers use Excel and email to communicate supply information. Focus only on the process from supplier to fulfillment center (not fulfillment center to customer). How would you automate this process into software? What are the inputs and outputs of data?

## Structure
Clarify > Goal > Stakeholders > Current Workflow > Pain Points > Solution > Inputs/Outputs > Metrics > Risks

---

## Clarify

- **Scope**: Supplier to fulfillment center only. No last-mile delivery.
- **Users**: Vendor managers (Amazon-side) and suppliers (external).
- **Current state**: Excel spreadsheets and email. Manual, error-prone, slow.
- **Goal**: Automate the information exchange, not the physical logistics.

---

## Goal

Vendor managers need to **manage supply operations to ensure product availability at fulfillment centers, maximizing business profit and customer satisfaction.** The current Excel/email workflow creates delays, errors, and makes it impossible to operate at scale.

---

## Stakeholders

| Stakeholder | Role | Pain |
|---|---|---|
| **Vendor Manager (Amazon)** | Manages supplier relationships, places orders, tracks delivery, resolves discrepancies | Drowning in emails and spreadsheets; no single source of truth |
| **Supplier** | Receives orders, confirms availability, ships products, sends invoices | Slow PO confirmations, unclear delivery expectations, payment delays |
| **Fulfillment Center** | Receives shipments, reconciles against POs | Surprise shipments, quantity mismatches, no advance visibility |
| **Finance** | Processes payments, manages promotions and funding | Manual invoice matching, duplicate payments, promo fund disputes |

---

## Current Workflow (7 Information Exchanges)

1. **Order generation**: Vendor manager creates POs in spreadsheets, emails to supplier
2. **PO confirmation**: Supplier responds via email with availability, negotiations happen back-and-forth
3. **Shipment coordination**: Supplier sends advance shipment notices (ASN) via email with tracking
4. **Receiving reconciliation**: Fulfillment center checks physical shipment against PO, reports discrepancies manually
5. **Promotion funding**: Vendor manager calculates promo/ad funding claims in spreadsheets, emails to finance
6. **Invoice processing**: Supplier sends invoices via email; finance manually matches to POs
7. **Performance tracking**: Vendor manager manually compiles dashboards from scattered data

Each of these is a manual, error-prone, time-consuming process that does not scale.

---

## Solution: Agent-Based Automation Platform

Design specialized software modules ("agents") that each handle one information exchange:

### Agent 1: Order Management
- **Input**: Demand forecast, inventory levels, supplier catalog, historical order data
- **Output**: Auto-generated purchase orders with optimal quantities and timing
- **Automation**: Rules-based PO generation (when inventory drops below threshold, auto-create PO). Vendor manager reviews and approves.

### Agent 2: PO Confirmation
- **Input**: PO from Agent 1, supplier availability data
- **Output**: Confirmed PO with agreed quantities, prices, and delivery dates
- **Automation**: Supplier portal where they confirm/modify POs directly. No email back-and-forth. Auto-escalate unconfirmed POs after 24 hours.

### Agent 3: Shipment Tracking
- **Input**: Confirmed PO, carrier tracking data, supplier ASN
- **Output**: Real-time shipment status, ETA at fulfillment center
- **Automation**: Integration with carrier APIs for automatic tracking updates. Alert vendor manager if shipment is delayed or off-route.

### Agent 4: Receiving Reconciliation
- **Input**: Shipment contents (ASN), confirmed PO, physical receiving data
- **Output**: Discrepancy report (quantity mismatches, damaged items, wrong products)
- **Automation**: Auto-compare ASN vs. PO vs. physical count. Flag discrepancies for vendor manager review. Auto-generate credit/debit notes.

### Agent 5: Promo/Ad Funding
- **Input**: Promotion agreements, sales data, funding formulas
- **Output**: Calculated funding claims, payment requests
- **Automation**: Auto-calculate promo funding based on agreed-upon formulas and actual sales data. No manual spreadsheet calculations.

### Agent 6: Invoice Matching
- **Input**: Supplier invoices, confirmed POs, receiving reports
- **Output**: Matched/unmatched invoice report, auto-approved payments
- **Automation**: Three-way match (invoice vs. PO vs. receiving). Auto-approve if all three align. Flag discrepancies for human review.

### Agent 7: Performance Analytics
- **Input**: All data from Agents 1-6
- **Output**: Supplier scorecards (on-time delivery, fill rate, quality, pricing compliance)
- **Automation**: Real-time dashboards. Automated alerts for underperforming suppliers.

### Orchestration Layer
- Routes incoming communications (emails, portal submissions) to the correct agent
- Manages workflow dependencies (Agent 4 cannot run until Agent 3 completes)
- Provides unified dashboard for vendor managers to see all supplier activity in one place

---

## Success Metrics

| Metric | What It Captures |
|---|---|
| **Time-to-PO-confirmation** | Speed of order cycle (target: 80% reduction from email-based) |
| **PO accuracy rate** | % of POs that require no manual correction |
| **Invoice auto-match rate** | % of invoices that pass three-way match without human review |
| **Vendor manager time saved** | Hours per week freed from manual data entry and email management |
| **Supplier satisfaction score** | Survey: is the new system easier than email? |
| **Discrepancy resolution time** | Time from discrepancy detection to resolution |

---

## Risks and Trade-offs

| Risk | Mitigation |
|---|---|
| **Supplier adoption** -- not all suppliers will use a portal | Phased rollout starting with top 20 suppliers (80% of volume). Keep email as fallback with auto-ingestion. |
| **Data quality** -- garbage in, garbage out | Validation rules at every input. Reject malformed data with clear error messages. |
| **Integration complexity** -- connecting to carrier APIs, ERP systems, existing tools | Start with the highest-volume workflows (PO and invoice). Add integrations incrementally. |
| **Over-automation** -- auto-approving things that need human judgment | Set confidence thresholds. Auto-approve routine cases (perfect three-way match). Escalate exceptions to humans. |
