# TMG_ReceiptInput

## Overview
**Module**: TMG_ReceiptInput  
**Type**: Virtual MBO (Non-persistent)  
**Package**: tmg.app.po.virtual  
**Extends**: ReceiptInput  

## Description
Empty template class that extends the base Maximo ReceiptInput virtual MBO with no custom logic or methods. All functionality is inherited from the parent class.

## Java File Analysis
- **File**: `TMGMaximo\businessobjects\tmg\app\po\virtual\TMG_ReceiptInput.java`
- **Lines of Code**: 37
- **Custom Methods**: None
- **Constructor Only**: Yes

## History
- **20090715** - AK - Created
- **20090715** - AK - Updated with fix for TR008244
- **20160714** - SK - PPM 31190: Remove "From Bin" validation on shipment receiving lines

## Conversion Decision
**No Python automation scripts needed** - This is an empty template class with only a constructor. All logic is inherited from the base Maximo ReceiptInput class.

## Notes
- Used for virtual/non-persistent receipt input operations
- TR008244 and PPM 31190 fixes were likely implemented in base class
- No custom business logic to convert to automation scripts
