################################################################################
# Script: leaseview.obj.add.py
# Launch Point Type: OBJECT
#
# Launch Point: LEASEVIEW.OBJ.ADD
# Object: LEASEVIEW
#
# Author: Converted from Java TMG_LeaseView.add()
#
# Revision:
# Date        User                        Comment
# ----------  --------------------------  ---------------------------------------
# 2025-12-08  Automation                  Converted from TMG_LeaseView.java
#                                         Initial creation
#
# PWC Review:
# - Convert to AutoScript: Yes
# - Complexity: Simple
# - Status: Converted to Python automation script
# - Business Area: Contract - Lease
#
################################################################################
#
# DESCRIPTION:
#   Set PO required flag to true when adding new lease contract records
#
# BUSINESS REQUIREMENTS:
#   - Enforce PO requirement for all lease contracts
#
# CONVERTED FROM: tmg.app.contract.lease.TMG_LeaseView.add()
#   Original: TMG_LeaseView.java
#
################################################################################

from psdi.mbo import MboConstants

# Set porequired flag to true for new lease contracts
mbo.setValue("porequired", True, 
    MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION)


scriptConfig = {
    "autoscript": "LEASEVIEW.OBJ.ADD",
    "description": "Set PO required flag for new lease contracts",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "LEASEVIEW_OBJ_ADD",
            "launchPointType": "OBJECT",
            "objectName": "LEASEVIEW",
            "active": True,
            "description": "Set porequired=true on add",
            "save": True,
            "add": True,
            "update": False,
            "delete": False,
            "afterSave": True
        }
    ]
}
