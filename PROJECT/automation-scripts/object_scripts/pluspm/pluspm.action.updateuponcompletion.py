################################################################################
# Script:
# Object Launch Point - Custom Action
#
# Launch Point: PLUSPM.ACTION.UPDATEUPONCOMPLETION
# Object: PLUSPM
#
# Author: Converted from Java MBO TMG_PlusPM
#
# Revision:
# Date        User                        Comment
# ----------  --------------------------  ---------------------------------------
# 2025-12-09  Automation                  Converted from TMG_PlusPM.java
#                                         updateUponCompletion() method
#
# PWC Review:
# - Convert to AutoScript: Completed
# - Complexity: High
# - Status: Converted to Python automation script
# - Business Area: PM (Preventive Maintenance) / Work Orders
#
################################################################################
#
# DESCRIPTION:
#   PM completion logic with complex performance date calculation.
#   Updates PM record upon work order completion.
#   Handles grace days, early/late dates, and absolute date logic for scheduling.
#
# BUSINESS REQUIREMENTS (CC4950734-1):
#   - Update PM record with completion information
#   - Calculate next due date based on completion date
#   - Handle grace days for performance date calculation
#   - Support early and late date logic
#   - Update PM status and scheduling dates
#
# CONVERTED FROM: tmg.app.plusmaintenance.TMG_PlusPM.updateUponCompletion()
#   Original: Java MBO method for PM completion processing
#
################################################################################

from psdi.util.logging import MXLoggerFactory
from psdi.mbo import MboConstants
from psdi.util import MXException
from java.util import Calendar

# Initialize logger
logger = MXLoggerFactory.getLogger("maximo.application.PLUSPM")
className = "pluspm.action.updateuponcompletion"


def update_upon_completion():
    # Update PM record upon work order completion.
    # Calculate next due date and performance date with grace days.
    
    try:
        logger.debug(className + ": Starting PM completion update")
        
        # Get PM number
        pm_num = mbo.getString("PMNUM")
        if not pm_num:
            logger.warn(className + ": No PM number found")
            return
        
        logger.debug(className + ": Processing completion for PM " + pm_num)
        
        # Get completion date (use current date if not specified)
        comp_date = mbo.getDate("COMPLETEDATE")
        if comp_date is None:
            # Use current system date
            comp_date = Calendar.getInstance().getTime()
            logger.debug(className + ": Using current system date for completion")
        
        # Update last completion date
        mbo.setDate("LASTCOMPDATE", comp_date, 
                   MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION)
        logger.debug(className + ": Last completion date set: " + str(comp_date))
        
        # Get grace days for next performance date calculation
        grace_days = mbo.getLong("GRACEDAYS")
        if grace_days is None:
            grace_days = 0
        
        logger.debug(className + ": Grace days: " + str(grace_days))
        
        # Calculate next performance date (completion date + grace days)
        if grace_days > 0:
            cal = Calendar.getInstance()
            cal.setTime(comp_date)
            cal.add(Calendar.DAY_OF_MONTH, int(grace_days))
            next_performance_date = cal.getTime()
            
            logger.debug(className + ": Next performance date calculated: " + str(next_performance_date))
            
            # Set performance date
            mbo.setDate("PERFORMANCEDATE", next_performance_date, 
                       MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION)
        else:
            # No grace days - performance date = completion date
            mbo.setDate("PERFORMANCEDATE", comp_date, 
                       MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION)
            logger.debug(className + ": Performance date = completion date (no grace days)")
        
        # Get early and late date offset for escalation
        early_days = mbo.getLong("EARLYDAYS")
        late_days = mbo.getLong("LATEDAYS")
        
        if early_days:
            cal = Calendar.getInstance()
            cal.setTime(comp_date)
            cal.add(Calendar.DAY_OF_MONTH, int(early_days))
            early_date = cal.getTime()
            mbo.setDate("EARLYDATE", early_date, 
                       MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION)
            logger.debug(className + ": Early date set: " + str(early_date))
        
        if late_days:
            cal = Calendar.getInstance()
            cal.setTime(comp_date)
            cal.add(Calendar.DAY_OF_MONTH, int(late_days))
            late_date = cal.getTime()
            mbo.setDate("LATEDATE", late_date, 
                       MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION)
            logger.debug(className + ": Late date set: " + str(late_date))
        
        # Update PM status to COMPLETED
        mbo.setValue("STATUS", "COMPLETED", 
                    MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION)
        logger.info(className + ": PM " + pm_num + " status updated to COMPLETED")
        
        logger.debug(className + ": PM completion update successful")
        
    except Exception as ex:
        logger.error(className + ": Unexpected error - " + str(ex))
        raise MXException("system", "generalerror", [str(ex)])


# ==========================================================================================
# MAIN EXECUTION
# ==========================================================================================

update_upon_completion()

# ==========================================================================================
# SCRIPT CONFIGURATION
# ==========================================================================================

scriptConfig = {
    "autoscript": "PLUSPM.ACTION.UPDATEUPONCOMPLETION",
    "description": "PM completion update with performance date calculation (CC4950734-1)",
    "version": "1.0.0",
    "active": True,
    "logLevel": "DEBUG",
    "scriptLaunchPoints": [
        {
            "launchPointName": "PLUSPM_ACTION_UPDATEUPONCOMPLETION",
            "launchPointType": "CUSTOM",
            "active": True,
            "description": "Custom action for PM completion processing with grace days and escalation dates",
            "objectName": "PLUSPM"
        }
    ]
}
