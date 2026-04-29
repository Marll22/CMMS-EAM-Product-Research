# TMG_PlusReorder - Plus Reorder Management

## Overview
**Object**: TMG_PLUSREORDER  
**Table**: REORDERPAD  
**Base Class**: PlusReorder (psdi.plus.app.inventory)  
**Module**: Inventory / Reorder Management  
**LOC**: 2,062 lines  

## Conversion Analysis

### Lifecycle Method Review
Analysis of TMG_PlusReorder.java (2,062 lines) reveals:

**All lifecycle methods contain NO custom implementation:**
- `init()` - Empty (only calls super.init())
- `add()` - Empty (only calls super.add())
- `modify()` - Empty (only calls super.modify())
- `save()` - Empty (only calls super.save())
- `delete(long)` - Empty (only calls super.delete())
- `canDelete()` - Empty (only calls super.canDelete())
- `appValidate()` - Empty (only calls super.appValidate())
- `undelete()` - Empty (only calls super.undelete())

All methods contain only template comments:
```java
// put your custimization code after this
```

### Class Composition
The 2,062 lines consist of:

1. **State Variables (Boolean Flags)**
   - `calledFromCron` - Indicates cron-initiated reorder
   - `groupBySourcingCode` - Group reorders by sourcing code
   - `groupByAnalyst` - Group by analyst assignment
   - `groupByAutobuy` - Group by autobuy flag
   - `groupByContractLineExpirationDate` - Group by contract expiration
   - `groupByWorkOrder` - Group by work order
   - `fromDirectIssue` - Indicates direct issue context
   - `ifUpdateQty` - Quantity update flag
   - `ifSameOrderUnitContract` - Same order unit flag
   - `globalcheapestLine` - Reference to cheapest contract line
   - `refContractLine` - Reference contract line

2. **Getter/Setter Methods** (~30 methods)
   - Simple accessor methods for all boolean flags
   - No business logic in getters/setters

3. **Complex Business Logic Methods** (~40+ custom methods)
   - Contract pricing calculations
   - Vendor selection algorithms
   - Reorder quantity calculations
   - Purchase requisition (PR) creation logic
   - Purchase order (PO) creation logic
   - Material planning computations
   - These are **helper methods** called programmatically by other services/classes
   - **Not triggered by Maximo lifecycle events**

### PWC Review Assessment
- **Convert to AutoScript**: N/A - No lifecycle customizations
- **Complexity**: High (2,062 lines of business logic)
- **Status**: No conversion needed
- **Business Area**: Inventory Reorder Management

## Conversion Decision

### No Automation Scripts Required
**Reason**: TMG_PlusReorder contains no custom logic in Maximo lifecycle methods (init, add, save, delete, validate). All customization exists as:
- **Private helper methods** for reorder algorithm calculations
- **Programmatic methods** called by external services/classes
- **State management** via getters/setters

These methods are:
- Not triggered by object lifecycle events
- Not suitable for Object Launch Points
- Already functional as Java business logic
- Would require complete re-architecture if converted to Python

### Recommendation
**Keep TMG_PlusReorder as Java MBO** because:
1. No lifecycle event customizations exist
2. Complex algorithm logic (2,000+ lines) better suited for Java
3. Performance-critical reorder calculations
4. Extensive use of Java-specific data structures (TreeMap, ArrayList)
5. Deep integration with Maximo reorder services

## Business Rules
Based on class structure and comments:

### Reorder Algorithm Extensions (IN-D04)
- Enhanced reorder point calculations
- Contract-aware vendor selection
- Price optimization using cheapest contract line
- Multi-level grouping for PR/PO consolidation

### Grouping Options
1. **By Sourcing Code**: Consolidate items with same sourcing codes
2. **By Analyst**: Group by buyer/analyst assignment
3. **By Autobuy**: Separate autobuy vs manual approval items
4. **By Contract Expiration**: Group by contract line expiration dates
5. **By Work Order**: Associate reorders with specific work orders

### Vendor Selection
- Find global cheapest contract line across all vendors
- Respect contract release sequence
- Handle same order unit requirements
- Support direct issue scenarios

## Historical Context

### Major Revisions
- **20080722** - Created (SSANGWAN)
- **20080821** - IN-D04 Reorder Algorithm extension (MNA)
- **Multiple TR fixes** - TR005199, TR005157, TR005461, TR005488, TR007402, TR012460, TR013345, etc.
- **20091109** - TR12460 fix (VIN)
- **20100402** - TR16958 - MboSetRemote close() improvements (CMM)
- **20100409** - TR17396 - String optimization with StringBuffer (CMM)
- **20120530** - Reorder MFG Part Number selection fix (RKG)
- **20120930** - Exclude superseded MFG part numbers (VJB)
- **20200821** - TMG-108194 fix (KK)
- **20210902** - TMG-208295 fix (KK)
- **20250418** - B-90353 fix (KK)
- **20250618** - MX-680 fix (KK)

### Known Issues Addressed
- Memory leaks via unclosed MboSetRemote objects
- String concatenation performance issues
- Manufacturer part number supersession handling
- Contract release sequencing
- Null pointer exceptions in various scenarios

## Dependencies

### Parent Classes
- `PlusReorder` (psdi.plus.app.inventory)

### Related Objects
- `INVENTORY` - Inventory records
- `INVVENDOR` - Inventory vendor relationships
- `CONTRACT` - Purchasing contracts
- `CONTRACTLINE` - Contract line items
- `PR` / `PRLINE` - Purchase requisitions
- `PO` / `POLINE` - Purchase orders
- `LOCATIONS` - Storeroom locations

### Services Used
- `ContractService` - Contract management
- `InventoryService` - Inventory operations
- `CurrencyService` - Currency conversions
- `DefaultOrderPrice` - Price calculations

## Testing Considerations

Since no automation scripts exist, testing focuses on:
1. Verify existing Java business logic continues to function
2. No regression in reorder algorithm calculations
3. Contract vendor selection accuracy
4. PR/PO creation with proper grouping
5. Performance of complex reorder runs

## Notes

- **Total Scripts Created**: 0 (No lifecycle customizations found)
- **Reason**: All lifecycle methods are empty template stubs
- **Business Logic**: Remains in Java as complex helper methods
- **Status**: Analysis complete - No conversion required

---
**Analysis Date**: December 10, 2025  
**Analyzed By**: Automation Agent  
**Conversion Status**: Not Applicable - No lifecycle customizations present
