# ============================================================================
# Script: account.obj.appvalidate.py
# Object: CHARTOFACCOUNTS
# Launch Point: Object (SAVE - beforeSave validation)
# 
# Description:
# Set ACTIVE flag and dates based on TMG_STARTDATE and TMG_ENDDATE
#
# Converted From:
# Java Class: tmg.app.financial.TMG_Account.java
# Method: appValidate(), changeActiveforCOA()
#
# PWC Review:
# - Convert to AutoScript: Completed
# - Complexity: Medium
# - Status: Converted to Python automation script
# - Business Area: Financial
#
# Launch Point Configuration:
# ---------------------------
# Launch Point Name: CHARTOFACCOUNTS_OBJ_APPVALIDATE
# Launch Point Type: OBJECT
# Active: Yes
# 
# Object Launch Point Settings:
#   Object: CHARTOFACCOUNTS
#   Save - Add: Yes
#   Save - Update: Yes
#   Save - Delete: No
#   Before Save: Yes
#
# Script Settings:
#   Script Name: CHARTOFACCOUNTS.OBJ.APPVALIDATE
#   Language: python
#   Log Level: DEBUG
#
# History:
# Date       Developer  Description
# ---------- ---------- ---------------------------------------------------
# 2025-12-01 Auto       Converted from Java to Python automation script
#                       TR15263: ACTIVE flag calculation based on dates
# ============================================================================

from psdi.util.logging import MXLoggerFactory
from psdi.server import MXServer
from java.util import Date

logger = MXLoggerFactory.getLogger("maximo.application.CHARTOFACCOUNTS")
className = "account.obj.appvalidate"


def change_active_for_coa():
    # Set ACTIVE flag and dates based on TMG_STARTDATE and TMG_ENDDATE.
    #
    # Business Rules (TR15263):
    # - If no start date: set activedate to 01/01/1981
    # - If start date exists: copy to activedate
    # - Copy TMG_ENDDATE to expiredate
    # - If enddate is today: add 1 day to expiredate
    # - Calculate ACTIVE flag based on current date vs start/end dates:
    #   * No dates: ACTIVE = false
    #   * Only start: ACTIVE = true if today >= start
    #   * Only end: ACTIVE = true if today < end
    #   * Both dates: ACTIVE = true if today between start and end
    #
    # Date Logic:
    # - startdate null, enddate null → INACTIVE
    # - startdate null, enddate set → ACTIVE if sysDate < enddate
    # - startdate set, enddate null → ACTIVE if sysDate >= startdate
    # - both set → ACTIVE if startdate <= sysDate < enddate
    #
    # TR References:
    # - TR15263: Fixed ACTIVE flag calculation
    
    logger.debug(className + ": Validating account active status")
    
    try:
        sys_date = MXServer.getMXServer().getDate()
        start_date = mbo.getDate("TMG_STARTDATE")
        end_date = mbo.getDate("TMG_ENDDATE")
        
        # Set activedate
        if start_date is None:
            mbo.setValue("activedate", "01/01/1981", "NOACCESSCHECK|NOVALIDATION_AND_NOACTION")
        else:
            mbo.setValue("activedate", start_date, "NOACCESSCHECK|NOVALIDATION_AND_NOACTION")
        
        # Set expiredate
        mbo.setValue("expiredate", end_date, "NOACCESSCHECK|NOVALIDATION_AND_NOACTION")
        
        # Special handling if enddate is today - add 1 day
        if end_date is not None:
            end_date_plus_1 = Date(end_date.getTime())
            end_date_plus_1.setDate(end_date_plus_1.getDate() + 1)
            
            if not sys_date.before(end_date) and sys_date.before(end_date_plus_1):
                mbo.setValue("expiredate", end_date_plus_1, "NOACCESSCHECK|NOVALIDATION_AND_NOACTION")
        
        # Calculate ACTIVE flag if dates were added or modified
        if (mbo.toBeAdded() or 
            mbo.getMboValue("TMG_STARTDATE").isModified() or 
            mbo.getMboValue("TMG_ENDDATE").isModified()):
            
            # No end date, has start date
            if end_date is None and start_date is not None:
                if sys_date.before(start_date):
                    mbo.inActivateGLAccount()
                    logger.debug(className + ": INACTIVE - current date before start date")
                else:
                    mbo.activateGLAccount()
                    logger.debug(className + ": ACTIVE - current date >= start date")
            
            # No start date, has end date
            elif start_date is None and end_date is not None:
                if sys_date.before(end_date):
                    mbo.activateGLAccount()
                    logger.debug(className + ": ACTIVE - current date before end date")
                else:
                    mbo.inActivateGLAccount()
                    logger.debug(className + ": INACTIVE - current date >= end date")
            
            # No dates at all
            elif start_date is None and end_date is None:
                mbo.inActivateGLAccount()
                logger.debug(className + ": INACTIVE - no start or end date")
            
            # Both dates exist
            elif start_date is not None and end_date is not None:
                # Create copy of end_date for comparison (add 1 day)
                end_date_compare = Date(end_date.getTime())
                end_date_compare.setDate(end_date_compare.getDate() + 1)
                
                if sys_date.after(start_date) and sys_date.before(end_date_compare):
                    mbo.activateGLAccount()
                    logger.debug(className + ": ACTIVE - current date between start and end")
                else:
                    mbo.inActivateGLAccount()
                    logger.debug(className + ": INACTIVE - current date outside start/end range")
    
    except Exception as e:
        logger.error(className + ": Error validating account active status", e)
        raise


try:
    change_active_for_coa()
except Exception as e:
    logger.error(className + ": Error in appValidate script", e)
    raise


scriptConfig = {
    "autoscript": "CHARTOFACCOUNTS.OBJ.APPVALIDATE",
    "description": "Calculate ACTIVE flag based on TMG_STARTDATE and TMG_ENDDATE (TR15263)",
    "version": "1.0.0",
    "active": True,
    "logLevel": "DEBUG",
    "scriptLaunchPoints": [
        {
            "launchPointName": "CHARTOFACCOUNTS_OBJ_APPVALIDATE",
            "launchPointType": "OBJECT",
            "active": True,
            "description": "Set ACTIVE flag and dates based on current date vs start/end dates",
            "objectName": "CHARTOFACCOUNTS",
            "save": True,
            "add": True,
            "update": True,
            "delete": False,
            "beforeSave": True
        }
    ]
}
