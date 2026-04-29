################################################################################
#
#  SCRIPT:  pmcr.obj.duplicate.py
#
#  DESCRIPTION:  Duplicate override for TMG_Pmcr MBO
#                Sets status to 'NEW' when duplicating PM change request records
#
#  PWC Review:
#  - Convert to AutoScript: Yes
#  - Complexity: Simple
#  - Status: Converted to Python automation script
#  - Business Area: PM/Change Management
#  - Conversion Date: 2025-12-08 (Batch 10)
#  - Conversion Notes: Override duplicate() to reset status
#
#  REVISION HISTORY:
#  - 2025-12-08: Initial Python conversion from TMG_Pmcr.java
#  - Java History:
#    * 20091118 PP: Initial, to fix TR013019
#    * Fixed defect 013019 - Reset status to NEW on duplicate
#
#  BUSINESS REQUIREMENTS:
#  - When duplicating a PM change request, always set status to 'NEW'
#  - Ensures duplicated records start in initial workflow state
#  - Only set status if TMG_PMCRSTATUS field is not null
#
#  TR REFERENCES: TR013019
#
################################################################################

from psdi.mbo import MboConstants
from psdi.util import MXException
from java.rmi import RemoteException

try:
    # Copy the current MBO to create duplicate
    newMbo = mbo.copy()
    
    # Reset status to NEW if field is not null
    if not newMbo.isNull("TMG_PMCRSTATUS"):
        newMbo.setValue("TMG_PMCRSTATUS", "NEW", 
            MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION)
    
except MXException as mxe:
    # Log and re-raise to mark script as failed
    print("Error duplicating PMCR record: " + str(mxe))
    raise
except RemoteException as re:
    print("Remote exception in PMCR duplicate: " + str(re))
    raise
except Exception as e:
    print("Unexpected error in PMCR duplicate: " + str(e))
    raise


################################################################################
# scriptConfig - Automation Script Configuration
################################################################################

scriptConfig = {
    "autoscript": "PMCR.OBJ.DUPLICATE",
    "description": "Set status to NEW when duplicating PM change request",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [{
        "launchPointName": "PMCR_OBJ_DUPLICATE",
        "launchPointType": "ACTION",
        "objectName": "TMG_PMCR",
        "action": "DUPLICATE",
        "active": True,
        "description": "Override duplicate to reset status"
    }]
}

################################################################################
# CONVERSION NOTES:
#
# 1. Duplicate Pattern:
#    - Java: Override duplicate() method, call copy(), modify, return
#    - Python: ACTION launch point for DUPLICATE action
#    - Use mbo.copy() to create duplicate record
#
# 2. Status Reset:
#    - Java: setValue("TMG_PMCRSTATUS", "NEW", 3L)
#    - Python: NOACCESSCHECK | NOVALIDATION (flags 1 and 2)
#    - Always check if field is not null before setting
#
# 3. Return Value:
#    - Java: return newWORemote
#    - Python: Automation scripts don't return values in same way
#    - The copy() method handles the creation and return
#
# 4. TR013019 Fix:
#    - Original defect: Status not properly reset on duplicate
#    - Solution: Explicitly set status to NEW after copy
#    - Ensures workflow starts from beginning for duplicated records
#
################################################################################
