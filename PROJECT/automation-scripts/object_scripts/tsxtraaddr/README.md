# TMG_TsXtraAddr Module

## Overview
This module provides duplication control for TMG_TSXTRAADDR (Timesheet Extra Address) objects, preventing the copy of timesheet numbers during record duplication.

## Scripts Created
1. `tsxtraaddr.obj.duplicate.py` - Duplicate event handler

## Launch Points

### OBJECT Launch Points
- **TMG_TSXTRAADDR_OBJ_DUPLICATE** (Object - Duplicate)
  - Prevents TMG_TSNUM field from being copied during duplicate operations

## Key Functionality
- **skipCopyField Override**: Excludes TMG_TSNUM field during duplication
- **Timesheet Number Protection**: Ensures new records get unique timesheet numbers

## Business Logic

### Duplicate Control (CC5266303-1)
When duplicating a timesheet extra address record:
1. Check each field being copied
2. Skip TMG_TSNUM field to prevent duplicate timesheet numbers
3. Allow all other fields to be copied normally

**Why Skip TMG_TSNUM?**
- Timesheet numbers must be unique
- New records should generate their own timesheet numbers
- Prevents data integrity issues

## PWC Review
- **Convert to AutoScript**: Completed
- **Complexity**: Simple
- **Status**: Converted to Python automation script
- **Business Area**: CLR/Timesheet/Financial

## Notes
- Very simple implementation - single field skip logic
- Part of duplicate() framework functionality
- CC5266303-1: Implement duplicate functionality for timesheet addresses
