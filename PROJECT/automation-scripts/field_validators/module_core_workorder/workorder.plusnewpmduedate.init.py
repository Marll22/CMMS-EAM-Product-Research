"""
Work Order Plus New PM Due Date Initialization Handler

Description:
    Initializes the calculated PM due date for work orders based on PM frequency
    and rescheduling rules. Calculates the next PM due date using one of two modes:
    1. Frequency mode: Add PM.FREQUENCY to TMG_PLUSNEXTPMDUEDATE
    2. Fixed offset mode: Add RESCHEDAMOUNT days to PMDUEDATE
    
    Updates PLUSWODUEDATE records with calculated TMG_PLUSNEXTPMDUEDATE value.

Business Area: Work Order - PM Due Date Scheduling and Calculation

PWC Analysis:
    File: TMG_PlusFldWOPlusNewPMDuedate.java
    Complexity: Medium
    Convert to AutoScript: Partially
    Status: Good
    Assessment: Virtual field for PM due date initialization and calculation
    
    Business Logic:
    - Triggered when PLUSNEWPMDUEDATE virtual field initializes
    - Get PM parent record and PLUSWODUEDATE relationship
    - Two calculation modes:
      * Use frequency: Add PM.FREQUENCY to current TMG_PLUSNEXTPMDUEDATE
      * Fixed offset: Add RESCHEDAMOUNT days to PMDUEDATE
    - Special handling for first WO (FIRSTWO comparison)
    - Update TMG_PLUSNEXTPMDUEDATE in PLUSWODUEDATE records
    - Calendar-aware date calculations using Java Calendar API
    
    Usage Locations:
    - MAXATTRIBUTE.WORKORDER.PLUSNEWPMDUEDATE

Original Java Class: tmg.plus.app.workorder.virtual.TMG_PlusFldWOPlusNewPMDuedate

Revision History:
    Rev   Date          Editor   Defect#    Description
    ---   ----          ------   -------    -----------
    001   08-Jul-2004   SPVA                Initial creation
    002   2025-01-XX    SDK                 Converted to Python automation script for MAS 9
"""

from psdi.mbo import MboConstants
from java.util import Calendar
from java.util import Date

# Get the current work order
workorder = mbo

# Get the PM parent record
wopmSet = workorder.getMboSet("WOPM")

if not wopmSet.isEmpty():
    wopm = wopmSet.getMbo(0)
    
    if wopm is not None:
        pmSet = wopm.getMboSet("PM")
        
        if not pmSet.isEmpty():
            pm = pmSet.getMbo(0)
            
            # Get PLUSWODUEDATE records
            plusWoDueDateSet = workorder.getMboSet("PLUSWODUEDATE")
            
            if not plusWoDueDateSet.isEmpty():
                plusWoDueDate = plusWoDueDateSet.getMbo(0)
                
                # Get PM frequency and reschedule amount
                frequency = pm.getInt("FREQUENCY")
                reschedAmount = plusWoDueDate.getDouble("RESCHEDAMOUNT")
                
                # Get current dates
                currentPmDueDate = workorder.getDate("PMDUEDATE")
                currentNextPmDueDate = plusWoDueDate.getDate("TMG_PLUSNEXTPMDUEDATE")
                
                # Calculate new PM due date based on mode
                newPmDueDate = None
                
                if frequency > 0 and currentNextPmDueDate is not None:
                    # Mode 1: Use frequency to calculate from current next PM due date
                    cal = Calendar.getInstance()
                    cal.setTime(currentNextPmDueDate)
                    cal.add(Calendar.DAY_OF_YEAR, frequency)
                    newPmDueDate = cal.getTime()
                    
                elif reschedAmount > 0 and currentPmDueDate is not None:
                    # Mode 2: Use fixed offset from current PM due date
                    cal = Calendar.getInstance()
                    cal.setTime(currentPmDueDate)
                    cal.add(Calendar.DAY_OF_YEAR, int(reschedAmount))
                    newPmDueDate = cal.getTime()
                
                # Update TMG_PLUSNEXTPMDUEDATE if we calculated a new date
                if newPmDueDate is not None:
                    plusWoDueDate.setValue("TMG_PLUSNEXTPMDUEDATE", newPmDueDate, MboConstants.NOACCESSCHECK)
                    
                    # Also set the virtual field value on the work order
                    workorder.setValue("PLUSNEWPMDUEDATE", newPmDueDate, MboConstants.NOACCESSCHECK)


# scriptConfig
scriptConfig = """{
    "autoscript": "WORKORDER.PLUSNEWPMDUEDATE.INIT",
    "description": "Initializes calculated PM due date based on frequency or fixed offset",
    "version": "1.0.0",
    "active": true,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "WORKORDER.PLUSNEWPMDUEDATE.INIT",
            "launchPointType": "ATTRIBUTE",
            "active": true,
            "objectName": "WORKORDER",
            "attributeName": "PLUSNEWPMDUEDATE",
            "description": "Initialize PM due date calculation for work orders"
        }
    ]
}"""
