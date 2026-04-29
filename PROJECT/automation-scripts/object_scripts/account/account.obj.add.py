# ============================================================================
# Script: account.obj.add.py
# Object: CHARTOFACCOUNTS
# Launch Point: Object (SAVE - add only)
# 
# Description:
# Initialize ACTIVE flag to false on new account creation
#
# Converted From:
# Java Class: tmg.app.financial.TMG_Account.java
# Method: add(), initActiveonAdd()
#
# PWC Review:
# - Convert to AutoScript: Completed
# - Complexity: Simple
# - Status: Converted to Python automation script
# - Business Area: Financial
#
# Launch Point Configuration:
# ---------------------------
# Launch Point Name: CHARTOFACCOUNTS_OBJ_ADD
# Launch Point Type: OBJECT
# Active: Yes
# 
# Object Launch Point Settings:
#   Object: CHARTOFACCOUNTS
#   Save - Add: Yes
#   Save - Update: No
#   Save - Delete: No
#   After Save: Yes
#
# Script Settings:
#   Script Name: CHARTOFACCOUNTS.OBJ.ADD
#   Language: python
#   Log Level: DEBUG
#
# History:
# Date       Developer  Description
# ---------- ---------- ---------------------------------------------------
# 2025-12-01 Auto       Converted from Java to Python automation script
#                       TR15263: Initialize ACTIVE flag on add
# ============================================================================

from psdi.mbo import MboConstants
from psdi.util.logging import MXLoggerFactory

logger = MXLoggerFactory.getLogger("maximo.application.CHARTOFACCOUNTS")
className = "account.obj.add"

# Initialize account on add.
#
# Business Rules (TR15263):
# - Set ACTIVE flag to false on new account creation
# - Active status will be determined by start/end dates on appValidate
#
# TR References:
# - TR15263: Fixed ACTIVE flag initialization

logger.debug(className + ": Adding new account")

try:
    if mbo.toBeAdded():
        # Initialize ACTIVE to false - will be calculated based on dates
        mbo.setValue("ACTIVE", False, MboConstants.NOVALIDATION)
        logger.debug(className + ": Initialized ACTIVE flag to false")

except Exception as e:
    logger.error(className + ": Error adding account - " + str(e))
    raise


scriptConfig = {
    "autoscript": "CHARTOFACCOUNTS.OBJ.ADD",
    "description": "Initialize ACTIVE flag to false on account creation (TR15263)",
    "version": "1.0.0",
    "active": True,
    "logLevel": "DEBUG",
    "scriptLaunchPoints": [
        {
            "launchPointName": "CHARTOFACCOUNTS_OBJ_ADD",
            "launchPointType": "OBJECT",
            "active": True,
            "description": "Set ACTIVE=false on new accounts",
            "objectName": "CHARTOFACCOUNTS",
            "save": True,
            "add": True,
            "update": False,
            "delete": False,
            "afterSave": True
        }
    ]
}
