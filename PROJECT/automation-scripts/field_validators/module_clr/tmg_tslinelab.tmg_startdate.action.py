################
# Script: Timesheet Line Lab Start Date Field Action Handler
# Object/Field: TMG_TSLINELAB.TMG_STARTDATE
# Event: ACTION
#
# Author: SDK Conversion Tool
#
# Naming Convention: tmg_tslinelab.tmg_startdate.action.py
#
# Conversion: Converted from TMG_FldStartDateLab.java
# Original: TMGMaximo_MAS\businessobjects\tmg\app\clr\TMG_FldStartDateLab.java
# PWC Analysis: Convert to AutoScript: Yes, Complexity: Medium, Status: Good
#
# Purpose: Calculate finish date and time based on start date, time, regular hours, and overtime
#
# Business Logic:
# - Extends MboValueAdapter for TMG_STARTDATE field
# - ACTION: Manages field states and calculates finish date/time
#   * If field name equals "TMG_STARTDATE": sets TMG_STARTDATE and TMG_RATE to readonly
#   * Otherwise:
#     - If TMG_STARTDATE is null: enables TMG_RATE editing and clears value
#     - If TMG_STARTDATE has value: sets TMG_RATE to readonly
#   * If all required fields present (TMG_STARTDATE, TMG_STARTTIME, TMG_REGULARHRS):
#     - Extracts hour and minute from TMG_STARTTIME
#     - Calculates time in hours (including minute fraction)
#     - Queries TMG_TSADDR for OVERTIME adders
#     - Sums overtime hours from all OVERTIME address records
#     - Calculates total time: start time + regular hours + overtime hours
#     - Converts to milliseconds and adds to start date
#     - Sets TMG_FINISHDATE and TMG_FINISHTIME to calculated value
#
# PWC Recommendation:
# - Complexity: Medium (184 lines)
# - Convert to AutoScript: Yes
# - Status: Good
# - Business Case: CLR (Contractor Labor Reporting), time calculation
#
# Launch Points: 1
# - SCSTARTDATE_LAB_ACTION (TMG_TSLINELAB.TMG_STARTDATE, ACTION event)
#
# Dependencies: 
# - TMG_TSLINELAB table (timesheet line labor records)
# - TMG_TSADDR table (timesheet address/adder records)
#
# Revision:
# Date        User                        Comment
# 2025-01-18  SDK Conversion              Initial Python conversion from Java
################

from psdi.util.logging import MXLoggerFactory
from psdi.mbo import MboConstants, SqlFormat
from java.util import Calendar
from java.util import Date

logger = MXLoggerFactory.getLogger("maximo.script.tmg_tslinelab.tmg_startdate.action")

try:
    # Get current line labor MBO
    line_mbo = mbo
    startdate_mbv = getMboValue("TMG_STARTDATE")
    
    # Check if this is the TMG_STARTDATE field itself
    if startdate_mbv.getString() and startdate_mbv.getString().upper() == "TMG_STARTDATE":
        # Set fields to readonly
        startdate_mbv.setFlag(MboConstants.READONLY, True)
        getMboValue("TMG_RATE").setFlag(MboConstants.READONLY, True)
    else:
        # Manage TMG_RATE field state based on TMG_STARTDATE value
        rate_mbv = getMboValue("TMG_RATE")
        
        if startdate_mbv.isNull():
            rate_mbv.setFlag(MboConstants.READONLY, False)
            rate_mbv.setValueNull()
        else:
            rate_mbv.setFlag(MboConstants.READONLY, True)
    
    # Calculate finish date/time if all required fields are present
    if not line_mbo.isNull("TMG_STARTDATE") and not line_mbo.isNull("TMG_STARTTIME") and not line_mbo.isNull("TMG_REGULARHRS"):
        # Get start date and create calendar
        start_date = line_mbo.getDate("TMG_STARTDATE")
        cal_start_date = Calendar.getInstance()
        cal_start_date.setTime(start_date)
        
        # Get start time and extract hours/minutes
        start_time = line_mbo.getDate("TMG_STARTTIME")
        cal_start_time = Calendar.getInstance()
        cal_start_time.setTime(start_time)
        hour = cal_start_time.get(Calendar.HOUR_OF_DAY)
        minute = cal_start_time.get(Calendar.MINUTE)
        time_hours = float(hour) + (float(minute) / 60.0)
        
        # Get regular hours
        regular_hours = float(line_mbo.getInt("TMG_REGULARHRS"))
        
        # Query overtime adders
        tmg_tslinenum = line_mbo.getString("tmg_tslinenum")
        siteid = line_mbo.getString("siteid")
        tsnum = line_mbo.getString("TMG_TSNUM")
        
        where_clause = "tmg_tslinenum = :1 and SITEID = :2 and tmg_tsnum = :3 and tmg_addrtype = 'OVERTIME'"
        sqlf = SqlFormat(line_mbo, where_clause)
        sqlf.setObject(1, "TMG_TSADDR", "tmg_tslinenum", tmg_tslinenum)
        sqlf.setObject(2, "TMG_TSADDR", "SITEID", siteid)
        sqlf.setObject(3, "TMG_TSADDR", "TMG_TSNUM", tsnum)
        
        tsaddr_set = line_mbo.getMboSet("TMG_TSADDR", "TMG_TSADDR", sqlf.format())
        
        try:
            # Sum overtime hours
            ot_hours = 0.0
            record_count = tsaddr_set.count()
            
            for i in range(record_count):
                addr_mbo = tsaddr_set.getMbo(i)
                tmg_qty = addr_mbo.getDouble("TMG_QTY")
                ot_hours += tmg_qty
            
            # Calculate total time in milliseconds
            add_time = time_hours + regular_hours + ot_hours
            add_time_ms = int(add_time * 60 * 60 * 1000)
            
            # Add to start date (Calendar.MILLISECOND = 14)
            cal_start_date.add(Calendar.MILLISECOND, add_time_ms)
            finish_date = cal_start_date.getTime()
            
            # Set finish date and time
            line_mbo.setValue("TMG_FINISHDATE", finish_date, MboConstants.NOACCESSCHECK)
            line_mbo.setValue("TMG_FINISHTIME", finish_date, MboConstants.NOACCESSCHECK)
            
            logger.debug("Calculated finish date/time: " + str(finish_date))
            
        finally:
            tsaddr_set.close()
    
except Exception as e:
    logger.error("Error in start date action: " + str(e))
    raise

# Script Configuration for Launch Point Creation
scriptConfig = {
    "autoscript": "tmg_tslinelab.tmg_startdate.action",
    "description": "Start Date Action - Calculate finish date/time from start, regular hours, and overtime",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "SCSTARTDATE_LAB_ACTION",
            "launchPointType": "ATTRIBUTE",
            "objectName": "TMG_TSLINELAB",
            "attributeName": "TMG_STARTDATE",
            "description": "Calculate finish date/time based on start date, time, regular hours, and overtime",
            "runAction": True
        }
    ]
}
