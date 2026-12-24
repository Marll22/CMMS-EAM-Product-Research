# How to Standardize Maintenance Across Multiple Sites

- **Source URL:** https://mpulsesoftware.com/blog/cmms/standardize-maintenance-across-sites/
- **Source Type:** Official Vendor
- **Format:** HTML (extracted Markdown)
- **Retrieved:** 2026-12-23

---

Standardizing maintenance across sites comes down to five shared things: one way of naming assets, one set of preventive maintenance (PM) templates, one set of failure codes, one work order format and one set of KPIs. All five have to live in a single computerized maintenance management system (CMMS), because a standard kept in binders and spreadsheets drifts site by site within a year. That’s why we build MPulse around customizable workflows and a shared calendar view across locations, so the standard is what each technician sees when a work order opens.

Visit

## TL;DR

- Start with one asset inventory and one naming convention (location, asset type, sequence), then build PM templates by asset type rather than by site.
- Standardize the data first: failure codes, priorities and work order fields. Without them, sites can’t be compared and problems stay invisible.
- Write each procedure once, have someone who didn’t write it verify it, and walk it through at the work location before approval.
- Allow local variation only where equipment, climate or regulation really differ, and record it as a named exception.
- Track PM compliance, schedule compliance, planned versus emergency work and backlog across the portfolio from one system.

## Table of Contents

- Why sites drift apart
- Build one asset inventory and one naming scheme
- Set PM standards by asset type, not by site
- Standardize procedures and how you approve them
- Fix the data: failure codes, priorities and work orders
- Handle compliance as part of the standard
- A rollout order that holds up
- KPIs that show the standard is working
- Our perspective
- Put the standard into one system
- FAQ
- Sources

## Why sites drift apart

Two plants buy the same air handler. One tags it “AHU-2 north,” the other “Rooftop unit 4.” One PM is quarterly filter changes with a belt check, the other is a monthly walk-by with no checklist. Failures get recorded as “broken,” “not cooling” and “fan issue.” Nobody planned for this. It happens because each site solved its own problem with whatever was at hand.

The cost shows up when someone has to look across the portfolio. Emerson’s reliability consultants compare maintenance data to financial reporting : if a dozen locations each report differently, rolling the numbers up takes orders of magnitude more work, and improvement opportunities stay hidden. The same paper describes a three-year rollout of consistent standards at PolyOne across more than 50 sites, with maintenance spending down 12% and planned work moving from 45% to 64% of work orders. That’s one company’s result, but it shows where the gain comes from: the same equipment doing the same job gets the same treatment everywhere.

For a facility manager, the practical symptoms are familiar. A repeat failure at one campus is a surprise at the next. A hospital building passes a documentation review while its sister building scrambles. A new technician transfers and has to relearn how work is requested, recorded and closed.

## Build one asset inventory and one naming scheme

Everything else depends on knowing what you own and calling it the same thing everywhere. Walk each site, pull the as-built drawings, and record every asset that matters on the same form.

The University of Houston’s PM program plan is a good model. It inventories equipment from as-built drawings and site visits, records each item on a standardized form, and assigns a 15-digit tag built from building number, room number, equipment category and sequence. It also ranks equipment using APPA Impact Levels, from Level 1 (statutory or code mandates) to Level 4 (inconvenience), before anything is entered in the CMMS. That ranking tells you which assets get the strictest PM routines and which can run on lighter ones.

Jefferson Lab’s CMMS workflow document uses a shorter pattern that’s easier to adopt: location, asset type and sequence number for assets, and location, asset type and frequency for PMs, with letter codes such as A for annual, Q for quarterly, M for monthly and W for weekly, plus multi-year codes like 3Y and 5Y. Whichever pattern you choose, three rules keep it working:

- The code must be readable by a technician standing in front of the equipment.
- It must be sortable, so a report can pull every chiller or every forklift across all sites.
- It must be owned by one person or group who approves new asset types, so sites can’t invent their own.
Asset tracking in MPulse holds each asset’s history in one record, which is what makes a naming scheme worth the effort: the code leads you to the repair history, the PM schedule and the parts used. Our CMMS and compliance guide covers how that history supports recordkeeping.

## Set PM standards by asset type, not by site

Once assets are named consistently, write PM templates against the asset type. A rooftop unit gets one template: tasks, frequency, estimated hours, required parts and the trade that performs it. Every site that owns a rooftop unit inherits it.

The University of Houston groups PM task lists by frequency and trade, which keeps schedules loadable and makes it obvious when an electrician is being asked to do a mechanic’s job. EPRI defines PM as regularly scheduled inspections, tests, services, repairs and replacements on a calendar or operating-time interval, and expects work packages to carry work procedures, maintenance procedures, operations procedures and permit or blocking procedures, with parts availability considered. Treat that as your checklist for what a complete template contains.

Where sites genuinely differ, handle it with a variant, not a rewrite. A coastal site may need more frequent corrosion inspections on the same asset type. A site under a stricter local code may need an added inspection step. Keep the base template identical, attach the variant to the specific site, and give it a reason in the record. When the base template improves, every site gets the improvement.

In MPulse, PM automation generates work orders on schedule, and the calendar interface shows what’s due by site, trade or technician so a supervisor sees the load at a glance. Our preventive maintenance software page describes how those schedules are set up, and our guide to preventive maintenance covers the basics for teams new to it.

## Standardize procedures and how you approve them

A template is only as good as the procedure behind it. The Department of Energy’s maintenance management guide is written for nuclear facilities, so most commercial sites don’t need its full rigor, but its approval path scales down well. Procedures should be accurate, complete, current and presented consistently, and they go through four stages: development, verification by reviewers who weren’t involved in writing, validation by walk-through at the work location, and approval by the maintenance manager or a designee.

The walk-through is the step most teams skip, and it’s the one that catches a procedure that reads fine at a desk and fails in a mechanical room. Do it at the site with the oldest or most awkward installation of that asset type. If the procedure works there, it’ll work elsewhere.

DOE guidance also separates three levels of procedure use : continuous use, where the procedure is in hand for safety-impacting or complex tasks; reference use, where it’s available in the work area; and information use, where it’s covered in training. Assigning one of these levels to each template saves you from writing a 12-step checklist for a light bulb swap, and from treating a lockout task as something a technician can do from memory.

Training belongs in the same cycle. When a procedure changes, the people at every site need to learn it the same way. Our training services help teams get comfortable with the system, and our consulting services are there for the design questions above.

## Fix the data: failure codes, priorities and work orders

This is the part that sounds like clerical work and turns out to decide whether the whole effort pays off. Emerson notes that inconsistent failure codes keep sites from recognizing that they have the same problem, and that the same equipment performing similar functions should get consistent procedures across plants.

Agree on a short list of each of these and lock them:

- Failure codes: a problem, a cause and an action, chosen from a pick list, with no free text as the only record.
- Priority levels: defined by consequence (safety, regulatory, production stop, comfort), so “urgent” means the same thing in every building.
- Work order types: PM, corrective, emergency, inspection and project work, so the planned-to-reactive ratio is meaningful.
- Required fields at closeout: labor hours, parts used, failure code and completion notes.
Contractor work belongs in the same structure. The General Services Administration’s national CMMS desk guide states that PM work orders include work performed by subcontractors, and that contractors manage their work orders in the system under their contracts, recording compliance activities too. A vendor who closes tickets in your system under your codes gives you data you can compare with your own crews. A vendor who emails a PDF gives you a filing problem. If you want to see what a clean work order contains, this walk-through on creating clear work orders is a useful starting point for the fields and flow.

We designed MPulse so that these fields, pick lists and approval steps can be customized once and applied across the organization, and our article on customizable maintenance workflows explains how clean data comes out of that. Requesters are a common sticking point at multi-site organizations, because every tenant, nurse, teacher or line operator who can report a problem needs a login. MPulse offers unlimited free requesters, so the request process can be the same for everyone without a per-user cost.

## Handle compliance as part of the standard

For healthcare, education and manufacturing sites, the standard is also your evidence. The GSA guide ties its CMMS to federal requirements including the Occupational Safety and Health Act, Clean Air Act, Safe Drinking Water Act, Resource Conservation and Recovery Act and Toxic Substance Control Act, with program staff verifying through the system that required tasks were performed. The lesson for any regulated operation is that the work order is the proof: dated, assigned, completed and retained.

When every site records inspections the same way, an audit stops being a site-by-site hunt. Our CMMS supports compliance and regulatory recordkeeping, personal qualification tracking and customizable workflows, so a task requiring a qualified person can be tied to who actually holds the qualification. Parts and supplies matter here too: inventory tracking and purchase requisitions let you standardize the materials catalog and see stock across locations, which our compliance guide discusses.

## A rollout order that holds up

Trying to standardize every site and every asset at once is where most programs stall. A sequence that works:

- Pick a pilot site with a motivated manager and a representative mix of equipment.
- Build the naming scheme, criticality ranking and failure code list there, and test them against two or three other sites on paper before locking.
- Create PM templates for the ten or twenty asset types that account for most of your work orders.
- Move the pilot site onto the templates, then add sites in waves, with the local lead involved in documenting any approved variant.
- Review the data after one full PM cycle and revise the codes that people misuse.
- Appoint a standards owner who approves changes, so the standard keeps evolving without splitting.
Expect resistance from experienced technicians whose way works. Ask them to write the procedure. The people who’ve been fixing the equipment for fifteen years know the steps that the manual leaves out, and a template with their name on it gets followed.

Our implementation services exist for exactly this stage: getting the data, workflows and users into the system in a structure that scales. Hosting is available as well, whether a site needs cloud or on-premise.

## KPIs that show the standard is working

Choose a few measures, define them once, and report them by site and for the portfolio. EPRI’s guideline suggests the corrective maintenance ratio, schedule compliance (planned hours against worked hours), planning effectiveness (estimated against actual hours), resource utilization, PM compliance (completed against scheduled PMs) and emergency work as a share of total hours.

For targets, AXA XL’s risk consulting guidance on maintenance program elements says a well-maintained facility reaches at least 85% overall schedule compliance and at least 95% on preventive and predictive tasks, keeps backlog within a two-to-four-week range, targets wrench time of 55% and aims for unscheduled downtime of no more than 2%.

| Measure | What it tells you | Reference target |
| PM compliance | Whether scheduled PMs actually get done | At least 95% for PM and predictive tasks |
| Schedule compliance | Whether planned work is completed as planned | At least 85% overall |
| Backlog | Whether work is piling up at a site | Two to four weeks |
| Wrench time | How much of a shift is hands-on work | 55% |
| Unscheduled downtime | The cost of failures to operations | No more than 2% |
These only mean something when every site counts them the same way. A site that closes PMs in bulk at month end will look perfect and tell you nothing. Graphical reporting in MPulse lets you set these views once and compare sites side by side. We claim up to 40% efficiency improvements among customers, and the way to find your own number is to baseline these measures before rollout and read them again after a full PM cycle.

## Our perspective

Most standardization projects we talk about start with a document and end with a spreadsheet nobody opens. The standard has to sit in the tool where the work is assigned, or it stays a suggestion.

That’s the reason we built MPulse around a calendar that makes the schedule visible to everyone, workflows that can be customized once and applied across sites, and integrations with ERP and building systems so data isn’t retyped. Compliance-heavy teams in healthcare, education and manufacturing get editions and add-ons suited to multi-site operations, and more than 3,500 customers use the platform.

If you’re deciding where to begin, begin with the naming scheme and the failure codes. They’re cheap, unglamorous and they decide whether every report afterward is believable.

Mark

## Put the standard into one system

MPulse gives multi-site teams one place for asset records, PM schedules, work orders, inventory, qualifications and reporting, with mobile access and barcode scanning for technicians in the field. The DataLink Integration Adapter and Single Sign On add-ons connect it to your ERP and identity systems, and the Resource Planning Dashboard helps with workload across locations. You can compare editions on our pricing page , see the add-ons , or review implementation, training and hosting services .

If you’d like to work with the system before you commit to a rollout plan, you can start a free trial .

## FAQ

### How many sites should I standardize first?

One pilot site, then two or three more in a second wave. The pilot proves your naming scheme and failure codes under real use, and the second wave tests whether they hold up on different equipment and management styles. After that, add sites in larger groups.

### What should stay different from site to site?

Anything driven by the equipment, the climate or the local code: inspection frequency on a coastal site, an extra step required by a municipality, a unique process line. Keep the base template identical and attach each difference as a documented variant with a reason, so it can be reviewed later.

### Do we need a CMMS to standardize maintenance?

A CMMS is what makes the standard enforceable. It generates PM work orders on schedule, forces the same fields and codes at closeout, and produces comparable reports across sites. Our implementation services help teams configure it around the standard they’ve designed.

### How long does a multi-site standardization take?

The PolyOne program described by Emerson ran three years across more than 50 sites. A smaller portfolio can move faster, but plan to review the data after at least one full PM cycle before calling the standard finished, since annual tasks only show up once a year.

## Sources

- Emerson Reliability Consulting: Achieving Top-Quartile Performance via an Enterprise-Wide Value Chain
- University of Houston: Preventive Maintenance Program (2022)
- Jefferson Lab: Facilities CMMS Workflow Management Process
- EPRI: Plant Maintenance Optimization Assessment Guideline
- U.S. Department of Energy: Nuclear Facility Maintenance Management Program Guide (G 433.1-1A)
- U.S. Department of Energy: archived Maintenance Management Program Guide
- GSA: PBS National CMMS Desk Guide (2019)
- AXA XL Risk Consulting: Maintenance Program Elements
- Creating clear work orders

## Recommended

- 6 Step Data Standardization for Maintenance Teams to Fix MTBF and MTTR
- Expand Your CMMS To Multiple Locations
- How to Prioritize Maintenance Tasks So You Can Get Stuff Done