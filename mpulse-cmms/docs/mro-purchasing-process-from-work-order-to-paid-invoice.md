# MRO Purchasing Process: From Work Order to Paid Invoice

- **Source URL:** https://mpulsesoftware.com/blog/cmms/mro-purchasing-process/
- **Source Type:** Official Vendor
- **Format:** HTML (extracted Markdown)
- **Retrieved:** 2026-12-23

---

A sound MRO purchasing process starts at the work order, not at the purchasing desk. A technician finds out a part is needed, the request carries the right asset and part number, someone with the right authority approves it, the part arrives and is counted into stock, and the invoice is matched before anyone pays. When those links live in one maintenance system, the repair doesn’t wait on an email chain. That’s the case for running MRO buying through a CMMS (computerized maintenance management system), and the rest of this article shows how each step works and where it usually breaks.

Visit

## TL;DR

- MRO (maintenance, repair and operations) buying is many small, urgent orders. It’s a small share of spend but a large share of transactions , so process matters more than negotiation.
- The cycle is: request, source, approve, order, receive, match the invoice, then review. Each step needs a named owner and a documented limit.
- Set reorder points and ABC cycle counts on a small pilot set of parts first, then widen.
- Clean part data comes before automation. Duplicates and vague descriptions turn into wrong orders.
- Track on-time delivery, stockouts, emergency purchase rate and PO cycle time to see whether downtime is actually falling.

## Table of Contents

- What MRO purchasing covers and why it feels chaotic
- The seven steps, and where each one goes wrong
- Approval tiers and reorder points
- Keeping the numbers honest: classification and counting
- Suppliers: price is one of four things to compare
- Data quality and automation
- Measuring whether it works
- Perspective
- Running the process in MPulse
- FAQ
- Sources

## What MRO purchasing covers and why it feels chaotic

MRO stands for maintenance, repair and operations: the parts, tools, consumables, safety gear and outside services that keep assets running without becoming part of what you sell. Public buyers publish their category lists, which is a useful way to see the scope. Pennsylvania’s statewide MRO contract covers electrical supplies, lamps and ballasts, hardware, safety supplies, hand and power tools, HVAC supplies, pumps and plumbing, and motors and power transmission items. Indiana’s MRO RFP reports about $15.3 million of spend over 2015 and 2016, led by general industrial items at roughly $5.9 million, then plumbing, janitorial, lighting and electrical, paper and safety.

The buying pattern is what makes it hard. In 2008 Pennsylvania’s average MRO order was $456, 62% of orders were under $250 , and about 44,000 orders were placed that year. Industry analysis cited by ProcRight puts MRO at only 5 to 8% of procurement spend but 40 to 60% of transactions . Small dollars, high volume, and a breakdown clock running behind many of the orders.

That is why a facility manager can’t treat MRO like project purchasing. The process has to be fast for the broken pump and controlled for the monthly cleaning-supply replenishment, and those two need different rules.

## The seven steps, and where each one goes wrong

### 1. Identify the need on a work order or a stock trigger

Every MRO purchase should trace to one of two things: a work order that needs a part, or a stock level that hit its reorder point. Requests that arrive by phone or hallway conversation have no asset attached and no history. The typical failure is a request that says “belt for the line 2 conveyor” with no part number, which sends the buyer hunting. Requiring the asset, the part number, the quantity and the need-by date on the request fixes most of it. Contractors running jobs rather than plants face the same issue at smaller scale, and a clear set of steps to create work orders gives the request the detail a buyer needs.

### 2. Check stock before buying

The part you’re about to order is often in another storeroom, or on a shelf under a different description. Checking on-hand quantity and reserved quantity first avoids duplicate buys. This only works if the inventory records are trusted, which is the job of the cycle counts covered below.

### 3. Source: planned buy or spot buy

Planned items go to a contracted supplier at agreed pricing. Urgent breakdown items go to a spot buy, a one-off purchase outside the contracted channel. Spot buys are fine in a genuine emergency, but they’re expensive and they hide demand. Track them separately so you can see which parts keep ending up there and move those into stock or onto a contract.

### 4. Requisition and approval

The request becomes a purchase requisition, which is the internal ask for permission to spend. Approval should depend on amount and urgency, with limits written down. More on tiers in the next section.

### 5. Purchase order

Once approved, the requisition converts to a purchase order (PO), the formal commitment to the supplier. A good PO carries the supplier’s part number, quantity, unit of measure, price, delivery date and the account it charges. Government programs are strict about this: the Defense Logistics Agency’s MRO ordering guidance requires every order to carry a unique 14-character requisition number, and receipt is posted back as a Material Receipt Acknowledgment. Few private operations need that rigor, but the principle of one traceable number from request to receipt applies to everyone.

### 6. Receive and record

Someone checks quantity, condition and part number against the PO and then books the part into inventory, ideally against the asset it serves. Parts that get received but never recorded are the main source of phantom stockouts: the part is physically on the shelf and the system says zero, so someone orders it again.

### 7. Match the invoice and review the supplier

Accounts payable compares the invoice to the PO and the goods receipt (a two-way or three-way match) before paying. After that, review supplier performance on a schedule, so late deliveries and wrong shipments show up in numbers rather than in memory.

## Approval tiers and reorder points

Approval is where urgent work stalls. The cure is delegated limits. The University of Colorado’s facilities operating procedures show the pattern: a technician or supervisor enters the request ; if the amount is inside the supervisor’s documented limit it’s approved on the spot, and otherwise it moves to manager review and then to an associate or assistant director before the warehouse buyer finalizes the PO. Most requests clear at the first tier, and only the big ones climb.

Build yours the same way: write the dollar limit for each role, add a faster path for safety-critical or emergency items, and keep a log so you can see which tier is slowing things down. If you run on a purchase card for small buys, set per-transaction and monthly limits as well.

Stock replenishment can skip the human request entirely. Illinois’s university maintenance policy has storeroom staff and shop foremen set minimum stock levels and reorder points in the CMMS and run a reorder report at least weekly, with orders released after the right signature authority. Start small. Our guide to setting reorder points on a 50 to 100 SKU pilot walks through choosing the parts, and the vendor-managed inventory guide covers handing fast-moving consumables to the supplier to replenish.

## Keeping the numbers honest: classification and counting

Not every part deserves the same attention. A practical split is critical spares, which are expensive, slow moving and costly to be without, versus routine consumables bought constantly in low value. Critical spares get min/max levels set by how much downtime a missing part would cause. Consumables suit automatic reorder or supplier-managed replenishment.

Counting effort should follow the same split. Emerson’s materials management paper recommends ABC cycle counting: A items, about 20% of inventory, counted three to four times a year; B items, about 50%, once or twice; C items, about 30%, zero to once . That keeps counting hours on the parts whose absence stops production. The same paper cautions against cutting inventory as a stand-alone goal, since reliability improvements have to come first. If you want a worked starting point, see our ABC cycle counting pilot and the stockout prevention plan .

One rule saves a lot of grief later: no part enters the storeroom without being tied to the equipment it serves. That link lets you order straight from an asset’s parts list and spot obsolete stock when equipment is retired.

## Suppliers: price is one of four things to compare

On a $456 average order, nobody should run a bid. Consolidate instead. Pick a small number of suppliers per category, agree pricing, and judge them on delivery, quality and responsiveness as well as price. Pennsylvania’s contract is a good benchmark for what a buyer can demand: it required 98% of orders delivered within 48 hours .

Public buyers also show the scale benefit of pooling. GSA reports that the federal government spends almost $2.8 billion a year on maintenance and repair facility supplies and uses blanket purchase agreements to deliver uniform pricing, less product duplication and spend data. A single facility won’t match those volumes, but a healthcare system, a school district or a multi-site manufacturer can pool the same way across locations.

Qualify a backup supplier for your critical categories before you need one. At 2 a.m. with a line down is the wrong time to open a vendor account.

## Data quality and automation

Automation multiplies whatever data you feed it. If the same bearing exists three times in your item master with three descriptions, automated reordering will faithfully buy it three ways. Clean the item records first: one description standard, manufacturer and part numbers filled in, duplicates merged. Then connect the systems.

The useful connections are short. Work orders reserve parts and draw down stock. Stock falling to a reorder point raises a requisition. The approved requisition becomes a PO, in the maintenance system or in your ERP. Receipt updates the on-hand count that started the loop. Our walkthrough of the purchase requisition workflow covers the finance side, and the six-step ERP purchase integration covers keeping the two systems in step.

## Measuring whether it works

Pick a handful of measures and look at them monthly:

- On-time supplier delivery and PO cycle time (from approval to receipt).
- Stockout incidents per month and critical-spare availability.
- Emergency purchase rate: emergency orders divided by total purchases, a definition used in Northwest Pipe’s purchasing manual .
- Inventory accuracy and turns.
- Total cost per maintenance event.
For targets, the University of New Mexico’s centralized MRO scope of work sets inventory accuracy at 98% or better, stocked-item fill rate at 95%, and critical-spare availability at 98% , plus on-time fulfillment at 95%. Treat those as a reference for your own baseline rather than a promise.

Improvement from tighter process is documented. A Naval Postgraduate School study of a Coast Guard yard found purchase lead time fell to 7.7 days in fiscal 2020 , recurring inventory dropped 39% since 2017, and annual costs fell by $500,000. Your numbers will differ, but the direction is the point. Our piece on where the days go in MRO lead time shows how to find yours.

## Perspective

Most MRO purchasing problems we hear about begin before purchasing. The request has no asset on it, the part number is a guess, the stock count is wrong. By the time a buyer sees it, the delay is already baked in.

That’s why we think requisitions belong inside the maintenance system. When the work order, the parts list, the on-hand quantity and the requisition sit together, the person asking sees stock before ordering and the approver sees which asset the money serves. MPulse includes purchase requisition, inventory management for parts and supplies, barcode scanning and ERP integration for exactly this reason.

Our advice is to pilot on 50 to 100 critical parts, fix the records, set the approval limits in writing, and then widen. Teams that try to load every item on day one spend months cleaning data they didn’t need yet.

Mark

## Running the process in MPulse

MPulse CMMS handles requisitions, work orders, parts inventory and reorder tracking in one place, and it integrates with major ERPs. Requesters are unlimited and free, so anyone who needs to raise a request can do so without adding a license. Professional is $29 per month per user and Advanced is $79 per month per user, and the pricing page shows what each includes. If you’re setting this up for the first time, implementation, training and consulting services are available, and the purchase requisition feature page shows the workflow.

## FAQ

### What are the steps of the MRO purchasing process?

Identify the need on a work order or stock trigger, check existing stock, source the item, raise a requisition for approval, issue a PO, receive and record the part, then match the invoice and review the supplier. The order is the same for a $20 consumable and a $5,000 motor; only the approval tier and sourcing route change.

### How is MRO different from direct purchasing and CAPEX?

Direct materials go into the product you sell and are planned from demand forecasts. MRO supports the assets and facilities that make the product, and its demand is often unpredictable. Capital expenditure covers large asset purchases; some companies, such as Northwest Pipe , group it in the same purchasing classification as MRO, so check how your finance team draws the line.

### Should every MRO item have a reorder point?

No. Set reorder points on parts you stock and use regularly, starting with a pilot of 50 to 100 items. One-off repair parts are better bought against a work order when needed. Critical spares may be held with no usage at all, based on the cost of downtime.

### What is a spot buy?

A spot buy is a one-off purchase outside your contracted suppliers to meet an immediate need, usually a breakdown. Keep them, but log them. A part that keeps showing up as a spot buy belongs in stock or on a contract.

## Sources

- Pennsylvania statewide MRO solicitation
- State of Indiana MRO RFP 18-038
- ProcRight: What Is MRO Procurement
- Defense Logistics Agency MRO customer guidance
- Zycus MRO Procurement Guide
- University of Colorado O&M standard operating procedures
- Illinois repair parts policy
- Emerson materials management white paper
- GSA Maintenance Repair Facility Supplies Generation 2
- Northwest Pipe Purchasing Manual 2025
- University of New Mexico centralized MRO scope of work
- Naval Postgraduate School 4PL study

## Recommended

- Purchase Order vs Work Order: What Sets Them Apart
- Purchase Order Receiving: How to Check, Record and Close
- Stop Downtime: Purchase Requisition Workflow for Purchasing & Finance