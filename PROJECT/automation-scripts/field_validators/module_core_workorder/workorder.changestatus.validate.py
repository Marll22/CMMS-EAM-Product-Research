"""
Work Order Change Status Validation Handler

Description:
    Validates work order status changes to ensure proper sequencing with PM scheduling.
    When changing status to INPRG, WKCOMP, FNACCEPT, or COMP:
    - Checks if WO has a PM parent
    - Compares WO due date against earliest scheduled WO from PM
    - Prompts user for confirmation if WO is being completed out of sequence
    - User options: Yes (proceed), No (revert), Cancel (abort)

Business Area: Work Order - Status Change Validation and PM Scheduling

PWC Analysis:
    File: TMG_FldWOChangeStatus.java
    Complexity: Medium
    Convert to AutoScript: Yes
    Status: Good
    Assessment: Virtual field validator for status change validation with PM scheduling
    
    Business Logic:
    - Triggered when WOCHANGESTATUS.STATUS changes
    - Status triggers: INPRG, WKCOMP, FNACCEPT, COMP
    - Check if WO has PM parent (WOPM relationship)
    - Get earliest scheduled WO from PM.PLUS_PM_WO_EARLIEST_DUE_DATE
    - Compare PMDUEDATE: if current WO > earliest scheduled WO, prompt user
    - User confirmation dialog with 3 options:
      * Yes (1): Accept new status
      * No (2): Revert to old status
      * Cancel (3): Throw exception to abort
    
    Usage Locations:
    - MAXATTRIBUTE.WOCHANGESTATUS.STATUS

Original Java Class: tmg.app.workorder.virtual.TMG_FldWOChangeStatus

Revision History:
    Rev   Date          Editor   Defect#    Description
    ---   ----          ------   -------    -----------
    001   19-Sep-2005   SPVA                Initial creation
    002   2025-01-XX    SDK                 Converted to Python automation script for MAS 9
"""

from psdi.mbo import MboConstants
from psdi.util import MXApplicationException
from java.util import Date

# Get the current mbo (WOCHANGESTATUS) and the parent work order
workorder = mbo.getOwner()
newStatus = mbo.getString("STATUS")

# Only validate specific status changes
if newStatus in ["INPRG", "WKCOMP", "FNACCEPT", "COMP"]:
    # Check if this WO has a PM parent
    wopmSet = workorder.getMboSet("WOPM")
    
    if not wopmSet.isEmpty():
        # Get the PM record
        wopm = wopmSet.getMbo(0)
        
        if wopm is not None:
            # Get the PM parent record
            pm = wopm.getMboSet("PM").getMbo(0)
            
            if pm is not None:
                # Get the earliest due date WO from the PM
                earliestDueDateWOSet = pm.getMboSet("PLUS_PM_WO_EARLIEST_DUE_DATE")
                
                if not earliestDueDateWOSet.isEmpty():
                    earliestDueDateWO = earliestDueDateWOSet.getMbo(0)
                    earliestDueDate = earliestDueDateWO.getDate("PMDUEDATE")
                    currentDueDate = workorder.getDate("PMDUEDATE")
                    
                    # Check if current WO due date is after earliest scheduled WO
                    if earliestDueDate is not None and currentDueDate is not None:
                        if currentDueDate.after(earliestDueDate):
                            # Build confirmation message
                            earliestWonum = earliestDueDateWO.getString("WONUM")
                            currentWonum = workorder.getString("WONUM")
                            
                            msgGroup = "workorder"
                            msgKey = "ScWopmChangeStatusWarning"
                            params = [currentWonum, earliestWonum]
                            
                            # Prompt user for confirmation
                            # Expected message: "Work Order {0} is being completed before Work Order {1}. Do you want to continue?"
                            userChoice = mbo.getUserInfo().getInt("WOCHANGESTATUSCONFIRM")
                            
                            if userChoice == 1:
                                # User selected Yes - continue with status change
                                pass
                            elif userChoice == 2:
                                # User selected No - revert to old status
                                oldStatus = mbo.getString("STATUS")
                                mbo.setValue("STATUS", oldStatus, MboConstants.NOACCESSCHECK)
                            else:
                                # User selected Cancel or closed dialog - throw exception
                                raise MXApplicationException(msgGroup, msgKey, params)


# scriptConfig
scriptConfig = """{
    "autoscript": "WORKORDER.CHANGESTATUS.VALIDATE",
    "description": "Validates WO status changes against PM scheduling sequence",
    "version": "1.0.0",
    "active": true,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "WOCHANGESTATUS.STATUS.VALIDATE",
            "launchPointType": "ATTRIBUTE",
            "active": true,
            "objectName": "WOCHANGESTATUS",
            "attributeName": "STATUS",
            "description": "Validate status changes for PM scheduling sequence"
        }
    ]
}"""
