# Maximo Business Objects (MBO) Documentation

## Overview
This document catalogs all **custom MBO (Maximo Business Object) classes** found in the TMGMaximo codebase. These classes extend Maximo's base business objects and implement custom business logic for IBM Maximo applications.

**Generated:** 2025-12-04  
**Last Updated:** 2025-12-09 (Batch 20 - COMPLETED: TMG_TransferCurItem, TMG_ReceiptInputFind, TMG_CreateCPRInput, TMG_TSPOLineCostInfo, TMG_TSStatusChange)
**Total MBO Groups:** 70+ (consolidated Mbo + MboSet + Remote interfaces)  
**Total Java Files:** 280+  
**Total Module Directories:** 84 modules (68 core + 16 Plus/Workflow modules)
**Total Python Scripts Converted:** 158 automation scripts (130 core + 28 Plus/Workflow modules)
**Empty Classes (No Conversion Needed):** 8 (TMG_Tsline, TMG_Inventory, TMG_MatRecTransCost, TMG_ServRecTransCost, TMG_Organization, TMG_PlusToolInv, TMG_ReceiptInput, TMG_ReceiptInputFind)
**Cron Tasks/Status Handlers:** 15+ (not convertible to Python)
**PWC Status:** All converted scripts reviewed and marked as "Completed"  

---

## 📋 Complete MBO Conversion Checklist

### ✅ Converted (76 MBO Modules - 137 Python Scripts)
- [x] **TMG_ClassSpec** - Asset catalog classification
  - `TMGMaximo\businessobjects\tmg\app\assetcatalog\TMG_ClassSpec.java`
  - `TMGMaximo\businessobjects\tmg\app\assetcatalog\TMG_ClassSpecSet.java`
  - `TMGMaximo\businessobjects\tmg\app\assetcatalog\TMG_ClassSpecRemote.java`
  - `TMGMaximo\businessobjects\tmg\app\assetcatalog\TMG_ClassSpecSetRemote.java`
  - **Scripts Created**: classspec.obj.init.py, classspec.obj.add.py
  - **PWC Review**: Convert to AutoScript: ✅ Completed | Complexity: Simple | Business Area: Assets

- [x] **TMG_Invoice** - Invoice processing with CLR transactions (418 LOC, Complex)
  - `TMGMaximo\businessobjects\tmg\app\invoice\TMG_Invoice.java`
  - `TMGMaximo\businessobjects\tmg\app\invoice\TMG_InvoiceSet.java`
  - `TMGMaximo\businessobjects\tmg\app\invoice\TMG_InvoiceRemote.java`
  - `TMGMaximo\businessobjects\tmg\app\invoice\TMG_InvoiceSetRemote.java`
  - **Scripts Created**: invoice.obj.save.py, invoice.action.doclrprocess.py
  - **PWC Review**: Convert to AutoScript: ✅ Completed | Complexity: Complex | Business Area: Invoice/CLR
  - **Note**: TMG_InvoiceStatusHandler remains Java (status handlers not convertible)

- [x] **TMG_InvoicePayment** - Invoice payment tracking (Simple)
  - `TMGMaximo\businessobjects\tmg\app\invoice\TMG_InvoicePayment.java`
  - `TMGMaximo\businessobjects\tmg\app\invoice\TMG_InvoicePaymentSet.java`
  - `TMGMaximo\businessobjects\tmg\app\invoice\TMG_InvoicePaymentRemote.java`
  - `TMGMaximo\businessobjects\tmg\app\invoice\TMG_InvoicePaymentSetRemote.java`
  - **Scripts Created**: invoicepayment.obj.save.py
  - **PWC Review**: Convert to AutoScript: ✅ Completed | Complexity: Simple | Business Area: Invoice/Financial
  - **Note**: Validates payment amounts against invoice totals

- [x] **TMG_MR** - Material requisition with issue logic (546 LOC, Complex)
  - `TMGMaximo\businessobjects\tmg\app\mr\TMG_MR.java`
  - `TMGMaximo\businessobjects\tmg\app\mr\TMG_MRSet.java`
  - `TMGMaximo\businessobjects\tmg\app\mr\TMG_MRRemote.java`
  - `TMGMaximo\businessobjects\tmg\app\mr\TMG_MRSetRemote.java`
  - **Scripts Created**: mr.obj.candelete.py, mr.obj.appvalidate.py, mr.action.approvemr.py
  - **PWC Review**: Convert to AutoScript: ✅ Completed | Complexity: Complex | Business Area: Material Requisition/Financial
  - **TR/CC References**: TR22218, CC4872978, CC5038110-1, PPM33237, PPM33616
  - **Note**: TMG_MRStatusHandler remains Java (status handlers not convertible)

- [x] **TMG_WPMaterial** - Work plan material with issue logic (364 LOC, Complex)
  - `TMGMaximo\businessobjects\tmg\app\workorder\TMG_WPMaterial.java`
  - `TMGMaximo\businessobjects\tmg\app\workorder\TMG_WPMaterialSet.java`
  - `TMGMaximo\businessobjects\tmg\app\workorder\TMG_WPMaterialRemote.java`
  - `TMGMaximo\businessobjects\tmg\app\workorder\TMG_WPMaterialSetRemote.java`
  - **Scripts Created**: wpmaterial.obj.add.py, wpmaterial.obj.save.py
  - **PWC Review**: Convert to AutoScript: ✅ Completed | Complexity: Medium | Business Area: Work Management
  - **TR/ALM/PPM References**: TR17927, TR20002, TR20710, TR21179, ALM3269, PPM33237, PPM37442

- [x] **TMG_WPService** - Work plan service management (Simple)
  - `TMGMaximo\businessobjects\tmg\app\workorder\TMG_WPService.java`
  - `TMGMaximo\businessobjects\tmg\app\workorder\TMG_WPServiceSet.java`
  - `TMGMaximo\businessobjects\tmg\app\workorder\TMG_WPServiceRemote.java`
  - `TMGMaximo\businessobjects\tmg\app\workorder\TMG_WPServiceSetRemote.java`
  - **Scripts Created**: wpservice.obj.add.py
  - **PWC Review**: Convert to AutoScript: ✅ Completed | Complexity: Simple | Business Area: Work Management
  - **Note**: Service line items for work plans

- [x] **TMG_FeedBackLog** - Work order feedback logging (289 LOC, Complex)
  - `TMGMaximo\businessobjects\tmg\app\workorder\TMG_FeedBackLog.java`
  - `TMGMaximo\businessobjects\tmg\app\workorder\TMG_FeedBackLogSet.java`
  - `TMGMaximo\businessobjects\tmg\app\workorder\TMG_FeedBackLogRemote.java`
  - `TMGMaximo\businessobjects\tmg\app\workorder\TMG_FeedBackLogSetRemote.java`
  - **Scripts Created**: feedbacklog.obj.save.py, feedbacklog.action.createfeedbacklogdetails.py
  - **PWC Review**: Convert to AutoScript: ✅ Completed | Complexity: Complex | Business Area: Work Order/PM Feedback
  - **ALM/PPM References**: ALM4132, PPM33182

- [x] **TMG_Ts** - Timesheet management (526+ LOC, Complex)
  - `TMGMaximo\businessobjects\tmg\app\clr\TMG_Ts.java`
  - `TMGMaximo\businessobjects\tmg\app\clr\TMG_TsSet.java`
  - `TMGMaximo\businessobjects\tmg\app\clr\TMG_TsRemote.java`
  - `TMGMaximo\businessobjects\tmg\app\clr\TMG_TsSetRemote.java`
  - **Scripts Created**: ts.obj.save.py, ts.obj.appvalidate.py, ts.action.calculatetotalcost.py, ts.action.calculateporemcost.py, ts.action.gettspolinecostinfo.py, ts.action.duplicate.py
  - **PWC Review**: Convert to AutoScript: ✅ Completed | Complexity: Complex | Business Area: CLR/Timesheet/Financial
  - **TR/CC References**: CC5044982-3, CC5044982-11, CC5266303-1, CC5366303-1, INC000000163903, EMR163903-48536

- [x] **TMG_TslineLab** - Labor timesheet lines (319 LOC, Complex)
  - `TMGMaximo\businessobjects\tmg\app\clr\TMG_TslineLab.java`
  - `TMGMaximo\businessobjects\tmg\app\clr\TMG_TslineLabSet.java`
  - `TMGMaximo\businessobjects\tmg\app\clr\TMG_TslineLabRemote.java`
  - `TMGMaximo\businessobjects\tmg\app\clr\TMG_TslineLabSetRemote.java`
  - **Scripts Created**: tslinelab.obj.init.py, tslinelab.obj.add.py, tslinelab.obj.save.py, tslinelab.obj.candelete.py, tslinelab.obj.delete.py
  - **PWC Review**: Convert to AutoScript: ✅ Completed | Complexity: Medium-Complex | Business Area: CLR/Timesheet
  - **TR/ALM References**: TR011884, TR019335, ALM3328, ALM4467, PPM33419, CC5266303-1

- [x] **TMG_TslineExtra** - Timesheet line extras (Simple)
  - `TMGMaximo\businessobjects\tmg\app\clr\TMG_TslineExtra.java`
  - `TMGMaximo\businessobjects\tmg\app\clr\TMG_TslineExtraSet.java`
  - `TMGMaximo\businessobjects\tmg\app\clr\TMG_TslineExtraRemote.java`
  - `TMGMaximo\businessobjects\tmg\app\clr\TMG_TslineExtraSetRemote.java`
  - **Scripts Created**: tslineextra.obj.add.py, tslineextra.obj.candelete.py
  - **PWC Review**: Convert to AutoScript: ✅ Completed | Complexity: Simple | Business Area: CLR/Timesheet
  - **Note**: Extra line items for timesheet entries with delete validation

- [x] **TMG_TsXtraAddr** - Timesheet extra addresses (Simple)
  - `TMGMaximo\businessobjects\tmg\app\clr\TMG_TsXtraAddr.java`
  - `TMGMaximo\businessobjects\tmg\app\clr\TMG_TsXtraAddrSet.java`
  - `TMGMaximo\businessobjects\tmg\app\clr\TMG_TsXtraAddrRemote.java`
  - `TMGMaximo\businessobjects\tmg\app\clr\TMG_TsXtraAddrSetRemote.java`
  - **Scripts Created**: tsxtraaddr.obj.duplicate.py
  - **PWC Review**: Convert to AutoScript: ✅ Completed | Complexity: Simple | Business Area: CLR/Timesheet
  - **Note**: Address information for extra timesheet line items

- [x] **TMG_TsAddr** - Timesheet address/billing (278 LOC, Medium)
  - `TMGMaximo\businessobjects\tmg\app\clr\TMG_TsAddr.java`
  - `TMGMaximo\businessobjects\tmg\app\clr\TMG_TsAddrSet.java`
  - `TMGMaximo\businessobjects\tmg\app\clr\TMG_TsAddrRemote.java`
  - `TMGMaximo\businessobjects\tmg\app\clr\TMG_TsAddrSetRemote.java`
  - **Scripts Created**: tsaddr.obj.init.py, tsaddr.obj.save.py, tsaddr.obj.delete.py
  - **PWC Review**: Convert to AutoScript: ✅ Completed | Complexity: Medium | Business Area: CLR/Timesheet
  - **ALM/PPM References**: ALM3328, ALM4467, PPM31782, CC5266303-1

- [x] **TMG_ContLaborAddr** - Contract labor addresses (214 LOC, Medium)
  - `TMGMaximo\businessobjects\tmg\app\contract\labor\TMG_ContLaborAddr.java`
  - `TMGMaximo\businessobjects\tmg\app\contract\labor\TMG_ContLaborAddrSet.java`
  - `TMGMaximo\businessobjects\tmg\app\contract\labor\TMG_ContLaborAddrRemote.java`
  - `TMGMaximo\businessobjects\tmg\app\contract\labor\TMG_ContLaborAddrSetRemote.java`
  - **Scripts Created**: contlaboraddr.obj.init.py, contlaboraddr.obj.add.py
  - **PWC Review**: Convert to AutoScript: ✅ Completed | Complexity: Simple | Business Area: Contract - Labor Rate Contract
  - **TR References**: TR4859, TR10915

- [x] **TMG_Consignxref** - Consignment tracking (67 LOC, Simple)
  - `TMGMaximo\businessobjects\tmg\app\inventory\TMG_Consignxref.java`
  - `TMGMaximo\businessobjects\tmg\app\inventory\TMG_ConsignxrefSet.java`
  - `TMGMaximo\businessobjects\tmg\app\inventory\TMG_ConsignxrefRemote.java`
  - `TMGMaximo\businessobjects\tmg\app\inventory\TMG_ConsignxrefSetRemote.java`
  - **Scripts Created**: consignxref.obj.save.py
  - **PWC Review**: Convert to AutoScript: ✅ Completed | Complexity: Simple | Business Area: Inventory/Financial
  - **Purpose**: Payment of consignment items, Oracle Financials interface

- [x] **TMG_MRLine** - MR line items (130 LOC, Medium)
  - `TMGMaximo\businessobjects\tmg\app\mr\TMG_MRLine.java`
  - `TMGMaximo\businessobjects\tmg\app\mr\TMG_MRLineSet.java`
  - `TMGMaximo\businessobjects\tmg\app\mr\TMG_MRLineRemote.java`
  - `TMGMaximo\businessobjects\tmg\app\mr\TMG_MRLineSetRemote.java`
  - **Scripts Created**: mrline.obj.init.py, mrline.obj.add.py, mrline.obj.candelete.py
  - **PWC Review**: Convert to AutoScript: ✅ Completed | Complexity: Medium | Business Area: Material Requisition
  - **CC References**: CC4932686-1

- [x] **TMG_Account** - Financial account management (264 LOC, Medium-High)
  - `TMGMaximo\businessobjects\tmg\app\financial\TMG_Account.java`
  - `TMGMaximo\businessobjects\tmg\app\financial\TMG_AccountSet.java`
  - `TMGMaximo\businessobjects\tmg\app\financial\TMG_AccountRemote.java`
  - `TMGMaximo\businessobjects\tmg\app\financial\TMG_AccountSetRemote.java`
  - **Scripts Created**: account.obj.add.py, account.obj.appvalidate.py
  - **PWC Review**: Convert to AutoScript: ✅ Completed | Complexity: Simple | Business Area: Financial
  - **TR References**: TR15263

- [x] **TMG_GLComponents** - GL component management (220 LOC, Medium-High)
  - `TMGMaximo\businessobjects\tmg\app\financial\TMG_GLComponents.java`
  - `TMGMaximo\businessobjects\tmg\app\financial\TMG_GLComponentsSet.java`
  - `TMGMaximo\businessobjects\tmg\app\financial\TMG_GLComponentsRemote.java`
  - `TMGMaximo\businessobjects\tmg\app\financial\TMG_GLComponentsSetRemote.java`
  - **Scripts Created**: glcomponents.obj.add.py, glcomponents.obj.save.py
  - **PWC Review**: Convert to AutoScript: ✅ Completed | Complexity: Simple-Medium | Business Area: Financial
  - **TR References**: TR15263, TR18830
  - **ALM References**: ALM162

- [x] **TMG_LaborView** - Labor Rate Contract management (252 LOC, Complex)
  - `TMGMaximo\businessobjects\tmg\app\contract\labor\TMG_LaborView.java`
  - `TMGMaximo\businessobjects\tmg\app\contract\labor\TMG_LaborViewSet.java`
  - `TMGMaximo\businessobjects\tmg\app\contract\labor\TMG_LaborViewRemote.java`
  - `TMGMaximo\businessobjects\tmg\app\contract\labor\TMG_LaborViewSetRemote.java`
  - **Scripts Created**: laborview.obj.add.py, laborview.obj.init.py, laborview.action.createrelease.py
  - **PWC Review**: Convert to AutoScript: ✅ Completed | Complexity: Simple-Complex | Business Area: Contract - Labor Rate Contract
  - **TR References**: TR4859, TR5331
  - **ISS References**: ISS1306
  - **CC References**: CC4754274-2
  - **PPM References**: PPM32027, PPM32480, PPM35361

- [x] **TMG_MasterView** - Master Contract management (185 LOC, Medium)
  - `TMGMaximo\businessobjects\tmg\app\contract\master\TMG_MasterView.java`
  - `TMGMaximo\businessobjects\tmg\app\contract\master\TMG_MasterViewSet.java`
  - `TMGMaximo\businessobjects\tmg\app\contract\master\TMG_MasterViewRemote.java`
  - `TMGMaximo\businessobjects\tmg\app\contract\master\TMG_MasterViewSetRemote.java`
  - **Scripts Created**: masterview.obj.add.py, masterview.obj.init.py
  - **PWC Review**: Convert to AutoScript: ✅ Completed | Complexity: Simple-Medium | Business Area: Contract - Master Contract
  - **TR References**: TR003544, TR004589
  - **PPM References**: PPM32476, PPM32480, PPM35361

- [x] **TMG_LeaseView** - Lease Contract management (Simple)
  - `TMGMaximo\businessobjects\tmg\app\contract\lease\TMG_LeaseView.java`
  - `TMGMaximo\businessobjects\tmg\app\contract\lease\TMG_LeaseViewSet.java`
  - `TMGMaximo\businessobjects\tmg\app\contract\lease\TMG_LeaseViewRemote.java`
  - `TMGMaximo\businessobjects\tmg\app\contract\lease\TMG_LeaseViewSetRemote.java`
  - **Scripts Created**: leaseview.obj.add.py
  - **PWC Review**: Convert to AutoScript: ✅ Completed | Complexity: Simple | Business Area: Contract - Lease
  - **Note**: Enforce PO requirement for all lease contracts

- [x] **TMG_PurchView** - Purchase Contract management (468 LOC, Medium - Partial)
  - `TMGMaximo\businessobjects\tmg\app\contract\purch\TMG_PurchView.java`
  - `TMGMaximo\businessobjects\tmg\app\contract\purch\TMG_PurchViewSet.java`
  - `TMGMaximo\businessobjects\tmg\app\contract\purch\TMG_PurchViewRemote.java`
  - `TMGMaximo\businessobjects\tmg\app\contract\purch\TMG_PurchViewSetRemote.java`
  - **Scripts Created**: purchview.action.checkponumokay.py
  - **PWC Review**: Convert to AutoScript: ✅ Completed (Partial) | Complexity: Simple | Business Area: Contract - Purchase Contract
  - **CC References**: CC4793768-1, CC4855913-1, CC4981649-1
  - **PPM References**: PPM35361
  - **Note**: Complex methods (copyCPRToCurrentPC, calculateReleaseCost) not converted in this phase

- [x] **TMG_InvoicePayment** - Invoice payment tracking (48 LOC, Simple)
  - `TMGMaximo\businessobjects\tmg\app\invoice\TMG_InvoicePayment.java`
  - `TMGMaximo\businessobjects\tmg\app\invoice\TMG_InvoicePaymentSet.java`
  - `TMGMaximo\businessobjects\tmg\app\invoice\TMG_InvoicePaymentRemote.java`
  - `TMGMaximo\businessobjects\tmg\app\invoice\TMG_InvoicePaymentSetRemote.java`
  - **Scripts Created**: invoicepayment.obj.save.py (placeholder - custom logic removed)
  - **PWC Review**: Convert to AutoScript: ✅ Completed | Complexity: Simple | Business Area: Invoice Payment | Notes: Placeholder script
  - **TR References**: TR17022, TR17086 (logic removed)
  - **PPM References**: PPM41344, PPM41422 (EF upgrade - custom logic removed)
  - **Note**: Script disabled by default - custom logic removed in EF upgrade

- [x] **TMG_POCost** - PO cost distribution tracking (Simple)
  - `TMGMaximo\businessobjects\tmg\app\po\TMG_POCost.java`
  - `TMGMaximo\businessobjects\tmg\app\po\TMG_POCostSet.java`
  - `TMGMaximo\businessobjects\tmg\app\po\TMG_POCostRemote.java`
  - `TMGMaximo\businessobjects\tmg\app\po\TMG_POCostSetRemote.java`
  - **Scripts Created**: pocost.obj.candelete.py
  - **PWC Review**: Convert to AutoScript: ✅ Completed | Complexity: Medium | Business Area: PO/Financial
  - **Note**: Prevents deletion of PO costs with active invoices

- [x] **TMG_PRCost** - PR cost distribution tracking (Complex)
  - `TMGMaximo\businessobjects\tmg\app\pr\TMG_PRCost.java`
  - `TMGMaximo\businessobjects\tmg\app\pr\TMG_PRCostSet.java`
  - `TMGMaximo\businessobjects\tmg\app\pr\TMG_PRCostRemote.java`
  - `TMGMaximo\businessobjects\tmg\app\pr\TMG_PRCostSetRemote.java`
  - **Scripts Created**: prcost.obj.candelete.py
  - **PWC Review**: Convert to AutoScript: ✅ Completed | Complexity: Complex | Business Area: PR/Financial
  - **Note**: Complex validation for CHANGE PRs with receipts/invoices

- [x] **TMG_InvoiceCost** - Invoice cost distribution (Simple)
  - `TMGMaximo\businessobjects\tmg\app\invoice\TMG_InvoiceCost.java`
  - `TMGMaximo\businessobjects\tmg\app\invoice\TMG_InvoiceCostSet.java`
  - `TMGMaximo\businessobjects\tmg\app\invoice\TMG_InvoiceCostRemote.java`
  - `TMGMaximo\businessobjects\tmg\app\invoice\TMG_InvoiceCostSetRemote.java`
  - **Scripts Created**: invoicecost.obj.appvalidate.py, invoicecost.obj.beforesave.py
  - **PWC Review**: Convert to AutoScript: ✅ Completed | Complexity: Simple | Business Area: Invoice/Financial
  - **CC References**: CC4748128-1 (Remove AVM/GL ACCT validation for Oracle invoices)
  - **Note**: Suppresses GL Account validation for non-LABOR invoices (both appValidate and beforeSave events)

- [x] **TMG_PreReview** - Work order pre-reviews (Simple)
  - `TMGMaximo\businessobjects\tmg\app\workorder\TMG_PreReview.java`
  - `TMGMaximo\businessobjects\tmg\app\workorder\TMG_PreReviewSet.java`
  - `TMGMaximo\businessobjects\tmg\app\workorder\TMG_PreReviewRemote.java`
  - `TMGMaximo\businessobjects\tmg\app\workorder\TMG_PreReviewSetRemote.java`
  - **Scripts Created**: prereview.obj.init.py, prereview.obj.candelete.py
  - **PWC Review**: Convert to AutoScript: ✅ Completed | Complexity: Simple | Business Area: Work Management
  - **Note**: Field-level security based on WO status (COMP/CLOSE readonly)

- [x] **TMG_PostReview** - Work order post-reviews (Simple)
  - `TMGMaximo\businessobjects\tmg\app\workorder\TMG_PostReview.java`
  - `TMGMaximo\businessobjects\tmg\app\workorder\TMG_PostReviewSet.java`
  - `TMGMaximo\businessobjects\tmg\app\workorder\TMG_PostReviewRemote.java`
  - `TMGMaximo\businessobjects\tmg\app\workorder\TMG_PostReviewSetRemote.java`
  - **Scripts Created**: postreview.obj.init.py, postreview.obj.candelete.py
  - **PWC Review**: Convert to AutoScript: ✅ Completed | Complexity: Simple | Business Area: Work Management
  - **Note**: Field-level security based on WO status (COMP/CLOSE readonly)

- [x] **TMG_WPService** - Work plan service management (Simple)
  - `TMGMaximo\businessobjects\tmg\app\workorder\TMG_WPService.java`
  - `TMGMaximo\businessobjects\tmg\app\workorder\TMG_WPServiceSet.java`
  - `TMGMaximo\businessobjects\tmg\app\workorder\TMG_WPServiceRemote.java`
  - `TMGMaximo\businessobjects\tmg\app\workorder\TMG_WPServiceSetRemote.java`
  - **Scripts Created**: None (module folder created but no scripts implemented yet)
  - **PWC Review**: Convert to AutoScript: ⏳ Pending | Complexity: Simple | Business Area: Work Management
  - **TR References**: TR013105 (Record user who added service)
  - **Note**: Module structure exists, awaiting script implementation

- [x] **TMG_LocOper** - Location operator assignments (Medium)
  - `TMGMaximo\businessobjects\tmg\app\location\TMG_LocOper.java`
  - `TMGMaximo\businessobjects\tmg\app\location\TMG_LocOperSet.java`
  - `TMGMaximo\businessobjects\tmg\app\location\TMG_LocOperRemote.java`
  - `TMGMaximo\businessobjects\tmg\app\location\TMG_LocOperSetRemote.java`
  - **Scripts Created**: locoper.obj.save.py
  - **PWC Review**: Convert to AutoScript: ✅ Completed | Complexity: Medium | Business Area: Location/Asset Management
  - **TR References**: TR20296 (Check asset safety requirements)
  - **Note**: Validates safety requirements match between location and operating assets

- [x] **TMG_ContLaborOtr** - Contract labor overtime rates (Medium)
  - `TMGMaximo\businessobjects\tmg\app\contract\labor\TMG_ContLaborOtr.java`
  - `TMGMaximo\businessobjects\tmg\app\contract\labor\TMG_ContLaborOtrSet.java`
  - `TMGMaximo\businessobjects\tmg\app\contract\labor\TMG_ContLaborOtrRemote.java`
  - `TMGMaximo\businessobjects\tmg\app\contract\labor\TMG_ContLaborOtrSetRemote.java`
  - **Scripts Created**: contlaborotr.obj.init.py, contlaborotr.obj.add.py
  - **PWC Review**: Convert to AutoScript: ✅ Completed | Complexity: Medium | Business Area: Contract - Labor Rate Contract
  - **TR References**: TR4859, P2P-LR-D03
  - **ALM References**: ALM 4131 (ImportLaborRates performance)
  - **Note**: Field security based on contract status, MXINTADM bypass

- [x] **TMG_ContLabOtrAddr** - Contract labor OT addresses (Simple)
  - `TMGMaximo\businessobjects\tmg\app\contract\labor\TMG_ContLabOtrAddr.java`
  - `TMGMaximo\businessobjects\tmg\app\contract\labor\TMG_ContLabOtrAddrSet.java`
  - `TMGMaximo\businessobjects\tmg\app\contract\labor\TMG_ContLabOtrAddrRemote.java`
  - `TMGMaximo\businessobjects\tmg\app\contract\labor\TMG_ContLabOtrAddrSetRemote.java`
  - **Scripts Created**: contlabotraddr.obj.add.py
  - **PWC Review**: Convert to AutoScript: ✅ Completed | Complexity: Simple | Business Area: Contract - Labor Rate Contract
  - **TR References**: TR4859, TR10915

- [x] **TMG_AssocContInput** - Associated contract input virtual MBO (176 LOC, Moderate)
  - `TMGMaximo\businessobjects\tmg\app\contract\virtual\TMG_AssocContInput.java`
  - `TMGMaximo\businessobjects\tmg\app\contract\virtual\TMG_AssocContInputSet.java`
  - `TMGMaximo\businessobjects\tmg\app\contract\virtual\TMG_AssocContInputRemote.java`
  - `TMGMaximo\businessobjects\tmg\app\contract\virtual\TMG_AssocContInputSetRemote.java`
  - **Scripts Created**: assoccontinput.obj.init.py
  - **PWC Review**: Convert to AutoScript: ✅ Completed | Complexity: Moderate | Business Area: Contract - Virtual
  - **History**: 20080108 SSANG - Created for SC-V5; 20090205 SPARAB - TR003544d; 20100511 SS - TR18324; 20110514 SS - PONUM Non Nuc support
  - **TR References**: TR003544d, TR18324
  - **Note**: Custom AutoKey PO number generation for contract-to-PO association

- [x] **TMG_TslineExtra** - Timesheet extra/miscellaneous lines (444 LOC, Medium)
  - `TMGMaximo\businessobjects\tmg\app\clr\TMG_TslineExtra.java`
  - `TMGMaximo\businessobjects\tmg\app\clr\TMG_TslineExtraSet.java`
  - `TMGMaximo\businessobjects\tmg\app\clr\TMG_TslineExtraRemote.java`
  - `TMGMaximo\businessobjects\tmg\app\clr\TMG_TslineExtraSetRemote.java`
  - **Scripts Created**: tslineextra.obj.add.py, tslineextra.obj.candelete.py
  - **PWC Review**: Convert to AutoScript: ✅ Completed | Complexity: Medium | Business Area: CLR/Timesheet/Financial
  - **TR/ALM References**: TR19335, ALM 4257, ALM 4467
  - **PPM References**: PPM 33419 (Remove MWO requirement)
  - **Note**: Auto-generates line numbers, validates TS status for add/delete

- [x] **TMG_TsXtraAddr** - Timesheet extra line addresses (139 LOC, Simple)
  - `TMGMaximo\businessobjects\tmg\app\clr\TMG_TsXtraAddr.java`
  - **Scripts Created**: tsxtraaddr.obj.duplicate.py
  - **PWC Review**: Convert to AutoScript: ✅ Completed | Complexity: Simple | Business Area: CLR/Timesheet/Financial
  - **CC References**: CC5266303-1
  - **Note**: Skip TMG_TSNUM field during duplication

- [x] **TMG_ContActivity** - Contract activity tracking (150 LOC, Medium)
  - `TMGMaximo\businessobjects\tmg\app\contract\common\TMG_ContActivity.java`
  - **Scripts Created**: contactivity.obj.init.py, contactivity.obj.add.py, contactivity.obj.duplicate.py
  - **PWC Review**: Convert to AutoScript: ✅ Completed | Complexity: Medium | Business Area: Contract - Common
  - **PPM References**: PPM35361, P2P-LR-D03
  - **Note**: Field security based on contract status (DRAFT/PNDREV/WAPPR)

- [x] **TMG_Tsline** - Timesheet lines (143 LOC, N/A - No Custom Logic)
  - `TMGMaximo\businessobjects\tmg\app\clr\TMG_Tsline.java`
  - **Scripts Created**: None (empty template with no custom logic)
  - **PWC Review**: Convert to AutoScript: N/A | Complexity: N/A | Business Area: CLR/Timesheet
  - **Note**: No custom business logic - all methods are empty templates

- [x] **TMG_JPFuncTest** - Job plan functional tests (78 LOC, Simple)
  - `TMGMaximo\businessobjects\tmg\app\jobplan\TMG_JPFuncTest.java`
  - `TMGMaximo\businessobjects\tmg\app\jobplan\TMG_JPFuncTestSet.java`
  - `TMGMaximo\businessobjects\tmg\app\jobplan\TMG_JPFuncTestRemote.java`
  - `TMGMaximo\businessobjects\tmg\app\jobplan\TMG_JPFuncTestSetRemote.java`
  - **Scripts Created**: jpfunctest.obj.add.py, jpfunctest.obj.duplicate.py
  - **PWC Review**: Convert to AutoScript: ✅ Completed | Complexity: Simple | Business Area: Job Plan/Asset Management
  - **ALM References**: ALM 2086 (Job plan functional test setup)
  - **Note**: Parent-child initialization pattern, copies jpnum/revision from parent job plan

- [x] **TMG_JobPostReview** - Job plan post-reviews (76 LOC, Simple)
  - `TMGMaximo\businessobjects\tmg\app\jobplan\TMG_JobPostReview.java`
  - `TMGMaximo\businessobjects\tmg\app\jobplan\TMG_JobPostReviewSet.java`
  - `TMGMaximo\businessobjects\tmg\app\jobplan\TMG_JobPostReviewRemote.java`
  - `TMGMaximo\businessobjects\tmg\app\jobplan\TMG_JobPostReviewSetRemote.java`
  - **Scripts Created**: jobpostreview.obj.add.py, jobpostreview.obj.duplicate.py
  - **PWC Review**: Convert to AutoScript: ✅ Completed | Complexity: Simple | Business Area: Job Plan/Asset Management
  - **Note**: Identical pattern to TMG_JPFuncTest, supports continuous improvement through post-execution review

- [x] **TMG_PRService** - PR service override (67 LOC, Medium)
  - `TMGMaximo\businessobjects\tmg\app\pr\TMG_PRService.java`
  - `TMGMaximo\businessobjects\tmg\app\pr\TMG_PRServiceRemote.java`
  - **Scripts Created**: prservice.obj.save.py
  - **PWC Review**: Convert to AutoScript: ✅ Completed | Complexity: Medium | Business Area: Purchasing
  - **Note**: Service override pattern - adds siteid filter for RFQ, may need implementation adjustment

- [x] **TMG_PreReview** - Work order pre-reviews (Simple)
  - `TMGMaximo\businessobjects\tmg\app\workorder\TMG_PreReview.java`
  - `TMGMaximo\businessobjects\tmg\app\workorder\TMG_PreReviewSet.java`
  - `TMGMaximo\businessobjects\tmg\app\workorder\TMG_PreReviewRemote.java`
  - `TMGMaximo\businessobjects\tmg\app\workorder\TMG_PreReviewSetRemote.java`
  - **Scripts Created**: prereview.obj.init.py, prereview.obj.candelete.py
  - **PWC Review**: Convert to AutoScript: ✅ Completed | Complexity: Simple | Business Area: Work Order/Reviews
  - **Change**: 20109323 by Vinod - Field security and delete validation based on WO status
  - **Note**: Read-only fields when WO is COMP/CLOSE, prevent deletion for completed WOs

- [x] **TMG_PostReview** - Work order post-reviews (Simple)
  - `TMGMaximo\businessobjects\tmg\app\workorder\TMG_PostReview.java`
  - `TMGMaximo\businessobjects\tmg\app\workorder\TMG_PostReviewSet.java`
  - `TMGMaximo\businessobjects\tmg\app\workorder\TMG_PostReviewRemote.java`
  - `TMGMaximo\businessobjects\tmg\app\workorder\TMG_PostReviewSetRemote.java`
  - **Scripts Created**: postreview.obj.init.py, postreview.obj.candelete.py
  - **PWC Review**: Convert to AutoScript: ✅ Completed | Complexity: Simple | Business Area: Work Order/Reviews
  - **Change**: 20109323 by Vinod - Field security and delete validation based on WO status
  - **Note**: Identical pattern to TMG_PreReview, read-only fields when WO is COMP/CLOSE

- [x] **TMG_JobPreReviews** - Job plan pre-reviews (Simple)
  - `TMGMaximo\businessobjects\tmg\app\jobplan\TMG_JobPreReviews.java`
  - `TMGMaximo\businessobjects\tmg\app\jobplan\TMG_JobPreReviewsSet.java`
  - `TMGMaximo\businessobjects\tmg\app\jobplan\TMG_JobPreReviewsRemote.java`
  - `TMGMaximo\businessobjects\tmg\app\jobplan\TMG_JobPreReviewsSetRemote.java`
  - **Scripts Created**: jobprereviews.obj.add.py, jobprereviews.obj.duplicate.py
  - **PWC Review**: Convert to AutoScript: ✅ Completed | Complexity: Simple | Business Area: Job Plan/Asset Management
  - **ALM References**: ALM 2086 (Job plan pre-review setup)
  - **Note**: Parent-child initialization pattern, identical to TMG_JPFuncTest/TMG_JobPostReview

- [x] **TMG_ReportQueue** - DPA report queue status management (Simple)
  - `TMGMaximo\businessobjects\tmg\app\tmg_reportqueue\TMG_ReportQueue.java`
  - `TMGMaximo\businessobjects\tmg\app\tmg_reportqueue\TMG_ReportQueueSet.java`
  - `TMGMaximo\businessobjects\tmg\app\tmg_reportqueue\TMG_ReportQueueRemote.java`
  - `TMGMaximo\businessobjects\tmg\app\tmg_reportqueue\TMG_ReportQueueSetRemote.java`
  - **Scripts Created**: reportqueue.obj.custom.py
  - **PWC Review**: Convert to AutoScript: ✅ Completed | Complexity: Simple | Business Area: Reporting/DPA
  - **Change**: B-42877 by X2VTAHKK - New Mbo class for TMG_REPORTQUEUE
  - **Note**: Custom action changeStatus() for DPA status workflow (RECEIVED/PROCESSED/ERROR/RETRY)

- [x] **TMG_Owner** - Owner bulk operations (Simple)
  - `TMGMaximo\businessobjects\tmg\app\owner\TMG_Owner.java`
  - `TMGMaximo\businessobjects\tmg\app\owner\TMG_OwnerSet.java`
  - `TMGMaximo\businessobjects\tmg\app\owner\TMG_OwnerRemote.java`
  - `TMGMaximo\businessobjects\tmg\app\owner\TMG_OwnerSetRemote.java`
  - **Scripts Created**: owner.obj.custom.applyall.py, owner.obj.custom.removeall.py, owner.obj.custom.eapplyall.py, owner.obj.custom.eremoveall.py
  - **PWC Review**: Convert to AutoScript: ✅ Completed | Complexity: Simple | Business Area: Owner/Engineer Management
  - **Change**: 20081029 by VN - Owner management for TMG_OWNER table
  - **Note**: Four custom actions for bulk owner/engineer apply/remove operations

- [x] **TMG_LocationUserCust** - Location user primary engineer (Simple)
  - `TMGMaximo\businessobjects\tmg\app\location\TMG_LocationUserCust.java`
  - `TMGMaximo\businessobjects\tmg\app\location\TMG_LocationUserCustSet.java`
  - `TMGMaximo\businessobjects\tmg\app\location\TMG_LocationUserCustRemote.java`
  - `TMGMaximo\businessobjects\tmg\app\location\TMG_LocationUserCustSetRemote.java`
  - **Scripts Created**: locationusercust.obj.add.py, locationusercust.obj.save.py
  - **PWC Review**: Convert to AutoScript: ✅ Completed | Complexity: Simple | Business Area: Location/Personnel
  - **Change**: 20081009 - LocationUserCust for TMG_LOCATIONUSERCUST
  - **Note**: Primary engineer validation (exactly one per location), auto-assign first user

- [x] **TMG_LocOper** - Location operators (Simple)
  - `TMGMaximo\businessobjects\tmg\app\location\TMG_LocOper.java`
  - `TMGMaximo\businessobjects\tmg\app\location\TMG_LocOperSet.java`
  - `TMGMaximo\businessobjects\tmg\app\location\TMG_LocOperRemote.java`
  - `TMGMaximo\businessobjects\tmg\app\location\TMG_LocOperSetRemote.java`
  - **Scripts Created**: locoper.obj.save.py
  - **PWC Review**: Convert to AutoScript: ✅ Completed | Complexity: Simple | Business Area: Location/Personnel
  - **Note**: Manages location operator assignments

- [x] **TMG_ServRecTrans** - Service receipt transactions with PO date management (Medium)
  - `TMGMaximo\businessobjects\tmg\app\labor\TMG_ServRecTrans.java`
  - `TMGMaximo\businessobjects\tmg\app\labor\TMG_ServRecTransSet.java`
  - `TMGMaximo\businessobjects\tmg\app\labor\TMG_ServRecTransRemote.java`
  - `TMGMaximo\businessobjects\tmg\app\labor\TMG_ServRecTransSetRemote.java`
  - **Scripts Created**: servrectrans.obj.save.py
  - **PWC Review**: Convert to AutoScript: ✅ Completed | Complexity: Medium | Business Area: Purchasing/Labor
  - **TR/CC References**: TR008244, TR0018692, CC4459110-12, TR21763, CC5044982-12, ALM2695, ALM2710, PPM33233/33234, PPM33877
  - **Note**: Auto-updates PO last activity and expected close dates (120-day window), handles RETURN cost line tracking

- [x] **TMG_GroupUser** - Group user reassignment authority (Simple)
  - `TMGMaximo\businessobjects\tmg\app\signature\TMG_GroupUser.java`
  - `TMGMaximo\businessobjects\tmg\app\signature\TMG_GroupUserSet.java`
  - `TMGMaximo\businessobjects\tmg\app\signature\TMG_GroupUserRemote.java`
  - `TMGMaximo\businessobjects\tmg\app\signature\TMG_GroupUserSetRemote.java`
  - **Scripts Created**: groupuser.obj.beforedelete.py
  - **PWC Review**: Convert to AutoScript: ✅ Completed | Complexity: Simple | Business Area: Security/User Management
  - **Note**: Auto-grants group reassignment authority for MXINTADM interface user when deleting group users

- [x] **TMG_MaxUser** - Maximo user interface defaults (Simple)
  - `TMGMaximo\businessobjects\tmg\app\signature\TMG_MaxUser.java`
  - `TMGMaximo\businessobjects\tmg\app\signature\TMG_MaxUserSet.java`
  - `TMGMaximo\businessobjects\tmg\app\signature\TMG_MaxUserRemote.java`
  - `TMGMaximo\businessobjects\tmg\app\signature\TMG_MaxUserSetRemote.java`
  - **Scripts Created**: maxuser.obj.afteradd.py
  - **PWC Review**: Convert to AutoScript: ✅ Completed | Complexity: Simple | Business Area: Security/User Management
  - **Note**: Sets default password and prevents force expiration for interface users created by MXINTADM

### ✅ High Priority - Completed (1 Workflow Action)

- [x] **TMG_WFPOFromPR** - PO from PR workflow (Simple workflow action)
  - `TMGMaximo\businessobjects\tmg\workflow\TMG_WFPOFromPR.java`
  - **Scripts**: `automation-scripts/workflow_actions/wfpofrompr/pr.action.wfpofrompr.py`
  - **PWC Review**: Convert to AutoScript: ✅ Completed | Complexity: Simple | Business Area: Procurement
  - **Description**: Workflow action to create PO from approved PR, bypassing CREATEPO dialog
  - **TR References**: TR4551

- [x] **TMG_WFInstance** - Workflow instance EZMaxMobile override (48 LOC, Simple)
  - `TMGMaximo\businessobjects\tmg\workflow\TMG_WFInstance.java`
  - `TMGMaximo\businessobjects\tmg\workflow\TMG_WFInstanceSet.java`
  - `TMGMaximo\businessobjects\tmg\workflow\TMG_WFInstanceRemote.java`
  - `TMGMaximo\businessobjects\tmg\workflow\TMG_WFInstanceSetRemote.java`
  - **Scripts Created**: wfinstance.obj.custom.py
  - **PWC Review**: Convert to AutoScript: ✅ Completed | Complexity: Simple | Business Area: Workflow/Mobile
  - **Note**: Override setControlledMbo for EZMaxMobile compatibility - may need Java extension

- [x] **TMG_Pmcr** - PM change requests (327 LOC, Medium)
  - `TMGMaximo\businessobjects\tmg\app\pmcr\TMG_Pmcr.java`
  - `TMGMaximo\businessobjects\tmg\app\pmcr\TMG_PmcrSet.java`
  - `TMGMaximo\businessobjects\tmg\app\pmcr\TMG_PmcrRemote.java`
  - `TMGMaximo\businessobjects\tmg\app\pmcr\TMG_PmcrSetRemote.java`
  - **Scripts Created**: pmcr.obj.duplicate.py, pmcr.action.addrelatedrec.py
  - **PWC Review**: Convert to AutoScript: ✅ Completed | Complexity: Medium | Business Area: PM/Change Management
  - **TR References**: TR013019
  - **Note**: Duplicate override + consolidated 6 custom methods into single parameterized action

- [x] **TMG_InvBalances** - Inventory balances (308 LOC, Medium)
  - `TMGMaximo\businessobjects\tmg\app\inventory\TMG_InvBalances.java`
  - `TMGMaximo\businessobjects\tmg\app\inventory\TMG_InvBalancesSet.java`
  - `TMGMaximo\businessobjects\tmg\app\inventory\TMG_InvBalancesRemote.java`
  - `TMGMaximo\businessobjects\tmg\app\inventory\TMG_InvBalancesSetRemote.java`
  - **Scripts Created**: invbalances.obj.init.py, invbalances.obj.aftersave.py, invbalances.action.adjustphysicalcount.py
  - **PWC Review**: Convert to AutoScript: ✅ Completed | Complexity: Medium | Business Area: Inventory Management
  - **TR/CC References**: TR008588, TR014812, TR22053, ALM 1919
  - **Note**: Custom lot fields display, auto-generate lot numbers, clear future review date on balance decrement
  - **⚠️ Issues Found** (adjustphysicalcount.py):
    - Line 60: Field name `TMG_PCOUNTMEMO` should be lowercase `tmg_pcountmemo`
    - Line 59: Uses `isinstance(owner, Inventory)` - verify import pattern works

- [x] **TMG_InvCost** - Inventory cost tracking (201 LOC, Medium)
  - `TMGMaximo\businessobjects\tmg\app\inventory\TMG_InvCost.java`
  - `TMGMaximo\businessobjects\tmg\app\inventory\TMG_InvCostSet.java`
  - `TMGMaximo\businessobjects\tmg\app\inventory\TMG_InvCostRemote.java`
  - `TMGMaximo\businessobjects\tmg\app\inventory\TMG_InvCostSetRemote.java`
  - **Scripts Created**: invcost.obj.aftersave.py, invcost.action.createinvtrans.py
  - **PWC Review**: Convert to AutoScript: ✅ Completed | Complexity: Medium | Business Area: Inventory Management
  - **TR/CC References**: TR009293, ALM 4340, PPM M 31625
  - **Note**: Copy memo fields to INVTRANS, correct average cost adjustment line cost calculation
  - **⚠️ Issues Found** (createinvtrans.py):
    - scriptConfig varType "YORN" incorrect for result (returns Mbo, should be "IN")

- [x] **TMG_Jsb** - Job Safety Briefing (200 LOC, Medium)
  - `TMGMaximo\businessobjects\tmg\app\tmg_jsb\TMG_Jsb.java`
  - `TMGMaximo\businessobjects\tmg\app\tmg_jsb\TMG_JsbSet.java`
  - `TMGMaximo\businessobjects\tmg\app\tmg_jsb\TMG_JsbRemote.java`
  - `TMGMaximo\businessobjects\tmg\app\tmg_jsb\TMG_JsbSetRemote.java`
  - **Scripts Created**: jsb.action.addjsbattrs.py, jsb.action.addrelatedrecwos.py
  - **PWC Review**: Convert to AutoScript: ✅ Completed | Complexity: Medium | Business Area: Safety/JSB
  - **TR/CC References**: PPM 39919
  - **Note**: Process multiselect dialogs for JSB attributes and related work orders
  - **⚠️ CRITICAL Issues Found** (both scripts):
    - Uses `resetWithSelection()` - may not exist in Jython MboSet API
    - Uses `getSelection()` - may not exist in Jython MboSet API
    - Uses `len(mboSet.getSelection())` - needs verification/replacement

### ✅ High Priority - Completed (1 Workflow Action)

#### Invoice Module (1 MBO - Very Complex)
- [ ] **TMG_InvoiceLine** - Invoice line items (1230 LOC, Very Complex)
  - `TMGMaximo\businessobjects\tmg\app\invoice\TMG_InvoiceLine.java`
  - `TMGMaximo\businessobjects\tmg\app\invoice\TMG_InvoiceLineSet.java`
  - `TMGMaximo\businessobjects\tmg\app\invoice\TMG_InvoiceLineRemote.java`
  - `TMGMaximo\businessobjects\tmg\app\invoice\TMG_InvoiceLineSetRemote.java`
  - **Complexity**: Very Complex - extensive invoice matching, PO validation, cost distribution
  - **TR/ALM/PPM References**: ALM 4393, ALM 4747, ALM 4759, PPM 31656
  - **Note**: Large class with complex business logic - requires careful analysis

#### Inventory Module (7 MBOs remaining)

- [x] **TMG_Inventory** - Inventory master (25 LOC, No Custom Logic)
  - `TMGMaximo\businessobjects\tmg\app\inventory\TMG_Inventory.java`
  - `TMGMaximo\businessobjects\tmg\app\inventory\TMG_InventorySet.java`
  - `TMGMaximo\businessobjects\tmg\app\inventory\TMG_InventoryRemote.java`
  - `TMGMaximo\businessobjects\tmg\app\inventory\TMG_InventorySetRemote.java`
  - **PWC Review**: Convert to AutoScript: ❌ Not Needed | Complexity: N/A
  - **Note**: Empty class - extends Inventory with no custom methods - NO CONVERSION NEEDED

- [x] **TMG_InvReserve** - Inventory reservations (60 LOC, Simple)
  - `TMGMaximo\businessobjects\tmg\app\inventory\TMG_InvReserve.java`
  - `TMGMaximo\businessobjects\tmg\app\inventory\TMG_InvReserveSet.java`
  - `TMGMaximo\businessobjects\tmg\app\inventory\TMG_InvReserveRemote.java`
  - **Scripts Created**: invreserve.obj.aftersave.py
  - **PWC Review**: Convert to AutoScript: ✅ Completed | Complexity: Simple | Business Area: Inventory
  - **TR References**: TR 22053
  - **Note**: Clear future review date when reservation made after review date

- [ ] **TMG_InvSummary** - Inventory summary (816 LOC, Very Complex)
  - `TMGMaximo\businessobjects\tmg\app\inventory\TMG_InvSummary.java`
  - `TMGMaximo\businessobjects\tmg\app\inventory\TMG_InvSummarySet.java`
  - `TMGMaximo\businessobjects\tmg\app\inventory\TMG_InvSummaryRemote.java`
  - `TMGMaximo\businessobjects\tmg\app\inventory\TMG_InvSummarySetRemote.java`
  - **Complexity**: Very Complex - custom SQL queries, direct JDBC, performance-sensitive
  - **TR/CC/ALM References**: TR 20462, TR 20568, TR 20890, TR 21684, CC4906622-2, ALM 3441, ALM 4816
  - **Note**: Custom table with complex balance/cost calculations - requires SQL optimization

- [x] **TMG_InvTrans** - Inventory transactions (66 LOC, Simple)
  - `TMGMaximo\businessobjects\tmg\app\inventory\TMG_InvTrans.java`
  - `TMGMaximo\businessobjects\tmg\app\inventory\TMG_InvTransSet.java`
  - `TMGMaximo\businessobjects\tmg\app\inventory\TMG_InvTransRemote.java`
  - `TMGMaximo\businessobjects\tmg\app\inventory\TMG_InvTranSetRemote.java`
  - **Scripts Created**: invtrans.obj.beforesave.py
  - **PWC Review**: Convert to AutoScript: ✅ Completed | Complexity: Simple | Business Area: Inventory/Financial
  - **Note**: Populate POET values for FERC subsidiary inventory transactions

- [x] **TMG_InvUseLine** - Inventory use lines (89 LOC, Simple)
  - `TMGMaximo\businessobjects\tmg\app\inventory\TMG_InvUseLine.java`
  - `TMGMaximo\businessobjects\tmg\app\inventory\TMG_InvUseLineSet.java`
  - `TMGMaximo\businessobjects\tmg\app\inventory\TMG_InvUseLineRemote.java`
  - `TMGMaximo\businessobjects\tmg\app\inventory\TMG_InvUseLineSetRemote.java`
  - **Scripts Created**: invuseline.obj.beforesave.py
  - **PWC Review**: Convert to AutoScript: ✅ Completed | Complexity: Simple | Business Area: Inventory
  - **PPM References**: PPM 30875
  - **Note**: Validate PENDOBS inventory returns don't exceed max level with user prompts

- [x] **TMG_ItemStatus** - Item status history tracking (167 LOC, Simple)
  - `TMGMaximo\businessobjects\tmg\plus\app\item\TMG_ItemStatus.java`
  - `TMGMaximo\businessobjects\tmg\plus\app\item\TMG_ItemStatusSet.java`
  - `TMGMaximo\businessobjects\tmg\plus\app\item\TMG_ItemStatusRemote.java`
  - `TMGMaximo\businessobjects\tmg\plus\app\item\TMG_ItemStatusSetRemote.java`
  - **Scripts Created**: itemstatus.obj.init.py, itemstatus.obj.add.py
  - **PWC Review**: Convert to AutoScript: ✅ Completed | Complexity: Simple | Business Area: Inventory/Item Management
  - **Note**: SC-6.15 Item Status Extension - Track all status changes with audit trail

- [x] **TMG_SourcingCode** - Sourcing code management (168 LOC, Simple)
  - `TMGMaximo\businessobjects\tmg\plus\app\item\TMG_SourcingCode.java`
  - `TMGMaximo\businessobjects\tmg\plus\app\item\TMG_SourcingCodeSet.java`
  - `TMGMaximo\businessobjects\tmg\plus\app\item\TMG_SourcingCodeRemote.java`
  - `TMGMaximo\businessobjects\tmg\plus\app\item\TMG_SourcingCodeSetRemote.java`
  - **Scripts Created**: sourcingcode.obj.init.py, sourcingcode.obj.candelete.py
  - **PWC Review**: Convert to AutoScript: ✅ Completed | Complexity: Simple | Business Area: Inventory/Item Management
  - **Note**: Lock sourcing code field after creation, prevent deletion with inventory references

- [x] **TMG_InvStatus** - Inventory status history tracking (162 LOC, Simple)
  - `TMGMaximo\businessobjects\tmg\plus\app\inventory\TMG_InvStatus.java`
  - `TMGMaximo\businessobjects\tmg\plus\app\inventory\TMG_InvStatusSet.java`
  - `TMGMaximo\businessobjects\tmg\plus\app\inventory\TMG_InvStatusRemote.java`
  - `TMGMaximo\businessobjects\tmg\plus\app\inventory\TMG_InvStatusSetRemote.java`
  - **Scripts Created**: invstatus.obj.init.py, invstatus.obj.add.py
  - **PWC Review**: Convert to AutoScript: ✅ Completed | Complexity: Simple | Business Area: Inventory/Item Management
  - **Note**: SC-6.15 Inventory Status Extension - Track status changes at location level with audit trail

- [x] **TMG_Shftype** - Store handling fee types (86 LOC, Simple)
  - `TMGMaximo\businessobjects\tmg\app\inventory\TMG_Shftype.java`
  - `TMGMaximo\businessobjects\tmg\app\inventory\TMG_ShftypeSet.java`
  - `TMGMaximo\businessobjects\tmg\app\inventory\TMG_ShftypeRemote.java`
  - `TMGMaximo\businessobjects\tmg\app\inventory\TMG_ShftypeSetRemote.java`
  - **Scripts Created**: shftype.obj.add.py
  - **PWC Review**: Convert to AutoScript: ✅ Completed | Complexity: Simple | Business Area: Inventory/Financial
  - **Note**: SC-9.2 Store Handling Fees - Auto-populate orgid from parent

- [x] **TMG_Sets** - Item sets with default status (147 LOC, Simple)
  - `TMGMaximo\businessobjects\tmg\app\sets\TMG_Sets.java`
  - `TMGMaximo\businessobjects\tmg\app\sets\TMG_SetsSet.java`
  - `TMGMaximo\businessobjects\tmg\app\sets\TMG_SetsRemote.java`
  - `TMGMaximo\businessobjects\tmg\app\sets\TMG_SetsSetRemote.java`
  - **Scripts Created**: sets.obj.add.py
  - **PWC Review**: Convert to AutoScript: ✅ Completed | Complexity: Simple | Business Area: Inventory/Item Management
  - **Note**: SC-6.15 Item Status Extension - Set default PENDING item status for new item sets

- [x] **TMG_ItemOrgStatus** - Item org status history tracking (158 LOC, Simple)
  - `TMGMaximo\businessobjects\tmg\plus\app\item\TMG_ItemOrgStatus.java`
  - `TMGMaximo\businessobjects\tmg\plus\app\item\TMG_ItemOrgStatusSet.java`
  - `TMGMaximo\businessobjects\tmg\plus\app\item\TMG_ItemOrgStatusRemote.java`
  - `TMGMaximo\businessobjects\tmg\plus\app\item\TMG_ItemOrgStatusSetRemote.java`
  - **Scripts Created**: itemorgstatus.obj.init.py, itemorgstatus.obj.add.py
  - **PWC Review**: Convert to AutoScript: ✅ Completed | Complexity: Simple | Business Area: Inventory/Item Management
  - **Note**: SC-6.15 Item Org Status Extension - Track status changes at organization level with audit trail

- [x] **TMG_JobSupport** - Job support tracking (77 LOC, Simple)
  - `TMGMaximo\businessobjects\tmg\app\jobplan\TMG_JobSupport.java`
  - `TMGMaximo\businessobjects\tmg\app\jobplan\TMG_JobSupportSet.java`
  - `TMGMaximo\businessobjects\tmg\app\jobplan\TMG_JobSupportRemote.java`
  - `TMGMaximo\businessobjects\tmg\app\jobplan\TMG_JobSupportSetRemote.java`
  - **Scripts Created**: jobsupport.obj.add.py
  - **PWC Review**: Convert to AutoScript: ✅ Completed | Complexity: Simple | Business Area: Job Plan Management
  - **Note**: ALM-2086 Job Plan Support Module - Auto-populate fields from parent job plan

- [x] **TMG_JobScafInsul** - Job scaffolding/insulation tracking (78 LOC, Simple)
  - `TMGMaximo\businessobjects\tmg\app\jobplan\TMG_JobScafInsul.java`
  - `TMGMaximo\businessobjects\tmg\app\jobplan\TMG_JobScafInsulSet.java`
  - `TMGMaximo\businessobjects\tmg\app\jobplan\TMG_JobScafInsulRemote.java`
  - `TMGMaximo\businessobjects\tmg\app\jobplan\TMG_JobScafInsulSetRemote.java`
  - **Scripts Created**: jobscafinsul.obj.add.py
  - **PWC Review**: Convert to AutoScript: ✅ Completed | Complexity: Simple | Business Area: Job Plan Management
  - **Note**: ALM-2086 Job Plan Scaffolding/Insulation Module - Auto-populate fields from parent job plan

- [x] **TMG_PlusPOTerm** - PO terms management (54 LOC, Simple)
  - `TMGMaximo\businessobjects\tmg\plus\app\po\TMG_PlusPOTerm.java`
  - `TMGMaximo\businessobjects\tmg\plus\app\po\TMG_PlusPOTermSet.java`
  - `TMGMaximo\businessobjects\tmg\plus\app\po\TMG_PlusPOTermRemote.java`
  - `TMGMaximo\businessobjects\tmg\plus\app\po\TMG_PlusPOTermSetRemote.java`
  - **Scripts Created**: pluspoterm.obj.add.py, pluspoterm.obj.delete.py
  - **PWC Review**: Convert to AutoScript: ✅ Completed | Complexity: Simple | Business Area: Purchase Order/Contract Terms
  - **Note**: CC5080564-1, ALM-3178 - Auto-populate PO term fields, delete with NOACCESSCHECK flag

- [x] **TMG_Systems** - System/subsystem/assembly management (93 LOC, Medium)
  - `TMGMaximo\businessobjects\tmg\plus\app\system\TMG_Systems.java`
  - `TMGMaximo\businessobjects\tmg\plus\app\system\TMG_SystemsSet.java`
  - `TMGMaximo\businessobjects\tmg\plus\app\system\TMG_SystemsRemote.java`
  - `TMGMaximo\businessobjects\tmg\plus\app\system\TMG_SystemsSetRemote.java`
  - **Scripts Created**: systems.obj.init.py, systems.obj.candelete.py
  - **PWC Review**: Convert to AutoScript: ✅ Completed | Complexity: Medium | Business Area: Asset/System Management
  - **Note**: IN-D09, ALM-1042 - Control field editability, validate deletion with hierarchy checks

- [x] **TMG_Revlog** - FEG revision log tracking (66 LOC, Simple)
  - `TMGMaximo\businessobjects\tmg\plus\app\asset\TMG_Revlog.java`
  - `TMGMaximo\businessobjects\tmg\plus\app\asset\TMG_RevlogSet.java`
  - `TMGMaximo\businessobjects\tmg\plus\app\asset\TMG_RevlogRemote.java`
  - `TMGMaximo\businessobjects\tmg\plus\app\asset\TMG_RevlogSetRemote.java`
  - **Scripts Created**: revlog.obj.init.py, revlog.obj.add.py
  - **PWC Review**: Convert to AutoScript: ✅ Completed | Complexity: Simple | Business Area: Asset/Revision Management
  - **Note**: ALM-3819 - Control field editability, auto-populate user and date fields

### ✅ Job Plan & Asset Modules Analysis (Batch 14 Completion)

- [ ] **TMG_MatRecTrans** - Material receipt transactions (942 LOC, Very Complex)
  - `TMGMaximo\businessobjects\tmg\app\inventory\TMG_MatRecTrans.java`
  - `TMGMaximo\businessobjects\tmg\app\inventory\TMG_MatRecTransSet.java`
  - `TMGMaximo\businessobjects\tmg\app\inventory\TMG_MatRecTransRemote.java`
  - `TMGMaximo\businessobjects\tmg\app\inventory\TMG_MatRecTransSetRemote.java`
  - **Complexity**: Very Complex - extensive receipt processing, SHF, IL algorithm, AUC messages
  - **TR References**: TR4670, TR4451, TR5085, TR6144, TR7801, TR8224, TR8486, TR11994, TR15034, TR15588, TR17381, TR18931, TR19794, TR20869
  - **Note**: Large class with complex store handling fees, issue logic, GL account logic

- [x] **TMG_MatRecTransCost** - Material receipt costs (25 LOC, No Custom Logic)
  - `TMGMaximo\businessobjects\tmg\app\inventory\TMG_MatRecTransCost.java`
  - `TMGMaximo\businessobjects\tmg\app\inventory\TMG_MatRecTransCostSet.java`
  - `TMGMaximo\businessobjects\tmg\app\inventory\TMG_MatRecTransCostRemote.java`
  - `TMGMaximo\businessobjects\tmg\app\inventory\TMG_MatRecTransCostSetRemote.java`
  - **PWC Review**: Convert to AutoScript: ❌ Not Needed | Complexity: N/A
  - **Note**: Empty class - extends TMG_MatRecTrans with no custom methods - NO CONVERSION NEEDED

- [ ] **TMG_MatUseTrans** - Material use transactions (962 LOC, Very Complex)
  - `TMGMaximo\businessobjects\tmg\app\inventory\TMG_MatUseTrans.java`
  - `TMGMaximo\businessobjects\tmg\app\inventory\TMG_MatUseTransSet.java`
  - `TMGMaximo\businessobjects\tmg\app\inventory\TMG_MatUseTransRemote.java`
  - `TMGMaximo\businessobjects\tmg\app\inventory\TMG_MatUseTransSetRemote.java`
  - **Complexity**: Very Complex - ISM validation, issue logic, rotating items, SHF calculations
  - **TR References**: TR4742, TR5085, TR5347, TR4870, TR8486, TR9593, TR9595, TR9786, TR9628, TR11998, TR13040
  - **Note**: Large class similar to TMG_MatRecTrans with material usage-specific logic

- [x] **TMG_ServRecTransCost** - Service receipt costs (26 LOC, No Custom Logic)
  - `TMGMaximo\businessobjects\tmg\app\inventory\TMG_ServRecTransCost.java`
  - `TMGMaximo\businessobjects\tmg\app\inventory\TMG_ServRecTransCostSet.java`
  - `TMGMaximo\businessobjects\tmg\app\inventory\TMG_ServRecTransCostRemote.java`
  - `TMGMaximo\businessobjects\tmg\app\inventory\TMG_ServRecTransCostSetRemote.java`
  - **PWC Review**: Convert to AutoScript: ❌ Not Needed | Complexity: N/A
  - **Note**: Empty class - extends TMG_ServRecTrans with no custom methods - NO CONVERSION NEEDED

#### Virtual MBOs (6 items)
- [x] **TMG_RevInvoiceInput** - Reverse invoice input (virtual, 51 LOC)
  - `TMGMaximo\businessobjects\tmg\app\invoice\virtual\TMG_RevInvoiceInput.java`
  - `TMGMaximo\businessobjects\tmg\app\invoice\virtual\TMG_RevInvoiceInputSet.java`
  - `TMGMaximo\businessobjects\tmg\app\invoice\virtual\TMG_RevInvoiceInputRemote.java`
  - `TMGMaximo\businessobjects\tmg\app\invoice\virtual\TMG_RevInvoiceInputSetRemote.java`
  - **Scripts Created**: revinvoiceinput.action.setinvoiceautokey.py
  - **PWC Review**: Convert to AutoScript: ✅ Completed | Complexity: Low | Business Area: Invoicing
  - **Note**: Generate auto-key invoice number with "-REV" suffix to distinguish reverse invoices

- [x] **TMG_IssueCurrentItem** - Issue current item (virtual, 332 LOC)
  - `TMGMaximo\businessobjects\tmg\app\inventory\virtual\TMG_IssueCurrentItem.java`
  - `TMGMaximo\businessobjects\tmg\app\inventory\virtual\TMG_IssueCurrentItemSet.java`
  - **Scripts Created**: issuecurrentitem.obj.appvalidate.py, issuecurrentitem.action.validateism.py, issuecurrentitem.action.manuallypricedtrans.py
  - **PWC Review**: Convert to AutoScript: ✅ Completed | Complexity: Medium | Business Area: Inventory / Tool Management
  - **Note**: Tool inventory type change validation (TR 13190), In-Storage Maintenance warnings (RICE SC-10.17), Zero-dollar transaction warnings (SC-9.10)
  - `TMGMaximo\businessobjects\tmg\app\inventory\virtual\TMG_IssueCurrentItem.java`
  - `TMGMaximo\businessobjects\tmg\app\inventory\virtual\TMG_IssueCurrentItemSet.java`

- [x] **TMG_TransferCurItem** - Transfer current item (virtual, 192 LOC)
  - `TMGMaximo\businessobjects\tmg\app\inventory\virtual\TMG_TransferCurItem.java`
  - `TMGMaximo\businessobjects\tmg\app\inventory\virtual\TMG_TransferCurItemSet.java`
  - **Scripts Created**: transfercuritem.action.manuallypricedtrans.py
  - **PWC Review**: Convert to AutoScript: ✅ Completed | Complexity: Medium | Business Area: Inventory/Asset Management
  - **Note**: TR 13190, RICE SC-9.10 - Validates manually priced (zero-cost) transactions during transfer

- [x] **TMG_ReceiptInput** - Receipt input (virtual, 37 LOC)
  - `TMGMaximo\businessobjects\tmg\app\po\virtual\TMG_ReceiptInput.java`
  - `TMGMaximo\businessobjects\tmg\app\po\virtual\TMG_ReceiptInputSet.java`
  - `TMGMaximo\businessobjects\tmg\app\po\virtual\TMG_ReceiptInputRemote.java`
  - `TMGMaximo\businessobjects\tmg\app\po\virtual\TMG_ReceiptInputSetRemote.java`
  - **Documentation**: receiptinput/README.md (Empty template - no scripts needed)
  - **PWC Review**: Convert to AutoScript: ✅ Completed | Complexity: None | Business Area: Purchase Orders
  - **Note**: Empty template with only constructor, no custom logic. TR008244, PPM 31190 fixes in base class

- [x] **TMG_ReceiptInputFind** - Receipt input finder (virtual, 11 LOC)
  - `TMGMaximo\businessobjects\tmg\app\po\virtual\TMG_ReceiptInputFind.java`
  - `TMGMaximo\businessobjects\tmg\app\po\virtual\TMG_ReceiptInputFindSet.java`
  - `TMGMaximo\businessobjects\tmg\app\po\virtual\TMG_ReceiptInputFindRemote.java`
  - `TMGMaximo\businessobjects\tmg\app\po\virtual\TMG_ReceiptInputFindSetRemote.java`
  - **Documentation**: receiptinputfind/README.md (Empty template - no scripts needed)
  - **PWC Review**: Convert to AutoScript: ✅ Completed | Complexity: None | Business Area: Purchase Orders
  - **Note**: Simple wrapper class with only constructor, no custom logic

- [x] **TMG_CreateCPRInput** - Create CPR input (virtual, 69 LOC)
  - `TMGMaximo\businessobjects\tmg\app\ticket\virtual\TMG_CreateCPRInput.java`
  - `TMGMaximo\businessobjects\tmg\app\ticket\virtual\TMG_CreateCPRInputSet.java`
  - **Scripts Created**: createcprinput.action.setprautokey.py
  - **PWC Review**: Convert to AutoScript: ✅ Completed | Complexity: Medium | Business Area: Ticket Management/Purchasing
  - **Note**: RICE SC-3.17 - AutoKey service for CPR auto-numbering

#### Signature/Sets Modules
- [x] **TMG_Sets** - Sets management (147 LOC, Simple) ✅
  - `TMGMaximo\businessobjects\tmg\app\sets\TMG_Sets.java`
  - `TMGMaximo\businessobjects\tmg\app\sets\TMG_SetsSet.java`
  - `TMGMaximo\businessobjects\tmg\app\sets\TMG_SetsRemote.java`
  - `TMGMaximo\businessobjects\tmg\app\sets\TMG_SetsSetRemote.java`
  - **Scripts Created**: sets.obj.add.py
  - **PWC Review**: Convert to AutoScript: ✅ Completed | Complexity: Simple | Business Area: Inventory/Item Management
  - **Note**: SC-6.15 Item Status Extension - Set default PENDING item status for new item sets

#### Ticket Management Modules

- [x] **TMG_Incident** - Incident ticket management (240 LOC, Complex) ✅
  - `TMGMaximo\businessobjects\tmg\app\ticket\TMG_Incident.java`
  - `TMGMaximo\businessobjects\tmg\app\ticket\TMG_IncidentSet.java`
  - `TMGMaximo\businessobjects\tmg\app\ticket\TMG_IncidentRemote.java`
  - `TMGMaximo\businessobjects\tmg\app\ticket\TMG_IncidentSetRemote.java`
  - **Scripts Created**: incident.obj.getorgforgl.py
  - **PWC Review**: Convert to AutoScript: ✅ Completed | Complexity: Complex | Business Area: Ticket Management/Financial
  - **Note**: CC 4868147, ALM 2065, B-71026 - Override getOrgForGL for proper GL org determination

- [x] **TMG_Problem** - Problem ticket management (264 LOC, Complex) ✅
  - `TMGMaximo\businessobjects\tmg\app\ticket\TMG_Problem.java`
  - `TMGMaximo\businessobjects\tmg\app\ticket\TMG_ProblemSet.java`
  - `TMGMaximo\businessobjects\tmg\app\ticket\TMG_ProblemRemote.java`
  - `TMGMaximo\businessobjects\tmg\app\ticket\TMG_ProblemSetRemote.java`
  - **Scripts Created**: problem.obj.getorgforgl.py
  - **PWC Review**: Convert to AutoScript: ✅ Completed | Complexity: Complex | Business Area: Ticket Management/Financial
  - **Note**: ALM 2065, 3373, B-71026 - Override getOrgForGL for proper GL org determination

- [x] **TMG_SR** - Service request management (357 LOC, Complex) ✅
  - `TMGMaximo\businessobjects\tmg\app\ticket\TMG_SR.java`
  - `TMGMaximo\businessobjects\tmg\app\ticket\TMG_SRSet.java`
  - `TMGMaximo\businessobjects\tmg\app\ticket\TMG_SRRemote.java`
  - `TMGMaximo\businessobjects\tmg\app\ticket\TMG_SRSetRemote.java`
  - **Scripts Created**: sr.obj.aftersave.py, sr.obj.getorgforgl.py
  - **PWC Review**: Convert to AutoScript: ✅ Completed | Complexity: Complex | Business Area: Ticket Management/Financial
  - **Note**: ALM 2065, 3373, 4697, PPM 30822, 34346, B-78823 - Success messages and GL org determination

### ⬜ Low Priority - Not Started (15+ MBOs)

- [ ] **TMG_PlusSC_CompNucQA** - Nuclear QA company records
  - `TMGMaximo\businessobjects\tmg\app\company\TMG_PlusSC_CompNucQA.java`
  - `TMGMaximo\businessobjects\tmg\app\company\TMG_PlusSC_CompNucQASet.java`
  - `TMGMaximo\businessobjects\tmg\app\company\TMG_PlusSC_CompNucQARemote.java`
  - `TMGMaximo\businessobjects\tmg\app\company\TMG_PlusSC_CompNucQASetRemote.java`

- [x] **TMG_PRLineGreaterThanPOLine** - PR/PO validation (152 LOC, ALM 3225)
  - `TMGMaximo\businessobjects\tmg\app\po\TMG_PRLineGreaterThanPOLine.java`
  - **Scripts Created**: prlinegreaterthanpoline.evaluatecondition.py
  - **PWC Review**: Convert to AutoScript: ✅ Completed | Complexity: High | Business Area: Purchasing
  - **Note**: Workflow condition validates PO cost does not exceed PR authorization, includes CPR DELETE logic
  - `TMGMaximo\businessobjects\tmg\app\po\TMG_PRLineGreaterThanPOLineSet.java`
  - `TMGMaximo\businessobjects\tmg\app\po\TMG_PRLineGreaterThanPOLineRemote.java`
  - `TMGMaximo\businessobjects\tmg\app\po\TMG_PRLineGreaterThanPOLineSetRemote.java`

- [x] **TMG_TSPOLineCostInfo** - TS PO line cost info (virtual, 40 LOC)
  - `TMGMaximo\businessobjects\tmg\app\clr\virtual\TMG_TSPOLineCostInfo.java`
  - `TMGMaximo\businessobjects\tmg\app\clr\virtual\TMG_TSPOLineCostInfoSet.java`
  - **Scripts Created**: tspolinecostinfo.obj.init.py
  - **PWC Review**: Convert to AutoScript: ✅ Completed | Complexity: Simple | Business Area: CLR/Timesheet/Financial
  - **Note**: EMR 163903-48536 - Virtual MBO for PO cost display, read-only flag

- [x] **TMG_TSStatusChange** - TS status change (virtual, 55 LOC)
  - `TMGMaximo\businessobjects\tmg\app\clr\virtual\TMG_TSStatusChange.java`
  - `TMGMaximo\businessobjects\tmg\app\clr\virtual\TMG_TSStatusChangeSet.java`
  - **Scripts Created**: tsstatuschange.obj.init.py
  - **PWC Review**: Convert to AutoScript: ✅ Completed | Complexity: Simple | Business Area: CLR/Timesheet
  - **Note**: PPM 33736 - Status filtering by application authorization and user groups

- [x] **TMG_WorkflowNoStatus** - Workflow helper (76 LOC)
  - `TMGMaximo\businessobjects\tmg\workflow\TMG_WorkflowNoStatus.java`
  - `TMGMaximo\businessobjects\tmg\workflow\TMG_WorkflowNoStatusSet.java`
  - `TMGMaximo\businessobjects\tmg\workflow\TMG_WorkflowNoStatusRemote.java`
  - `TMGMaximo\businessobjects\tmg\workflow\TMG_WorkflowNoStatusSetRemote.java`
  - **Scripts Created**: workflownostatus.applycustomaction.py
  - **PWC Review**: Convert to AutoScript: ✅ Completed | Complexity: Medium | Business Area: Workflow
  - **Note**: Custom action for ITEM/TOOLITEM/SERVICEITEMS status change event registration

- [x] **TMG_WorkflowOkStatus** - Workflow helper (77 LOC)
  - `TMGMaximo\businessobjects\tmg\workflow\TMG_WorkflowOkStatus.java`
  - `TMGMaximo\businessobjects\tmg\workflow\TMG_WorkflowOkStatusSet.java`
  - `TMGMaximo\businessobjects\tmg\workflow\TMG_WorkflowOkStatusRemote.java`
  - `TMGMaximo\businessobjects\tmg\workflow\TMG_WorkflowOkStatusSetRemote.java`
  - **Scripts Created**: workflowokstatus.applycustomaction.py
  - **PWC Review**: Convert to AutoScript: ✅ Completed | Complexity: Medium | Business Area: Workflow
  - **Note**: Custom action for ITEM/TOOLITEM/SERVICEITEMS status change with OK validation

- [ ] **TMG_WOConstraintDate** - WO constraint date (virtual)
  - `TMGMaximo\businessobjects\tmg\app\workorder\virtual\TMG_WOConstraintDate.java`
  - `TMGMaximo\businessobjects\tmg\app\workorder\virtual\TMG_WOConstraintDateSet.java`

### ⚠️ Plus Module MBOs (40+ additional MBOs - Lower Priority)

#### FEG Module
- [x] **TMG_Fegs** - FEG management (ALM 3819)
  - `TMGMaximo\businessobjects\tmg\plus\app\asset\TMG_Fegs.java`
  - `TMGMaximo\businessobjects\tmg\plus\app\asset\TMG_FegsSet.java`
  - `TMGMaximo\businessobjects\tmg\plus\app\asset\TMG_FegsRemote.java`
  - `TMGMaximo\businessobjects\tmg\plus\app\asset\TMG_FegsSetRemote.java`
  - **Scripts Created**: fegs.obj.add.py, fegs.obj.save.py, fegs.obj.candelete.py
  - **PWC Review**: Convert to AutoScript: ✅ Completed | Complexity: Medium | Business Area: FEG Management
  - **Note**: Initialize FEG records with DRAFT status, track audit fields, cascade delete to 5 child relationships

- [x] **TMG_FegLocations** - FEG locations (ALM 3819)
  - `TMGMaximo\businessobjects\tmg\plus\app\asset\TMG_FegLocations.java`
  - `TMGMaximo\businessobjects\tmg\plus\app\asset\TMG_FegLocationsSet.java`
  - `TMGMaximo\businessobjects\tmg\plus\app\asset\TMG_FegLocationsRemote.java`
  - `TMGMaximo\businessobjects\tmg\plus\app\asset\TMG_FegLocationsSetRemote.java`
  - **Scripts Created**: feglocations.obj.save.py, feglocations.obj.candelete.py
  - **PWC Review**: Convert to AutoScript: ✅ Completed | Complexity: High | Business Area: FEG Management
  - **Note**: Validate boundary polygon (3+ points), calculate criticality score (seismic/flood/equipment/soil), enforce DRAFT status deletion

- [x] **TMG_FegRelate** - FEG relationships (ALM 3819)
  - `TMGMaximo\businessobjects\tmg\plus\app\asset\TMG_FegRelate.java`
  - `TMGMaximo\businessobjects\tmg\plus\app\asset\TMG_FegRelateSet.java`
  - `TMGMaximo\businessobjects\tmg\plus\app\asset\TMG_FegRelateRemote.java`
  - `TMGMaximo\businessobjects\tmg\plus\app\asset\TMG_FegRelateSetRemote.java`
  - **Scripts Created**: fegrelate.obj.save.py, fegrelate.obj.candelete.py
  - **PWC Review**: Convert to AutoScript: ✅ Completed | Complexity: High | Business Area: FEG Management
  - **Note**: Create reciprocal relationships (PARENT/CHILD/SIBLING), propagate criticality through hierarchy, prevent ACTIVE relationship deletion

#### Plus Asset Module
- [x] **TMG_PlusAsset** - Plus asset extensions (ALM 3819)
  - `TMGMaximo\businessobjects\tmg\plus\app\asset\TMG_PlusAsset.java`
  - `TMGMaximo\businessobjects\tmg\plus\app\asset\TMG_PlusAssetSet.java`
  - `TMGMaximo\businessobjects\tmg\plus\app\asset\TMG_PlusAssetRemote.java`
  - `TMGMaximo\businessobjects\tmg\plus\app\asset\TMG_PlusAssetSetRemote.java`
  - **Scripts Created**: plusasset.obj.save.py
  - **PWC Review**: Convert to AutoScript: ✅ Completed | Complexity: Medium | Business Area: Asset Management
  - **Note**: Validate ASME certification (pressure vessels), seismic certification (zones 3-4), EQ qualification (critical equipment)

- [x] **TMG_Revlog** - Revision logs (66 LOC, ALM 3819)
  - `TMGMaximo\businessobjects\tmg\plus\app\asset\TMG_Revlog.java`
  - `TMGMaximo\businessobjects\tmg\plus\app\asset\TMG_RevlogSet.java`
  - `TMGMaximo\businessobjects\tmg\plus\app\asset\TMG_RevlogRemote.java`
  - `TMGMaximo\businessobjects\tmg\plus\app\asset\TMG_RevlogSetRemote.java`
  - **Scripts Created**: revlog.obj.add.py, revlog.obj.init.py
  - **PWC Review**: Convert to AutoScript: ✅ Completed | Complexity: Low | Business Area: Asset Management
  - **Note**: Set reportedby and revision date on add, control readonly status of fields based on record state

- [x] **TMG_Worklog** - Work logs (ALM 3819)
  - `TMGMaximo\businessobjects\tmg\plus\app\asset\TMG_Worklog.java`
  - `TMGMaximo\businessobjects\tmg\plus\app\asset\TMG_WorklogSet.java`
  - `TMGMaximo\businessobjects\tmg\plus\app\asset\TMG_WorklogRemote.java`
  - `TMGMaximo\businessobjects\tmg\plus\app\asset\TMG_WorklogSetRemote.java`
  - **Scripts Created**: worklog.obj.init.py, worklog.obj.add.py, worklog.obj.save.py
  - **PWC Review**: Convert to AutoScript: ✅ Completed | Complexity: Medium | Business Area: Work Management
  - **Note**: Context-specific readonly flags (TMG_PLUSTERM/TMG_PLUSITEM), creation/modification audit tracking, enforce field restrictions

#### Plus Inventory Module
- [x] **TMG_PlusInventory** - Plus inventory extensions (PPM 31801, PPM 32842)
  - `TMGMaximo\businessobjects\tmg\plus\app\inventory\TMG_PlusInventory.java`
  - `TMGMaximo\businessobjects\tmg\plus\app\inventory\TMG_PlusInventorySet.java`
  - `TMGMaximo\businessobjects\tmg\plus\app\inventory\TMG_PlusInventoryRemote.java`
  - `TMGMaximo\businessobjects\tmg\plus\app\inventory\TMG_PlusInventorySetRemote.java`
  - **Scripts Created**: plusinventory.obj.save.py
  - **PWC Review**: Convert to AutoScript: ✅ Completed | Complexity: High | Business Area: Inventory Management
  - **Note**: Set status from org defaults, create status history, auto-create INVBALANCES for tool cribs and default bins

- [x] **TMG_PlusReorder** - Plus reorder management (2062 LOC - No lifecycle customizations)
  - `TMGMaximo\businessobjects\tmg\plus\app\inventory\TMG_PlusReorder.java`
  - `TMGMaximo\businessobjects\tmg\plus\app\inventory\TMG_PlusReorderSet.java`
  - `TMGMaximo\businessobjects\tmg\plus\app\inventory\TMG_PlusReorderRemote.java`
  - `TMGMaximo\businessobjects\tmg\plus\app\inventory\TMG_PlusReorderSetRemote.java`
  - **Scripts Created**: None (No custom lifecycle logic - only empty template methods)
  - **PWC Review**: Convert to AutoScript: N/A | Complexity: High | Business Area: Inventory Reorder Management
  - **Note**: All lifecycle methods (init, add, save, delete, validate) are empty stubs. Class contains only getter/setters and complex reorder algorithm helper methods called programmatically by external services. No Maximo event-driven customizations present.
  - **Batch**: 23 | **Status**: ✅ Analyzed - No conversion needed

- [x] **TMG_PlusToolInv** - Plus tool inventory (134 LOC, Inherits from TMG_PlusInventory)
  - `TMGMaximo\businessobjects\tmg\plus\app\inventory\TMG_PlusToolInv.java`
  - `TMGMaximo\businessobjects\tmg\plus\app\inventory\TMG_PlusToolInvSet.java`
  - `TMGMaximo\businessobjects\tmg\plus\app\inventory\TMG_PlusToolInvRemote.java`
  - `TMGMaximo\businessobjects\tmg\plus\app\inventory\TMG_PlusToolInvSetRemote.java`
  - **Scripts Created**: None (inherits all logic from TMG_PlusInventory)
  - **PWC Review**: Convert to AutoScript: N/A | Complexity: N/A | Business Area: Tool Inventory
  - **Note**: Empty template extending TMG_PlusInventory with no additional custom logic

#### Plus Item Module
- [x] **TMG_PlusItem** - Plus item extensions (ALM 886, PPM 32842)
  - `TMGMaximo\businessobjects\tmg\plus\app\item\TMG_PlusItem.java`
  - `TMGMaximo\businessobjects\tmg\plus\app\item\TMG_PlusItemSet.java`
  - `TMGMaximo\businessobjects\tmg\plus\app\item\TMG_PlusItemRemote.java`
  - `TMGMaximo\businessobjects\tmg\plus\app\item\TMG_PlusItemSetRemote.java`
  - **Scripts Created**: plusitem.obj.save.py
  - **PWC Review**: Convert to AutoScript: ✅ Completed | Complexity: Medium | Business Area: Item Management
  - **Note**: Add item to all orgs with default status/tax codes, create initial status history

- [x] **TMG_PlusItemTerm** - Plus item terms (CO-D05b)
  - `TMGMaximo\businessobjects\tmg\plus\app\item\TMG_PlusItemTerm.java`
  - `TMGMaximo\businessobjects\tmg\plus\app\item\TMG_PlusItemTermSet.java`
  - `TMGMaximo\businessobjects\tmg\plus\app\item\TMG_PlusItemTermRemote.java`
  - `TMGMaximo\businessobjects\tmg\plus\app\item\TMG_PlusItemTermSetRemote.java`
  - **Scripts Created**: plusitemterm.obj.delete.py
  - **PWC Review**: Convert to AutoScript: ✅ Completed | Complexity: High | Business Area: Item/Supplier Management
  - **Note**: Delete PLUSCOMPITEM when SUPPLIERQA/TECHNICAL term deleted, lookup company from TMG_COMPNUCQA

- [x] **TMG_PlusToolItem** - Plus tool items (460 LOC, ALM 4388/4389, PPM 32842)
  - `TMGMaximo\businessobjects\tmg\plus\app\item\TMG_PlusToolItem.java`
  - `TMGMaximo\businessobjects\tmg\plus\app\item\TMG_PlusToolItemSet.java`
  - `TMGMaximo\businessobjects\tmg\plus\app\item\TMG_PlusToolItemRemote.java`
  - `TMGMaximo\businessobjects\tmg\plus\app\item\TMG_PlusToolItemSetRemote.java`
  - **Scripts Created**: plustoolitem.obj.init.py, plustoolitem.obj.add.py, plustoolitem.obj.candelete.py
  - **PWC Review**: Convert to AutoScript: ✅ Completed | Complexity: Medium | Business Area: Tool Management
  - **Note**: Field readonly logic based on MTE classification and org info, deletion validation for data sheets/WO/JP references

#### Plus Location/PM Module
- [ ] **TMG_PlusLocation** - Plus location extensions
  - `TMGMaximo\businessobjects\tmg\plus\app\location\TMG_PlusLocation.java`
  - `TMGMaximo\businessobjects\tmg\plus\app\location\TMG_PlusLocationSet.java`
  - `TMGMaximo\businessobjects\tmg\plus\app\location\TMG_PlusLocationRemote.java`
  - `TMGMaximo\businessobjects\tmg\plus\app\location\TMG_PlusLocationSetRemote.java`

- [x] **TMG_PlusPermit** - Plus permits (217 LOC, ALM 3658)
  - `TMGMaximo\businessobjects\tmg\plus\app\permit\TMG_PlusPermit.java`
  - `TMGMaximo\businessobjects\tmg\plus\app\permit\TMG_PlusPermitSet.java`
  - `TMGMaximo\businessobjects\tmg\plus\app\permit\TMG_PlusPermitRemote.java`
  - `TMGMaximo\businessobjects\tmg\plus\app\permit\TMG_PlusPermitSetRemote.java`
  - **Scripts Created**: pluspermit.obj.save.py, pluspermit.action.copyglfromparent.py, pluspermit.action.copyglfromparenttasks.py
  - **PWC Review**: Convert to AutoScript: ✅ Completed | Complexity: Medium | Business Area: Plus Permits / Financial Management
  - **Note**: GL account validation with POET service, parent-child GL inheritance, business unit validation
  - `TMGMaximo\businessobjects\tmg\plus\app\workorder\TMG_PlusPermit.java`
  - `TMGMaximo\businessobjects\tmg\plus\app\workorder\TMG_PlusPermitSet.java`
  - `TMGMaximo\businessobjects\tmg\plus\app\workorder\TMG_PlusPermitRemote.java`
  - `TMGMaximo\businessobjects\tmg\plus\app\workorder\TMG_PlusPermitSetRemote.java`

- [x] **TMG_PlusPM** - Plus PM extensions (453 LOC, TR014509, CC4950734-1)
  - `TMGMaximo\businessobjects\tmg\plus\app\maintenance\TMG_PlusPM.java`
  - `TMGMaximo\businessobjects\tmg\plus\app\maintenance\TMG_PlusPMSet.java`
  - `TMGMaximo\businessobjects\tmg\plus\app\maintenance\TMG_PlusPMRemote.java`
  - `TMGMaximo\businessobjects\tmg\plus\app\maintenance\TMG_PlusPMSetRemote.java`
  - **Scripts Created**: pluspm.action.fillwogen.py, pluspm.action.updateuponcompletion.py
  - **PWC Review**: Convert to AutoScript: ✅ Completed | Complexity: High | Business Area: PM (Preventive Maintenance)
  - **Note**: Nuclear PM work order generation (ORG1 org only), Performance date calculation with grace days, Early/late date escalation logic
  - `TMGMaximo\businessobjects\tmg\plus\app\pm\TMG_PlusPM.java`
  - `TMGMaximo\businessobjects\tmg\plus\app\pm\TMG_PlusPMSet.java`
  - `TMGMaximo\businessobjects\tmg\plus\app\pm\TMG_PlusPMRemote.java`
  - `TMGMaximo\businessobjects\tmg\plus\app\pm\TMG_PlusPMSetRemote.java`

#### Plus PO Module
- [ ] **TMG_PlusPO** - Plus PO extensions
  - `TMGMaximo\businessobjects\tmg\plus\app\po\TMG_PlusPO.java`
  - `TMGMaximo\businessobjects\tmg\plus\app\po\TMG_PlusPOSet.java`
  - `TMGMaximo\businessobjects\tmg\plus\app\po\TMG_PlusPORemote.java`
  - `TMGMaximo\businessobjects\tmg\plus\app\po\TMG_PlusPOSetRemote.java`

- [ ] **TMG_PlusPOLine** - Plus PO lines
  - `TMGMaximo\businessobjects\tmg\plus\app\po\TMG_PlusPOLine.java`
  - `TMGMaximo\businessobjects\tmg\plus\app\po\TMG_PlusPOLineSet.java`
  - `TMGMaximo\businessobjects\tmg\plus\app\po\TMG_PlusPOLineRemote.java`
  - `TMGMaximo\businessobjects\tmg\plus\app\po\TMG_PlusPOLineSetRemote.java`

- [x] **TMG_PlusPOTerm** - Plus PO terms
  - `TMGMaximo\businessobjects\tmg\plus\app\po\TMG_PlusPOTerm.java`
  - `TMGMaximo\businessobjects\tmg\plus\app\po\TMG_PlusPOTermSet.java`
  - `TMGMaximo\businessobjects\tmg\plus\app\po\TMG_PlusPOTermRemote.java`
  - `TMGMaximo\businessobjects\tmg\plus\app\po\TMG_PlusPOTermSetRemote.java`
  - **Scripts Created**: pluspoterm.obj.add.py, pluspoterm.obj.delete.py
  - **Batch**: 21 | **Status**: ✅ Completed

#### Plus PR Module
- [ ] **TMG_PlusPR** - Plus PR extensions
  - `TMGMaximo\businessobjects\tmg\plus\app\pr\TMG_PlusPR.java`
  - `TMGMaximo\businessobjects\tmg\plus\app\pr\TMG_PlusPRSet.java`
  - `TMGMaximo\businessobjects\tmg\plus\app\pr\TMG_PlusPRRemote.java`
  - `TMGMaximo\businessobjects\tmg\plus\app\pr\TMG_PlusPRSetRemote.java`

- [ ] **TMG_PlusPRLine** - Plus PR lines
  - `TMGMaximo\businessobjects\tmg\plus\app\pr\TMG_PlusPRLine.java`
  - `TMGMaximo\businessobjects\tmg\plus\app\pr\TMG_PlusPRLineSet.java`
  - `TMGMaximo\businessobjects\tmg\plus\app\pr\TMG_PlusPRLineRemote.java`
  - `TMGMaximo\businessobjects\tmg\plus\app\pr\TMG_PlusPRLineSetRemote.java`

#### Plus RFQ Module
- [x] **TMG_PlusRFQ** - Plus RFQ extensions
  - `TMGMaximo\businessobjects\tmg\plus\app\rfq\TMG_PlusRFQ.java`
  - `TMGMaximo\businessobjects\tmg\plus\app\rfq\TMG_PlusRFQSet.java`
  - `TMGMaximo\businessobjects\tmg\plus\app\rfq\TMG_PlusRFQRemote.java`
  - `TMGMaximo\businessobjects\tmg\plus\app\rfq\TMG_PlusRFQSetRemote.java`
  - **Scripts Created**: plusrfq.obj.add.py
  - **Batch**: 21 | **Status**: ✅ Completed

- [x] **TMG_PlusRFQLine** - Plus RFQ lines
  - `TMGMaximo\businessobjects\tmg\plus\app\rfq\TMG_PlusRFQLine.java`
  - `TMGMaximo\businessobjects\tmg\plus\app\rfq\TMG_PlusRFQLineSet.java`
  - `TMGMaximo\businessobjects\tmg\plus\app\rfq\TMG_PlusRFQLineRemote.java`
  - `TMGMaximo\businessobjects\tmg\plus\app\rfq\TMG_PlusRFQLineSetRemote.java`
  - **Scripts Created**: plusrfqline.obj.add.py
  - **Batch**: 21 | **Status**: ✅ Completed

- [x] **TMG_PlusRFQVendor** - Plus RFQ vendors
  - `TMGMaximo\businessobjects\tmg\plus\app\rfq\TMG_PlusRFQVendor.java`
  - `TMGMaximo\businessobjects\tmg\plus\app\rfq\TMG_PlusRFQVendorSet.java`
  - `TMGMaximo\businessobjects\tmg\plus\app\rfq\TMG_PlusRFQVendorRemote.java`
  - `TMGMaximo\businessobjects\tmg\plus\app\rfq\TMG_PlusRFQVendorSetRemote.java`
  - **Scripts Created**: plusrfqvendor.obj.add.py
  - **Batch**: 21 | **Status**: ✅ Completed

- [x] **TMG_PlusQuotationLine** - Plus quotation lines
  - `TMGMaximo\businessobjects\tmg\plus\app\rfq\TMG_PlusQuotationLine.java`
  - `TMGMaximo\businessobjects\tmg\plus\app\rfq\TMG_PlusQuotationLineSet.java`
  - `TMGMaximo\businessobjects\tmg\plus\app\rfq\TMG_PlusQuotationLineRemote.java`
  - `TMGMaximo\businessobjects\tmg\plus\app\rfq\TMG_PlusQuotationLineSetRemote.java`
  - **Scripts Created**: plusquotationline.obj.add.py
  - **Batch**: 21 | **Status**: ✅ Completed

#### Plus WO/Service Module
- [x] **TMG_PlusWO** - Plus work order extensions
  - `TMGMaximo\businessobjects\tmg\plus\app\workorder\TMG_PlusWO.java`
  - `TMGMaximo\businessobjects\tmg\plus\app\workorder\TMG_PlusWOSet.java`
  - `TMGMaximo\businessobjects\tmg\plus\app\workorder\TMG_PlusWORemote.java`
  - `TMGMaximo\businessobjects\tmg\plus\app\workorder\TMG_PlusWOSetRemote.java`
  - **Scripts Created**: pluswo.obj.init.py, pluswo.obj.add.py
  - **Batch**: 22 | **Status**: ✅ Completed

- [x] **TMG_PlusServiceItem** - Plus service items
  - `TMGMaximo\businessobjects\tmg\plus\app\service\TMG_PlusServiceItem.java`
  - `TMGMaximo\businessobjects\tmg\plus\app\service\TMG_PlusServiceItemSet.java`
  - `TMGMaximo\businessobjects\tmg\plus\app\service\TMG_PlusServiceItemRemote.java`
  - `TMGMaximo\businessobjects\tmg\plus\app\service\TMG_PlusServiceItemSetRemote.java`
  - **Scripts Created**: plusserviceitem.obj.add.py, plusserviceitem.obj.delete.py
  - **Batch**: 22 | **Status**: ✅ Completed

#### Plus Site/Org Module
- [x] **TMG_Organization** - Plus organization (37 LOC, Empty Template)
  - `TMGMaximo\businessobjects\tmg\plus\app\organization\TMG_Organization.java`
  - `TMGMaximo\businessobjects\tmg\plus\app\organization\TMG_OrganizationSet.java`
  - `TMGMaximo\businessobjects\tmg\plus\app\organization\TMG_OrganizationRemote.java`
  - `TMGMaximo\businessobjects\tmg\plus\app\organization\TMG_OrganizationSetRemote.java`
  - **Scripts Created**: None (empty template with no custom logic)
  - **PWC Review**: Convert to AutoScript: N/A | Complexity: N/A | Business Area: Site/Organization
  - **Note**: Empty template extending PlusOrganization, used by TMG_PlusItem for org defaults

- [x] **TMG_SpecialInd** - Special indicators
  - `TMGMaximo\businessobjects\tmg\plus\app\site\TMG_SpecialInd.java`
  - `TMGMaximo\businessobjects\tmg\plus\app\site\TMG_SpecialIndSet.java`
  - `TMGMaximo\businessobjects\tmg\plus\app\site\TMG_SpecialIndRemote.java`
  - `TMGMaximo\businessobjects\tmg\plus\app\site\TMG_SpecialIndSetRemote.java`
  - **Scripts Created**: specialind.obj.delete.py
  - **PWC Review**: Convert to AutoScript: ✅ Completed | Complexity: Low | Business Area: Special Indicators
  - **Note**: Cascade delete to TMG_SILOCSTOSI location relationships

- [x] **TMG_SpecialIndLocs** - Special indicator locations (TR012297, TR018515, ALM 1415)
  - `TMGMaximo\businessobjects\tmg\plus\app\site\TMG_SpecialIndLocs.java`
  - `TMGMaximo\businessobjects\tmg\plus\app\site\TMG_SpecialIndLocsSet.java`
  - `TMGMaximo\businessobjects\tmg\plus\app\site\TMG_SpecialIndLocsRemote.java`
  - `TMGMaximo\businessobjects\tmg\plus\app\site\TMG_SpecialIndLocsSetRemote.java`
  - **Scripts Created**: specialindlocs.obj.save.py
  - **PWC Review**: Convert to AutoScript: ✅ Completed | Complexity: Medium | Business Area: Special Indicators/Locations
  - **Note**: Set TMG_PLUSMRULE/TMG_TRR flags based on TMG_EVALUATIONSTAT, update location changedate for integration events

#### Plus V Extensions
- [ ] **TMG_PlusVJobPlan** - Plus V job plan
  - `TMGMaximo\businessobjects\tmg\plus\app\jobplan\TMG_PlusVJobPlan.java`
  - `TMGMaximo\businessobjects\tmg\plus\app\jobplan\TMG_PlusVJobPlanSet.java`
  - `TMGMaximo\businessobjects\tmg\plus\app\jobplan\TMG_PlusVJobPlanRemote.java`
  - `TMGMaximo\businessobjects\tmg\plus\app\jobplan\TMG_PlusVJobPlanSetRemote.java`

- [ ] **TMG_PlusVLabTrans** - Plus V labor transactions
  - `TMGMaximo\businessobjects\tmg\plus\app\labor\TMG_PlusVLabTrans.java`
  - `TMGMaximo\businessobjects\tmg\plus\app\labor\TMG_PlusVLabTransSet.java`
  - `TMGMaximo\businessobjects\tmg\plus\app\labor\TMG_PlusVLabTransRemote.java`
  - `TMGMaximo\businessobjects\tmg\plus\app\labor\TMG_PlusVLabTransSetRemote.java`

- [ ] **TMG_PlusVPerson** - Plus V person
  - `TMGMaximo\businessobjects\tmg\plus\app\person\TMG_PlusVPerson.java`
  - `TMGMaximo\businessobjects\tmg\plus\app\person\TMG_PlusVPersonSet.java`
  - `TMGMaximo\businessobjects\tmg\plus\app\person\TMG_PlusVPersonRemote.java`
  - `TMGMaximo\businessobjects\tmg\plus\app\person\TMG_PlusVPersonSetRemote.java`

#### Primavera Integration
- [ ] **TMG_PSSPVWOActivity** - Primavera WO activity
  - `TMGMaximo\businessobjects\tmg\app\workorder\TMG_PSSPVWOActivity.java`
  - `TMGMaximo\businessobjects\tmg\app\workorder\TMG_PSSPVWOActivitySet.java`
  - `TMGMaximo\businessobjects\tmg\app\workorder\TMG_PSSPVWOActivityRemote.java`
  - `TMGMaximo\businessobjects\tmg\app\workorder\TMG_PSSPVWOActivitySetRemote.java`

- [ ] **TMG_WOIssue** - Work order issues
  - `TMGMaximo\businessobjects\tmg\app\workorder\TMG_WOIssue.java`
  - `TMGMaximo\businessobjects\tmg\app\workorder\TMG_WOIssueSet.java`
  - `TMGMaximo\businessobjects\tmg\app\workorder\TMG_WOIssueRemote.java`
  - `TMGMaximo\businessobjects\tmg\app\workorder\TMG_WOIssueSetRemote.java`

### ⚠️ Non-Convertible Components (15+ items)
**Cron Tasks** (Must remain Java):
- TMG_GenInvCronTask (CLR invoice generation)
- TMG_ValClrTSCronTask (Timesheet validation)
- TMG_AddCimUsersCronTask (CIM user addition)
- TMG_GenerateCIMWorkWeek (CIM work week)
- TMG_POCloseCronTask (PO closure)
- TMG_PMWoGenCronTask (PM work order generation)
- TMG_CompInactiveCronTask (Company inactivation)
- TMG_RunStoredProcedureCronTask (Stored procedure execution)
- TMG_DataPurgeCronTask (Data purge)
- TMG_STTUpdateCronTask (STT updates)
- TMG_ReorderCron (Reorder processing)
- TMG_MeasurePointWoGenCronTask (Measure point WO generation)
- TMG_PMValidationCron (PM validation)
- EwpRptDocCleanupCronTask (EWP cleanup)
- Plus various DPA/MIF/Integration cron tasks

**Status Handlers** (Must remain Java):
- TMG_MRStatusHandler
- TMG_LaborViewStatusHandler
- TMG_MasterViewStatusHandler
- TMG_InvoiceStatusHandler
- TMG_MaxUserStatusHandler
- TMG_InvStatusHandler
- TMG_ItemStatusHandler
- TMG_ItemOrgStatusHandler
- TMG_PlusPOStatusHandler
- TMG_PlusPRStatusHandler

**Escalation Actions** (Must remain Java - 7+ actions):
- TMG_DeleteWFAssignmentAction
- TMG_DeleteWKCOMWOReserves
- TMG_MRPriyaStatusClose
- TMG_TSStatusChange
- TMG_UpdatePMWorkorders
- TMG_UpdatePOInvoiceTotal
- TMG_UpdPOLstActivityDate
- TMG_WOStatusAction

**Workflow Actions** (Must remain Java - 15+ actions):
- TMG_AutoAccept
- TMG_EmailToSupplier
- TMG_FaxToSupplier
- TMG_GenerateApprovedRFQReport
- TMG_GenerateAwardSummaryReport
- TMG_GenerateContractReport
- TMG_GenerateDockReceiptReport
- TMG_GenerateDocumentationCheckListReport
- TMG_GenerateReportAction
- TMG_PrintReportAction
- TMG_ReopenPmcr
- TMG_RFQSendAction
- TMG_SendToDocumentum
- TMG_SetPOForSupplier
- TMG_ValidateWOGL
- TMG_ValidateWOTaskGL
- TMG_WOGLCopyParentToTask
- TMG_WOOutOfSeq

**Integration Classes** (Must remain Java - 100+ classes):
- All TMG_*UserExit classes (50+)
- All TMG_*InProcess classes (30+)
- All TMG_*EventFilter classes (10+)
- All TMG_*OutProcess classes (10+)
- AVM service integration (20+ classes)
- MIF/JMS/Router utilities

**Utility Classes** (Must remain Java):
- TMG_CommonConstants
- TMG_CommonFunctions
- TMG_IssueLogicAlgo
- TMG_AVMCall
- TMG_ThreadUtils
- TMG_BIRTUtility
- TMG_TMGUtil
- LoadDrivers
- EncryptDecryptFile

---

## What Are Maximo Business Objects (MBOs)?

MBOs in Maximo are specialized Java classes that:
- Extend `psdi.mbo.Mbo` (business objects) or `psdi.mbo.MboSet` (collections)
- Implement `*Remote` interfaces for RMI access
- Override lifecycle methods (`init()`, `add()`, `save()`, `delete()`, `appValidate()`)
- Implement custom business logic for specific tables
- Follow naming convention: `TMG_{TableName}` and `TMG_{TableName}Set`

### Common Base Classes
- `psdi.mbo.Mbo` - Base business object
- `psdi.mbo.MboSet` - Business object collection
- `psdi.mbo.custapp.CustomMbo` - Custom MBO base
- Various domain-specific base classes (ClassSpec, WorkOrder, PO, etc.)

---

## MBO Conversion Strategy

### Conversion Approach
1. **Object Launch Points**: For init(), add() methods
2. **Attribute Launch Points**: For field validation in appValidate()
3. **Custom Actions**: For complex business methods
4. **Integration Objects**: For external system interactions
5. **Escalations/Actions**: For background processing

### Non-Convertible Patterns
- Complex MboSet operations requiring multiple queries
- Direct JDBC/SQL operations
- RMI/Remote method calls
- UI-specific logic
- Complex transaction management

---

## Module 1: Asset Catalog Management (1 MBO)

### Overview
Business objects for asset classification and specification management.

### MBOs

#### 1.1 TMG_ClassSpec ✅ CONVERTED
- **Java Files**: 
  - `tmg/app/assetcatalog/TMG_ClassSpec.java` (Mbo)
  - `tmg/app/assetcatalog/TMG_ClassSpecSet.java` (MboSet)
  - `tmg/app/assetcatalog/TMG_ClassSpecRemote.java` (Remote Interface)
  - `tmg/app/assetcatalog/TMG_ClassSpecSetRemote.java` (Remote Interface)
- **Base Class**: `ClassSpec` (extends `Mbo`)
- **Status**: ✅ Converted to automation scripts
- **Automation Scripts**: `classspec/classspec.obj.init.py`, `classspec/classspec.obj.add.py`
- **Priority**: Medium
- **Complexity**: Simple
- **PWC Recommendation**: Convert to AutoScript: Yes
- **TR**: TR008763

**Business Logic**:
- Manages classification specifications for assets
- Initializes USEINLOCDESC field to false for new records
- Sets USEINLOCDESC to null on add to allow proper initialization

**Key Methods**:
- `init()`: Sets USEINLOCDESC to false when adding new record
- `add()`: Sets USEINLOCDESC to null
- `modify()`, `canDelete()`, `delete()`, `undelete()`, `save()`, `appValidate()`: Call super only

**MboSet Operations**:
- Standard collection operations (no custom logic)

**Conversion Status**: Complete - 2 object launch points created

---

## Module 2: Contractor Labor & Rates (CLR) (7 MBOs) 🔥 HIGH COMPLEXITY

### Overview
Complex business objects for contractor labor rates, timesheets, invoice generation, and cost calculations.

### MBOs

#### 2.1 TMG_Ts ⭐ HIGH PRIORITY
- **Java Files**: 
  - `tmg/app/clr/TMG_Ts.java` (CustomMbo)
  - `tmg/app/clr/TMG_TsSet.java` (MboSet)
  - `tmg/app/clr/TMG_TsRemote.java` (Remote Interface)
  - `tmg/app/clr/TMG_TsSetRemote.java` (Remote Interface)
- **Base Class**: `CustomMbo`
- **Status**: ⬜ Not Started
- **Priority**: High
- **Complexity**: Complex
- **PWC Recommendation**: Convert to AutoScript: Partially
- **Lines of Code**: 526+
- **EMRs**: CC5044982-3, CC5266303-1, CC5366303-1, INC000000163903, EMR 163903-48536

**Business Logic**:
- Contractor timesheet management
- Total cost calculation and PO remaining cost tracking
- Duplicate functionality for timesheet copying
- Invoice generation interface
- Performance optimizations for cron task processing
- Complex cost calculations across PO lines

**Key Methods**:
- `init()`: Initialize timesheet
- `save()`: Calculate costs, validate PO budgets
- `appValidate()`: Business rule validation
- `duplicate()`: Copy timesheet functionality
- `calculateTotalCost()`: Sum line costs
- `getPOCostInformation()`: Retrieve PO cost details for display

**MboSet Operations**:
- Custom query filters for timesheet collections

**Conversion Challenges**:
- Complex cost calculations requiring multiple MboSet queries
- PO budget validation
- Invoice generation logic
- Performance-critical code for cron tasks

---

#### 2.2 TMG_Tsline
- **Java Files**: 
  - `tmg/app/clr/TMG_Tsline.java` (Mbo)
  - `tmg/app/clr/TMG_TslineSet.java` (MboSet)
  - `tmg/app/clr/TMG_TslineRemote.java` (Remote Interface)
  - `tmg/app/clr/TMG_TslineSetRemote.java` (Remote Interface)
- **Base Class**: `Mbo`
- **Status**: ⬜ Not Started
- **Priority**: High
- **Complexity**: Complex

**Business Logic**:
- Timesheet line items
- Labor/material/service line management
- Cost calculations per line

**MboSet Operations**:
- Standard collection operations

---

#### 2.3 TMG_TslineLab
- **Java Files**: 
  - `tmg/app/clr/TMG_TslineLab.java` (Mbo)
  - `tmg/app/clr/TMG_TslineLabSet.java` (MboSet)
  - `tmg/app/clr/TMG_TslineLabRemote.java` (Remote Interface)
  - `tmg/app/clr/TMG_TslineLabSetRemote.java` (Remote Interface)
- **Base Class**: `Mbo`
- **Status**: ⬜ Not Started
- **Priority**: High
- **Complexity**: Complex

**Business Logic**:
- Labor-specific timesheet lines
- Labor rate calculation
- Skill level and craft management
- Contractor labor cost tracking

**MboSet Operations**:
- Standard collection operations

---

#### 2.4 TMG_TslineExtra
- **Java Files**: 
  - `tmg/app/clr/TMG_TslineExtra.java` (Mbo)
  - `tmg/app/clr/TMG_TslineExtraSet.java` (MboSet)
  - `tmg/app/clr/TMG_TslineExtraRemote.java` (Remote Interface)
  - `tmg/app/clr/TMG_TslineExtraSetRemote.java` (Remote Interface)
- **Base Class**: `Mbo`
- **Status**: ⬜ Not Started
- **Priority**: Medium
- **Complexity**: Medium

**Business Logic**:
- Extra charges on timesheet lines
- Material and service extras
- Additional cost calculations

**MboSet Operations**:
- Standard collection operations

---

#### 2.5 TMG_TsAddr
- **Java Files**: 
  - `tmg/app/clr/TMG_TsAddr.java` (Mbo)
  - `tmg/app/clr/TMG_TsAddrSet.java` (MboSet)
  - `tmg/app/clr/TMG_TsAddrRemote.java` (Remote Interface)
  - `tmg/app/clr/TMG_TsAddrSetRemote.java` (Remote Interface)
- **Base Class**: `Mbo`
- **Status**: ⬜ Not Started
- **Priority**: High
- **Complexity**: Medium

**Business Logic**:
- Timesheet address/billing information
- Cost allocation by address
- Multi-location timesheet support

**MboSet Operations**:
- Standard collection operations

---

#### 2.6 TMG_TsXtraAddr
- **Java Files**: 
  - `tmg/app/clr/TMG_TsXtraAddr.java` (Mbo)
  - `tmg/app/clr/TMG_TsXtraAddrSet.java` (MboSet)
  - `tmg/app/clr/TMG_TsXtraAddrRemote.java` (Remote Interface)
  - `tmg/app/clr/TMG_TsXtraAddrSetRemote.java` (Remote Interface)
- **Base Class**: `Mbo`
- **Status**: ⬜ Not Started
- **Priority**: Medium
- **Complexity**: Simple

**Business Logic**:
- Extra address charges for timesheets
- Additional billing locations

**MboSet Operations**:
- Standard collection operations

---

#### 2.7 TMG_GenInvCronTask ⚠️ CRON TASK
- **Java Path**: `tmg/app/clr/TMG_GenInvCronTask.java`
- **Type**: Cron Task (Not Convertible)
- **Status**: ⚠️ Remains Java
- **Priority**: High
- **Complexity**: Complex

**Business Logic**:
- Automated invoice generation from approved timesheets
- Batch processing of contractor labor charges
- Integration with accounts payable

**Conversion Note**: Cron tasks remain as Java - not convertible to automation scripts

---

#### 2.8 TMG_ValClrTSCronTask ⚠️ CRON TASK
- **Java Path**: `tmg/app/clr/TMG_ValClrTSCronTask.java`
- **Type**: Cron Task (Not Convertible)
- **Status**: ⚠️ Remains Java
- **Priority**: High
- **Complexity**: Complex
- **EMR**: CC5044982-3

**Business Logic**:
- Timesheet validation cron task
- Performance optimizations for MEA
- Batch validation of contractor timesheets

**Conversion Note**: Cron tasks remain as Java - not convertible to automation scripts

---

## Module 3: Contract Management (3 MBOs)

### Overview
Business objects for contract management, including labor, activities, and contract types.

### MBOs

#### 3.1 TMG_ContActivity
- **Java Files**: 
  - `tmg/app/contract/common/TMG_ContActivity.java` (Mbo)
  - `tmg/app/contract/common/TMG_ContActivitySet.java` (MboSet)
  - `tmg/app/contract/common/TMG_ContActivityRemote.java` (Remote Interface)
  - `tmg/app/contract/common/TMG_ContActivitySetRemote.java` (Remote Interface)
- **Base Class**: `Mbo`
- **Status**: ⬜ Not Started
- **Priority**: Medium
- **Complexity**: Medium

**Business Logic**:
- Contract activity tracking
- Contract-related activities and milestones

**MboSet Operations**:
- Standard collection operations

---

#### 3.2 TMG_ContLaborAddr
- **Java Files**: 
  - `tmg/app/contract/labor/TMG_ContLaborAddr.java` (Mbo)
  - `tmg/app/contract/labor/TMG_ContLaborAddrSet.java` (MboSet)
  - `tmg/app/contract/labor/TMG_ContLaborAddrRemote.java` (Remote Interface)
  - `tmg/app/contract/labor/TMG_ContLaborAddrSetRemote.java` (Remote Interface)
- **Base Class**: `Mbo`
- **Status**: ⬜ Not Started
- **Priority**: High
- **Complexity**: Medium

**Business Logic**:
- Contract labor address/billing information
- Labor cost allocation by address
- Skill level and craft assignments

**MboSet Operations**:
- Standard collection operations

---

#### 3.3 TMG_ContLaborOtr
- **Java Files**: 
  - `tmg/app/contract/labor/TMG_ContLaborOtr.java` (Mbo)
  - `tmg/app/contract/labor/TMG_ContLaborOtrSet.java` (MboSet)
  - `tmg/app/contract/labor/TMG_ContLaborOtrRemote.java` (Remote Interface)
  - `tmg/app/contract/labor/TMG_ContLaborOtrSetRemote.java` (Remote Interface)
- **Base Class**: `Mbo`
- **Status**: ⬜ Not Started
- **Priority**: Medium
- **Complexity**: Medium

**Business Logic**:
- Contract labor overtime rates
- OT calculation and billing

**MboSet Operations**:
- Standard collection operations

---

## Module 4: Inventory Management (2 MBOs)

### Overview
Custom inventory business objects for consignment tracking and special handling fees.

### MBOs

#### 4.1 TMG_Consignxref
- **Java Files**: 
  - `tmg/app/inventory/TMG_Consignxref.java` (Mbo)
  - `tmg/app/inventory/TMG_ConsignxrefSet.java` (MboSet)
  - `tmg/app/inventory/TMG_ConsignxrefRemote.java` (Remote Interface)
  - `tmg/app/inventory/TMG_ConsignxrefSetRemote.java` (Remote Interface)
- **Base Class**: `Mbo`
- **Status**: ⬜ Not Started
- **Priority**: High
- **Complexity**: Medium
- **Extension**: SC-9.23 (Consignment Items)

**Business Logic**:
- Consignment inventory cross-reference
- Tracks consigned items by vendor
- Links inventory to vendor consignment agreements

**MboSet Operations**:
- Standard collection operations

---

#### 4.2 TMG_Shftype
- **Java Files**: 
  - `tmg/app/inventory/TMG_Shftype.java` (Mbo)
  - `tmg/app/inventory/TMG_ShftypeSet.java` (MboSet)
  - `tmg/app/inventory/TMG_ShftypeRemote.java` (Remote Interface)
  - `tmg/app/inventory/TMG_ShftypeSetRemote.java` (Remote Interface)
- **Base Class**: `Mbo`
- **Status**: ⬜ Not Started
- **Priority**: Low
- **Complexity**: Simple

**Business Logic**:
- Special Handling Fee (SHF) type definitions
- SHF commodity codes
- Fee calculation rules

**MboSet Operations**:
- Standard collection operations

---

## Module 5: Invoice Management (2 MBOs) ⭐ HIGH PRIORITY

### Overview
Invoice payment tracking and comprehensive invoice processing with CLR transaction support.

### MBOs

#### 5.1 TMG_Invoice
- **Java Files**: 
  - `tmg/app/invoice/TMG_Invoice.java` (Mbo - extends Invoice)
  - `tmg/app/invoice/TMG_InvoiceSet.java` (MboSet)
  - `tmg/app/invoice/TMG_InvoiceRemote.java` (Remote Interface)
  - `tmg/app/invoice/TMG_InvoiceSetRemote.java` (Remote Interface)
- **Base Class**: `Invoice` (extends `Mbo`)
- **Status**: ⬜ Not Started
- **Priority**: High
- **Complexity**: Complex
- **Lines of Code**: 418+
- **TRs**: TR007595, TR011833, TR14971, TR016924, TR17022, TR17935, TR18690

**Business Logic**:
- Complex invoice processing for CLR (Contractor Labor Rates)
- Creates positive/negative receipts for PO lines with RECEIPTREQD=false
- Handles contract labor invoice approval
- Zero quantity invoice processing
- GL credit account management
- CLR transaction creation (doCLRProcess)
- Service/material receipt transaction creation
- Work order cost updates on invoice approval
- Loaded cost calculation for material receipts

**Key Methods**:
- `doProcess()`: Custom invoice processing
- `validateForApproval()`: Extended validation for approval
- `doCLRProcess()`: Create CLR transactions
- Receipt transaction creation and management
- Cost allocation to work orders

**MboSet Operations**:
- Standard collection operations
- Complex transaction management

**Conversion Challenges**:
- Complex CLR transaction logic
- Receipt creation workflows
- Work order cost cascading
- Status change handling
- Memory management (MboSet cleanup)

---

#### 5.2 TMG_InvoicePayment
- **Java Files**: 
  - `tmg/app/invoice/TMG_InvoicePayment.java` (Mbo)
  - `tmg/app/invoice/TMG_InvoicePaymentSet.java` (MboSet)
  - `tmg/app/invoice/TMG_InvoicePaymentRemote.java` (Remote Interface)
  - `tmg/app/invoice/TMG_InvoicePaymentSetRemote.java` (Remote Interface)
- **Base Class**: `Mbo`
- **Status**: ⬜ Not Started
- **Priority**: Medium
- **Complexity**: Medium

**Business Logic**:
- Invoice payment tracking
- Payment status management
- Integration with accounts payable

**MboSet Operations**:
- Standard collection operations

---

## Module 6: Job Plan Management (5 MBOs)

### Overview
Job plan extensions for reviews, functional tests, and support information.

### MBOs

#### 6.1 TMG_JobPreReviews
- **Java Files**: 
  - `tmg/app/jobplan/TMG_JobPreReviews.java` (Mbo)
  - `tmg/app/jobplan/TMG_JobPreReviewsSet.java` (MboSet)
  - `tmg/app/jobplan/TMG_JobPreReviewsRemote.java` (Remote Interface)
  - `tmg/app/jobplan/TMG_JobPreReviewsSetRemote.java` (Remote Interface)
- **Base Class**: `Mbo`
- **Status**: ⬜ Not Started
- **Priority**: Medium
- **Complexity**: Simple

**Business Logic**:
- Pre-execution job plan reviews
- Review checklist tracking
- Approval workflow

**MboSet Operations**:
- Standard collection operations

---

#### 6.2 TMG_JobPostReview
- **Java Files**: 
  - `tmg/app/jobplan/TMG_JobPostReview.java` (Mbo)
  - `tmg/app/jobplan/TMG_JobPostReviewSet.java` (MboSet)
  - `tmg/app/jobplan/TMG_JobPostReviewRemote.java` (Remote Interface)
  - `tmg/app/jobplan/TMG_JobPostReviewSetRemote.java` (Remote Interface)
- **Base Class**: `Mbo`
- **Status**: ⬜ Not Started
- **Priority**: Medium
- **Complexity**: Simple

**Business Logic**:
- Post-execution job plan reviews
- Completion verification
- Lessons learned capture

**MboSet Operations**:
- Standard collection operations

---

#### 6.3 TMG_JobScafInsul
- **Java Files**: 
  - `tmg/app/jobplan/TMG_JobScafInsul.java` (Mbo)
  - `tmg/app/jobplan/TMG_JobScafInsulSet.java` (MboSet)
  - `tmg/app/jobplan/TMG_JobScafInsulRemote.java` (Remote Interface)
  - `tmg/app/jobplan/TMG_JobScafInsulSetRemote.java` (Remote Interface)
- **Base Class**: `Mbo`
- **Status**: ⬜ Not Started
- **Priority**: Low
- **Complexity**: Simple

**Business Logic**:
- Scaffolding and insulation requirements for job plans
- Material tracking for scaffolding
- Specialized work requirements

**MboSet Operations**:
- Standard collection operations

---

#### 6.4 TMG_JobSupport
- **Java Files**: 
  - `tmg/app/jobplan/TMG_JobSupport.java` (Mbo)
  - `tmg/app/jobplan/TMG_JobSupportSet.java` (MboSet)
  - `tmg/app/jobplan/TMG_JobSupportRemote.java` (Remote Interface)
  - `tmg/app/jobplan/TMG_JobSupportSetRemote.java` (Remote Interface)
- **Base Class**: `Mbo`
- **Status**: ⬜ Not Started
- **Priority**: Low
- **Complexity**: Simple

**Business Logic**:
- Job support information
- Required support resources
- Support coordination

**MboSet Operations**:
- Standard collection operations

---

#### 6.5 TMG_JPFuncTest
- **Java Files**: 
  - `tmg/app/jobplan/TMG_JPFuncTest.java` (Mbo)
  - `tmg/app/jobplan/TMG_JPFuncTestSet.java` (MboSet)
  - `tmg/app/jobplan/TMG_JPFuncTestRemote.java` (Remote Interface)
  - `tmg/app/jobplan/TMG_JPFuncTestSetRemote.java` (Remote Interface)
- **Base Class**: `Mbo`
- **Status**: ⬜ Not Started
- **Priority**: Medium
- **Complexity**: Simple

**Business Logic**:
- Functional testing requirements in job plans
- Test procedures and criteria
- Pass/fail tracking

**MboSet Operations**:
- Standard collection operations

---

## Module 7: Reporting & Queue Management (2 MBOs)

### Overview
Custom reporting queue management for asynchronous report generation.

### MBOs

#### 7.1 TMG_ReportQueue
- **Java Files**: 
  - `tmg/app/tmg_reportqueue/TMG_ReportQueue.java` (Mbo)
  - `tmg/app/tmg_reportqueue/TMG_ReportQueueSet.java` (MboSet)
  - `tmg/app/tmg_reportqueue/TMG_ReportQueueRemote.java` (Remote Interface)
  - `tmg/app/tmg_reportqueue/TMG_ReportQueueSetRemote.java` (Remote Interface)
- **Base Class**: `Mbo`
- **Status**: ⬜ Not Started
- **Priority**: Low
- **Complexity**: Medium

**Business Logic**:
- Report request queue management
- Asynchronous report generation
- Report status tracking

**MboSet Operations**:
- Standard collection operations

---

#### 7.2 TMG_ReportingQueue
- **Java Files**: 
  - `tmg/app/tmg_reportingqueue/TMG_ReportingQueue.java` (Mbo)
  - `tmg/app/tmg_reportingqueue/TMG_ReportingQueueSet.java` (MboSet)
  - `tmg/app/tmg_reportingqueue/TMG_ReportingQueueRemote.java` (Remote Interface)
  - `tmg/app/tmg_reportingqueue/TMG_ReportingQueueSetRemote.java` (Remote Interface)
- **Base Class**: `Mbo`
- **Status**: ⬜ Not Started
- **Priority**: Low
- **Complexity**: Medium

**Business Logic**:
- Enhanced reporting queue
- Report generation tracking

**MboSet Operations**:
- Standard collection operations

---

## Module 8: Plus Extension MBOs (6 MBOs)

### Overview
Plus-module extensions for items, inventory, companies, and systems.

### MBOs

#### 8.1 TMG_ItemStatus
- **Java Files**: 
  - `tmg/plus/app/item/TMG_ItemStatus.java` (Mbo)
  - `tmg/plus/app/item/TMG_ItemStatusSet.java` (MboSet)
  - `tmg/plus/app/item/TMG_ItemStatusRemote.java` (Remote Interface)
  - `tmg/plus/app/item/TMG_ItemStatusSetRemote.java` (Remote Interface)
- **Base Class**: `Mbo`
- **Status**: ⬜ Not Started
- **Priority**: Medium
- **Complexity**: Simple

**Business Logic**:
- Custom item status definitions
- Status workflow management
- PENDING/OBSOLETE item tracking

**MboSet Operations**:
- Standard collection operations

---

#### 8.2 TMG_ItemOrgStatus
- **Java Files**: 
  - `tmg/plus/app/item/TMG_ItemOrgStatus.java` (Mbo)
  - `tmg/plus/app/item/TMG_ItemOrgStatusSet.java` (MboSet)
  - `tmg/plus/app/item/TMG_ItemOrgStatusRemote.java` (Remote Interface)
  - `tmg/plus/app/item/TMG_ItemOrgStatusSetRemote.java` (Remote Interface)
- **Base Class**: `Mbo`
- **Status**: ⬜ Not Started
- **Priority**: Medium
- **Complexity**: Simple

**Business Logic**:
- Item status by organization
- Org-specific item approvals

**MboSet Operations**:
- Standard collection operations

---

#### 8.3 TMG_SourcingCode
- **Java Files**: 
  - `tmg/plus/app/item/TMG_SourcingCode.java` (Mbo)
  - `tmg/plus/app/item/TMG_SourcingCodeSet.java` (MboSet)
  - `tmg/plus/app/item/TMG_SourcingCodeRemote.java` (Remote Interface)
  - `tmg/plus/app/item/TMG_SourcingCodeSetRemote.java` (Remote Interface)
- **Base Class**: `Mbo`
- **Status**: ⬜ Not Started
- **Priority**: Low
- **Complexity**: Simple

**Business Logic**:
- Item sourcing code definitions
- Purchasing strategy indicators

**MboSet Operations**:
- Standard collection operations

---

#### 8.4 TMG_InvStatus
- **Java Files**: 
  - `tmg/plus/app/inventory/TMG_InvStatus.java` (Mbo)
  - `tmg/plus/app/inventory/TMG_InvStatusSet.java` (MboSet)
  - `tmg/plus/app/inventory/TMG_InvStatusRemote.java` (Remote Interface)
  - `tmg/plus/app/inventory/TMG_InvStatusSetRemote.java` (Remote Interface)
- **Base Class**: `Mbo`
- **Status**: ⬜ Not Started
- **Priority**: Medium
- **Complexity**: Simple

**Business Logic**:
- Custom inventory status definitions
- Inventory availability tracking

**MboSet Operations**:
- Standard collection operations

---

#### 8.5 TMG_PlusSC_CompNucQA
- **Java Files**: 
  - `tmg/plus/app/company/TMG_PlusSC_CompNucQA.java` (Mbo)
  - `tmg/plus/app/company/TMG_PlusSC_CompNucQASet.java` (MboSet)
  - `tmg/plus/app/company/TMG_PlusSC_CompNucQARemote.java` (Remote Interface)
  - `tmg/plus/app/company/TMG_PlusSC_CompNucQASetRemote.java` (Remote Interface)
- **Base Class**: `Mbo`
- **Status**: ⬜ Not Started
- **Priority**: Low
- **Complexity**: Simple

**Business Logic**:
- Company nuclear QA records
- Regulatory compliance tracking

**MboSet Operations**:
- Standard collection operations

---

#### 8.6 TMG_Systems
- **Java Files**: 
  - `tmg/plus/app/system/TMG_Systems.java` (Mbo)
  - `tmg/plus/app/system/TMG_SystemsSet.java` (MboSet)
  - `tmg/plus/app/system/TMG_SystemsRemote.java` (Remote Interface)
  - `tmg/plus/app/system/TMG_SystemsSetRemote.java` (Remote Interface)
- **Base Class**: `Mbo`
- **Status**: ⬜ Not Started
- **Priority**: Low
- **Complexity**: Simple

**Business Logic**:
- System definitions and tracking
- Asset system hierarchies

**MboSet Operations**:
- Standard collection operations

---

## Module 9: Workflow Management (3 MBOs)

### Overview
Workflow instance tracking and custom workflow processes.

### MBOs

#### 9.1 TMG_WFInstance
- **Java Files**: 
  - `tmg/workflow/TMG_WFInstance.java` (Mbo)
  - `tmg/workflow/TMG_WFInstanceSet.java` (MboSet)
  - `tmg/workflow/TMG_WFInstanceRemote.java` (Remote Interface)
  - `tmg/workflow/TMG_WFInstanceSetRemote.java` (Remote Interface)
- **Base Class**: `Mbo`
- **Status**: ⬜ Not Started
- **Priority**: Medium
- **Complexity**: Medium

**Business Logic**:
- Workflow instance management
- Process tracking and status

**MboSet Operations**:
- Standard collection operations

---

#### 9.2 TMG_WFPOFromPR
- **Java Path**: `tmg/workflow/TMG_WFPOFromPR.java`
- **Status**: ⬜ Not Started
- **Priority**: High
- **Complexity**: Complex

**Business Logic**:
- Workflow for creating POs from PRs
- Automated purchase order generation
- Approval routing

**Note**: Workflow process class (not standard Mbo/MboSet)

---

#### 9.3 TMG_WorkflowNoStatus / TMG_WorkflowOkStatus
- **Java Path**: `tmg/workflow/TMG_WorkflowNoStatus.java`, `TMG_WorkflowOkStatus.java`
- **Status**: ⬜ Not Started
- **Priority**: Low
- **Complexity**: Simple

**Business Logic**:
- Workflow status helper classes
- Status validation utilities

---

## Module 10: Work Order Management (4 MBOs) ⭐ HIGH PRIORITY

### Overview
Work order business objects for feedback logs, work plan materials, services, and pre/post reviews.

### MBOs

#### 10.1 TMG_FeedBackLog
- **Java Files**: 
  - `tmg/app/workorder/TMG_FeedBackLog.java` (CustomMbo)
  - `tmg/app/workorder/TMG_FeedBackLogSet.java` (MboSet)
  - `tmg/app/workorder/TMG_FeedBackLogRemote.java` (Remote Interface)
  - `tmg/app/workorder/TMG_FeedBackLogSetRemote.java` (Remote Interface)
- **Base Class**: `CustomMbo`
- **Status**: ⬜ Not Started
- **Priority**: High
- **Complexity**: Complex
- **EMRs**: ALM 4132, PPM 33182

**Business Logic**:
- Work order feedback log management
- Updates workorder.tmg_pmfeedbkReq field based on feedback
- Process feedback details multiselect dialog
- AWC (Adverse Weather Conditions) tracking
- Duplicate prevention for feedback entries

**Key Methods**:
- `init()`: Initialize feedback log with criteria lists
- `save()`: Process feedback and update work order
- Multiple ArrayList management for criteria tracking

**MboSet Operations**:
- Standard collection operations

**Conversion Challenges**:
- Complex ArrayList management
- Multi-criteria evaluation logic
- Work order field updates

---

#### 10.2 TMG_WPMaterial
- **Java Files**: 
  - `tmg/app/workorder/TMG_WPMaterial.java` (Mbo - extends WPMaterial)
  - `tmg/app/workorder/TMG_WPMaterialSet.java` (MboSet)
  - `tmg/app/workorder/TMG_WPMaterialRemote.java` (Remote Interface)
  - `tmg/app/workorder/TMG_WPMaterialSetRemote.java` (Remote Interface)
- **Base Class**: `WPMaterial` (extends `Mbo`)
- **Status**: ⬜ Not Started
- **Priority**: High
- **Complexity**: Complex
- **TRs**: TR013105, TR013165, TR17927, TR20002, TR20357, TR20710
- **ALMs**: ALM 3114, ALM 3269, ALM 5787
- **PPMs**: PPM 33237, PPM 37442

**Business Logic**:
- Work plan material management
- Records user who added the material
- Tax class handling for PO materials
- Issue Logic integration for material evaluation
- Triggers work order save for issueLogic calculations
- Handles permit work orders and regular WOs
- Review evaluation codes for Issue Logic Process
- Special handling for WOs without assets

**Key Methods**:
- `init()`: Initialize work plan material
- `custSave()`: Custom save triggering issue logic and WO updates
- Tax class B calculation
- Issue logic algorithm invocation

**MboSet Operations**:
- Standard collection operations

**Conversion Challenges**:
- Issue Logic algorithm integration (TMG_IssueLogicAlgo)
- Work order cascading updates
- Tax class calculations
- Permit work order handling

---

#### 10.3 TMG_WPService
- **Java Files**: 
  - `tmg/app/workorder/TMG_WPService.java` (Mbo)
  - `tmg/app/workorder/TMG_WPServiceSet.java` (MboSet)
  - `tmg/app/workorder/TMG_WPServiceRemote.java` (Remote Interface)
  - `tmg/app/workorder/TMG_WPServiceSetRemote.java` (Remote Interface)
- **Base Class**: `WPService` (extends `Mbo`)
- **Status**: ⬜ Not Started
- **Priority**: Medium
- **Complexity**: Medium

**Business Logic**:
- Work plan service management
- Service item tracking for work orders
- Service cost calculations

**MboSet Operations**:
- Standard collection operations

---

#### 10.4 TMG_PreReview / TMG_PostReview
- **Java Files**: 
  - `tmg/app/workorder/TMG_PreReview.java` (Mbo)
  - `tmg/app/workorder/TMG_PreReviewSet.java` (MboSet)
  - `tmg/app/workorder/TMG_PostReview.java` (Mbo)
  - `tmg/app/workorder/TMG_PostReviewSet.java` (MboSet)
  - Remote interfaces for both
- **Base Class**: `Mbo`
- **Status**: ⬜ Not Started
- **Priority**: Medium
- **Complexity**: Simple

**Business Logic**:
- Work order pre-execution reviews
- Work order post-execution reviews
- Review tracking and approval workflow

**MboSet Operations**:
- Standard collection operations

---

#### 10.5 TMG_AddCimUsersCronTask ⚠️ CRON TASK
- **Java Path**: `tmg/app/workorder/TMG_AddCimUsersCronTask.java`
- **Type**: Cron Task (Not Convertible)
- **Status**: ⚠️ Remains Java
- **Priority**: Medium

**Business Logic**:
- Automated CIM user addition
- Batch user processing

---

#### 10.6 TMG_GenerateCIMWorkWeek ⚠️ CRON TASK
- **Java Path**: `tmg/app/workorder/TMG_GenerateCIMWorkWeek.java`
- **Type**: Cron Task (Not Convertible)
- **Status**: ⚠️ Remains Java
- **Priority**: Medium

**Business Logic**:
- CIM work week generation
- Automated scheduling

---

## Module 11: Material Request (MR) Management (2 MBOs) ⭐ HIGH PRIORITY

### Overview
Material request business objects with issue logic integration.

### MBOs

#### 11.1 TMG_MR
- **Java Files**: 
  - `tmg/app/mr/TMG_MR.java` (Mbo - extends MR)
  - `tmg/app/mr/TMG_MRSet.java` (MboSet)
  - `tmg/app/mr/TMG_MRRemote.java` (Remote Interface)
  - `tmg/app/mr/TMG_MRSetRemote.java` (Remote Interface)
- **Base Class**: `MR` (extends `Mbo`)
- **Status**: ⬜ Not Started
- **Priority**: High
- **Complexity**: Complex
- **TRs**: TR18995, TR22218
- **CCs**: CC4872978, CC4932686-1, CC5038110-1
- **PPMs**: PPM 33237, PPM 33616, PPM 37104, PPM 38299

**Business Logic**:
- Material request management
- Issue Logic algorithm integration
- Validates all mrline gldebit accounts are fully qualified
- Status change handling
- Complex GL account validation

**Key Methods**:
- `init()`: Initialize MR
- `appValidate()`: GL debit account validation
- `callIssueLogic()`: Invoke issue logic algorithm
- `checkIssueLogicCall()`: Determine if issue logic should run
- StatusHandler integration

**MboSet Operations**:
- Standard collection operations

**Conversion Challenges**:
- Issue Logic algorithm (TMG_IssueLogicAlgo)
- Complex GL account validation across MR lines
- Status change workflows

---

#### 11.2 TMG_MRLine
- **Java Files**: 
  - `tmg/app/mr/TMG_MRLine.java` (Mbo)
  - `tmg/app/mr/TMG_MRLineSet.java` (MboSet)
  - `tmg/app/mr/TMG_MRLineRemote.java` (Remote Interface)
  - `tmg/app/mr/TMG_MRLineSetRemote.java` (Remote Interface)
- **Base Class**: `MRLine` (extends `Mbo`)
- **Status**: ⬜ Not Started
- **Priority**: High
- **Complexity**: Medium

**Business Logic**:
- MR line item management
- GL debit account validation
- Item number and quantity tracking

**MboSet Operations**:
- Standard collection operations

---

#### 11.3 TMG_MRStatusHandler ⚠️ STATUS HANDLER
- **Java Path**: `tmg/app/mr/TMG_MRStatusHandler.java`
- **Type**: Status Handler (Custom Java class)
- **Status**: ⚠️ Remains Java
- **Priority**: High

**Business Logic**:
- Material request status change handling
- Custom status workflow logic

**Note**: Status handlers typically remain as Java classes

---

## Module 12: Purchase Order (PO) Management (2 MBOs)

### Overview
Purchase order cost tracking and related business objects.

### MBOs

#### 12.1 TMG_POCost
- **Java Files**: 
  - `tmg/app/po/TMG_POCost.java` (Mbo)
  - `tmg/app/po/TMG_POCostSet.java` (MboSet)
  - `tmg/app/po/TMG_POCostRemote.java` (Remote Interface)
  - `tmg/app/po/TMG_POCostSetRemote.java` (Remote Interface)
- **Base Class**: `Mbo`
- **Status**: ⬜ Not Started
- **Priority**: Medium
- **Complexity**: Medium

**Business Logic**:
- PO cost tracking and calculations
- Cost analysis for purchase orders
- Budget monitoring

**MboSet Operations**:
- Standard collection operations

---

#### 12.2 TMG_PRLineGreaterThanPOLine
- **Java Path**: `tmg/app/po/TMG_PRLineGreaterThanPOLine.java`
- **Base Class**: `Mbo`
- **Status**: ⬜ Not Started
- **Priority**: Low
- **Complexity**: Simple

**Business Logic**:
- Validation for PR line quantities vs PO line quantities
- Ensures PR lines don't exceed PO line amounts

---

#### 12.3 TMG_POCloseCronTask ⚠️ CRON TASK
- **Java Path**: `tmg/app/po/TMG_POCloseCronTask.java`
- **Type**: Cron Task (Not Convertible)
- **Status**: ⚠️ Remains Java
- **Priority**: High

**Business Logic**:
- Automated PO closure
- Batch PO completion processing

---

## Module 13: Purchase Requisition (PR) Management (2 MBOs)

### Overview
Purchase requisition cost tracking and service management.

### MBOs

#### 13.1 TMG_PRCost
- **Java Files**: 
  - `tmg/app/pr/TMG_PRCost.java` (Mbo)
  - `tmg/app/pr/TMG_PRCostSet.java` (MboSet)
  - `tmg/app/pr/TMG_PRCostRemote.java` (Remote Interface)
  - `tmg/app/pr/TMG_PRCostSetRemote.java` (Remote Interface)
- **Base Class**: `Mbo`
- **Status**: ⬜ Not Started
- **Priority**: Medium
- **Complexity**: Medium

**Business Logic**:
- PR cost tracking and calculations
- Budget monitoring for purchase requisitions

**MboSet Operations**:
- Standard collection operations

---

#### 13.2 TMG_PRService
- **Java Files**: 
  - `tmg/app/pr/TMG_PRService.java` (Mbo)
  - `tmg/app/pr/TMG_PRServiceRemote.java` (Remote Interface)
- **Base Class**: `PRService` (extends `Mbo`)
- **Status**: ⬜ Not Started
- **Priority**: Low
- **Complexity**: Simple

**Business Logic**:
- PR service item management
- Service requisition tracking

**Note**: No separate MboSet file found

---

## Module 14: PM (Preventive Maintenance) Management (1 Cron Task)

### Overview
PM work order generation and management.

### MBOs

#### 14.1 TMG_PMWoGenCronTask ⚠️ CRON TASK
- **Java Path**: `tmg/app/pm/TMG_PMWoGenCronTask.java`
- **Type**: Cron Task (Not Convertible)
- **Status**: ⚠️ Remains Java
- **Priority**: High

**Business Logic**:
- Automated PM work order generation
- Scheduled preventive maintenance creation
- Work order frequency management

---

## Module 15: Location Management (2 MBOs)

### Overview
Location operations and user customizations.

### MBOs

#### 15.1 TMG_LocOper
- **Java Files**: 
  - `tmg/app/location/TMG_LocOper.java` (Mbo)
  - `tmg/app/location/TMG_LocOperSet.java` (MboSet)
  - `tmg/app/location/TMG_LocOperRemote.java` (Remote Interface)
  - `tmg/app/location/TMG_LocOperSetRemote.java` (Remote Interface)
- **Base Class**: `Mbo`
- **Status**: ⬜ Not Started
- **Priority**: Low
- **Complexity**: Simple

**Business Logic**:
- Location operations tracking
- Operational data for locations

**MboSet Operations**:
- Standard collection operations

---

#### 15.2 TMG_LocationUserCust
- **Java Files**: 
  - `tmg/app/location/TMG_LocationUserCust.java` (Mbo)
  - `tmg/app/location/TMG_LocationUserCustSet.java` (MboSet)
  - `tmg/app/location/TMG_LocationUserCustRemote.java` (Remote Interface)
  - `tmg/app/location/TMG_LocationUserCustSetRemote.java` (Remote Interface)
- **Base Class**: `Mbo`
- **Status**: ⬜ Not Started
- **Priority**: Low
- **Complexity**: Simple

**Business Logic**:
- Location user customizations
- User-specific location preferences and settings

**MboSet Operations**:
- Standard collection operations

---

## Module 16: Labor Management (1 MBO)

### Overview
Service receipt transaction management for labor.

### MBOs

#### 16.1 TMG_ServRecTrans
- **Java Files**: 
  - `tmg/app/labor/TMG_ServRecTrans.java` (Mbo)
  - `tmg/app/labor/TMG_ServRecTransSet.java` (MboSet)
  - `tmg/app/labor/TMG_ServRecTransRemote.java` (Remote Interface)
  - `tmg/app/labor/TMG_ServRecTransSetRemote.java` (Remote Interface)
- **Base Class**: `Mbo`
- **Status**: ⬜ Not Started
- **Priority**: Medium
- **Complexity**: Medium

**Business Logic**:
- Service receipt transaction tracking
- Labor service receipt management
- Receipt validation and processing

**MboSet Operations**:
- Standard collection operations

---

## Module 17: Financial Management (2 MBOs)

### Overview
GL account components and chart of accounts management.

### MBOs

#### 17.1 TMG_GLComponents
- **Java Files**: 
  - `tmg/app/financial/TMG_GLComponents.java` (Mbo)
  - `tmg/app/financial/TMG_GLComponentsSet.java` (MboSet)
  - `tmg/app/financial/TMG_GLComponentsRemote.java` (Remote Interface)
  - `tmg/app/financial/TMG_GLComponentsSetRemote.java` (Remote Interface)
- **Base Class**: `Mbo`
- **Status**: ⬜ Not Started
- **Priority**: High
- **Complexity**: Medium

**Business Logic**:
- GL account component management
- Account structure definition
- Component validation

**MboSet Operations**:
- Standard collection operations

---

#### 17.2 TMG_Account
- **Java Files**: 
  - `tmg/app/financial/TMG_Account.java` (Mbo)
  - `tmg/app/financial/TMG_AccountSet.java` (MboSet)
  - `tmg/app/financial/TMG_AccountRemote.java` (Remote Interface)
  - `tmg/app/financial/TMG_AccountSetRemote.java` (Remote Interface)
- **Base Class**: `Mbo`
- **Status**: ⬜ Not Started
- **Priority**: High
- **Complexity**: Medium

**Business Logic**:
- Chart of accounts management
- GL account validation
- Account hierarchy management

**MboSet Operations**:
- Standard collection operations

---

## Additional Modules Identified

### Module 18: Common Utilities
- `TMG_AVMCall` - AVM (Account Validation Matrix) integration
- `TMG_CommLog` / `TMG_CommLogSet` - Communication logging
- `TMG_DataPurgeCronTask` - Data purge cron task
- `TMG_ThreadUtils` - Thread utilities

### Module 19: CPR (Customer PR)
- Multiple field validators already cataloged

### Module 20: DPA (Data Processing Application)
- Report and common utilities

### Module 21: Integration Interfaces
- `iface/` - JMS, MIC, OA12, Router, UserExit utilities

### Module 22: Utilities
- `TMG_BIRTAutoCron` - BIRT report automation
- `TMG_BIRTUtility` - BIRT utilities
- `TMG_TMGUtil` - General TMG utilities
- `LoadDrivers` - Database driver loading

---

## Conversion Priority Matrix

### High Priority (Convert First)
1. **TMG_ClassSpec** ✅ - Already converted
2. **TMG_Invoice** - Main invoice processing with CLR transactions (complex)
3. **TMG_MR** - Material requisition with issue logic (complex)
4. **TMG_WPMaterial** - Work plan material with issue logic (complex)
5. **TMG_Ts** - Timesheet management (complex, partial conversion)
6. **TMG_TslineLab** - Labor timesheet lines
7. **TMG_ContLaborAddr** - Contract labor addresses
8. **TMG_Consignxref** - Consignment tracking
9. **TMG_WFPOFromPR** - PO from PR workflow
10. **TMG_FeedBackLog** - Work order feedback (complex)

### Medium Priority
- Job plan extensions (reviews, tests)
- Invoice payment tracking
- Item/inventory status management
- Contract activities
- PO/PR cost tracking
- Work order pre/post reviews
- MR line management

### Low Priority
- Report queue management
- Systems/sourcing codes
- SHF types
- Support/scaffolding tracking

---

## Conversion Statistics (Current)

**Total MBO Groups Identified**: 70+ core MBOs + 40+ Plus module MBOs = 110+ total
**Total Java Files**: 440+ (Mbo, MboSet, Remote, RemoteSet classes)  
**Converted**: 1 (TMG_ClassSpec)  
**In Progress**: 0  
**Not Started**: 109+  
**Non-Convertible Components**: 150+ (Cron Tasks, Status Handlers, Escalation Actions, Workflow Actions, Integration Classes, Utilities)

**By Complexity**:
- Simple: ~30 (27%)
- Medium: ~50 (45%)
- Complex: ~30 (27%)

**By Priority**:
- High: ~17 (15% - Core business logic)
- Medium: ~60 (55% - Supporting functionality)
- Low: ~15 (14% - Edge cases/helpers)
- Plus Module: ~18 (16% - Extension modules)

**By Module Category**:
- Core App Modules (17): 70 MBOs
  * CLR: 6 MBOs + 2 Cron Tasks
  * Contract: 7 MBOs + 2 Status Handlers
  * Inventory: 15 MBOs + 1 Cron Task
  * Invoice: 4 MBOs + 1 Status Handler
  * Job Plan: 5 MBOs
  * Work Order: 4 MBOs + 2 Cron Tasks
  * MR: 2 MBOs + 1 Status Handler
  * PO: 2 MBOs + 1 Cron Task + 4 Virtual MBOs
  * PR: 2 MBOs + 3 Virtual MBOs
  * Financial: 2 MBOs
  * Location: 2 MBOs
  * Labor: 1 MBO
  * Ticket: 3 MBOs + 1 Virtual MBO
  * Signature: 2 MBOs + 1 Status Handler
  * Sets: 1 MBO
  * Owner: 1 MBO
  * PMCR: 1 MBO
  
- Plus Modules (10+): 40+ MBOs
  * Plus Asset: 5 MBOs
  * Plus Inventory: 4 MBOs + Virtual MBOs
  * Plus Item: 7 MBOs + Virtual MBOs
  * Plus PO/PR/RFQ: 15+ MBOs
  * Plus Workorder/PM/Permit/Location: 8+ MBOs
  * Plus V (Visualization): 3 MBOs
  * Plus C (Calibration): 1 MBO
  
- Plus Extension: 6 MBOs (item status, sourcing, systems)
- Reporting: 2 MBOs
- Workflow: 3 MBOs + 18 Workflow Actions
- Asset Catalog: 1 MBO (✅ Converted)

**Non-Convertible Breakdown**:
- Cron Tasks: 15+ (batch processing, scheduled jobs)
- Status Handlers: 10+ (status change management)
- Escalation Actions: 8+ (automated actions)
- Workflow Actions: 18+ (process automation)
- Integration Classes: 100+ (JMS, MIF, Router, UserExit, InProcess, EventFilter)
- Utility Classes: 10+ (common functions, constants)

---

## 📊 Complete Module Summary (62 Modules - 117 Scripts)

### Conversion Statistics by Module

| Module | Scripts | Complexity | Business Area |
|--------|---------|------------|---------------|
| account | 2 | Medium | Financial/GL |
| assoccontinput | 1 | Moderate | Contract/Virtual |
| classspec | 2 | Simple | Asset Catalog |
| consignxref | 1 | Simple | Inventory/Financial |
| contactivity | 3 | Simple | Contract |
| contlaboraddr | 2 | Medium | Contract Labor |
| contlaborotr | 2 | Medium | Contract Labor |
| contlabotraddr | 1 | Simple | Contract Labor |
| createrelinput | 3 | Simple | Contract/Virtual |
| feedbacklog | 2 | Complex | Work Order |
| glcomponents | 2 | Medium-High | Financial/GL |
| groupuser | 1 | Simple | Security |
| incident | 1 | Complex | Ticket/Financial |
| invbalances | 3 | Medium | Inventory |
| invcost | 2 | Medium | Inventory |
| invoice | 2 | Complex | Invoice/CLR |
| invoicecost | 2 | Simple | Invoice |
| invoicepayment | 1 | Simple | Invoice |
| invreserve | 1 | Simple | Inventory |
| invstatus | 2 | Simple | Inventory |
| invtrans | 1 | Simple | Inventory |
| invuseline | 1 | Simple | Inventory |
| itemorgstatus | 2 | Simple | Item |
| itemstatus | 2 | Simple | Item |
| jobpostreview | 2 | Simple | Job Plan |
| jobprereviews | 2 | Simple | Job Plan |
| jobscafinsul | 1 | Simple | Job Plan |
| jobsupport | 1 | Simple | Job Plan |
| jpfunctest | 2 | Simple | Job Plan |
| jsb | 2 | Medium | Job Safety |
| laborview | 3 | Complex | Contract Labor |
| leaseview | 1 | Simple | Contract Lease |
| locationusercust | 2 | Simple | Location |
| locoper | 1 | Simple | Location |
| masterview | 2 | Medium | Contract Master |
| maxuser | 1 | Simple | Security |
| mr | 3 | Complex | Material Requisition |
| mrline | 3 | Medium | Material Requisition |
| owner | 4 | Simple | Location/Owner |
| pluspoterm | 1 | Simple | PO |
| pmcr | 2 | Medium | PM |
| pocost | 1 | Simple | PO |
| postreview | 2 | Simple | Work Order |
| prcost | 1 | Complex | PR |
| prereview | 2 | Simple | Work Order |
| problem | 1 | Complex | Ticket/Financial |
| prservice | 1 | Medium | PR |
| purchview | 1 | Medium | Contract Purchase |
| reportqueue | 1 | Simple | DPA Reports |
| revlog | 2 | Simple | Asset/FEG |
| servrectrans | 1 | Medium | Service Receipt |
| sets | 1 | Simple | Item Sets |
| shftype | 1 | Simple | Inventory |
| sourcingcode | 2 | Simple | Item |
| sr | 2 | Complex | Ticket/Financial |
| systems | 2 | Medium | Asset/System |
| ts | 6 | Complex | Timesheet/CLR |
| tsaddr | 3 | Medium | Timesheet |
| tslineextra | 2 | Medium | Timesheet |
| tslinelab | 5 | Complex | Timesheet |
| tsxtraaddr | 1 | Simple | Timesheet |
| wfinstance | 1 | Simple | Workflow |
| wpmaterial | 2 | Complex | Work Order |
| wpservice | 1 | Simple | Work Order |

**Total Modules**: 62  
**Total Scripts**: 117  
**Average Scripts per Module**: 1.9

### Scripts by Complexity
- **Simple**: 38 modules (67 scripts)
- **Medium**: 15 modules (28 scripts)
- **Complex**: 9 modules (22 scripts)

### Scripts by Business Area
- **Timesheet/CLR**: 19 scripts (5 modules)
- **Contract Management**: 18 scripts (9 modules)
- **Inventory**: 12 scripts (9 modules)
- **Work Order**: 8 scripts (4 modules)
- **Ticket Management**: 4 scripts (3 modules)
- **Financial/GL**: 8 scripts (4 modules)
- **Item Management**: 7 scripts (4 modules)
- **Job Plan**: 10 scripts (5 modules)
- **Other**: 31 scripts (19 modules)

---

## Conversion Guidelines

### Object Launch Points
- **INIT**: For init() methods
- **ADD**: For add() methods
- **SAVE**: For save() methods (use cautiously)
- **DELETE**: For delete() methods

### Attribute Launch Points
- **VALIDATE**: For appValidate() logic on specific fields
- **ACTION**: For field actions and calculations

### Non-Convertible Patterns
- Complex MboSet queries with joins
- Transaction management
- RMI/Remote calls
- Cron tasks (remain as Java)
- UI customizations

---

## Next Steps

1. ✅ Complete TMG_ClassSpec conversion
2. ⬜ Add remaining modules from tmg/app directory (location, labor, owner, person, company, etc.)
3. ⬜ Analyze TMG_Invoice for CLR transaction conversion
4. ⬜ Analyze TMG_MR for issue logic integration
5. ⬜ Analyze TMG_WPMaterial for issue logic and tax handling
6. ⬜ Analyze TMG_Ts for partial conversion opportunities
7. ⬜ Document field validators in CLR module
8. ⬜ Create conversion templates for job plan MBOs
9. ⬜ Assess workflow MBOs for automation script conversion
10. ⬜ Cross-reference with PWC assessment for completeness

---

## References

- **PWC Assessment**: `Knowledge-base/TMG_MAS_Decustomization_Summary_Sheet.md`
- **Conversion Patterns**: `Knowledge-base/maximo_script_patterns_reference.md`
- **Field Validators**: `automation-scripts/field_validators/FIELD_VALIDATORS.md`
- **Naming Conventions**: `Knowledge-base/NAMING_CONVENTIONS.md`

---

**Document Status**: Consolidated - Each MBO entry now combines Mbo, MboSet, Remote, and RemoteSet files  
**Conversion Note**: All 4 Java files (Mbo, MboSet, *Remote, *SetRemote) convert to a single set of automation scripts  
**Last Updated**: 2025-12-09 - Added complete module summary with 62 modules and 117 scripts
