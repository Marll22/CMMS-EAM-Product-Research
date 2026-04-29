"""
Work Order ORA Value Field Action Handler

Description:
    Updates TMG_ORALEVEL field based on values from 5 ORA assessment fields:
    - TMG_ORANSVAL (NS - Nuclear Safety)
    - TMG_ORARADVAL (RAD - Radiation)
    - TMG_ORAPSAFVAL (PSAF - Process Safety)
    - TMG_ORAENVVAL (ENV - Environmental)
    - TMG_ORAECONVAL (ECON - Economic)
    
    Priority levels: H (High) > M (Medium) > L (Low)
    Sets TMG_ORALEVEL to the highest priority found across all 5 fields.
    ORG1 organization only.

Business Area: Work Order - Organizational Risk Assessment Level Management

PWC Analysis:
    File: TMG_FldOraValue.java
    Complexity: Medium
    Convert to AutoScript: Partially
    Status: Good
    Assessment: Plus module field for calculating overall risk assessment level
    
    Business Logic:
    - Triggered on changes to any of the 5 ORA value fields
    - Concatenates all 5 field values
    - Searches for H, then M, then L in priority order
    - Sets TMG_ORALEVEL to highest priority found
    - If no H/M/L values present, sets TMG_ORALEVEL to null
    - Organization-specific: ORG1 only
    
    Usage Locations:
    - MAXATTRIBUTE.JOBTASK.TMG_ORAECONVAL
    - MAXATTRIBUTE.JOBTASK.TMG_ORAENVVAL
    - MAXATTRIBUTE.JOBTASK.TMG_ORANSVAL
    - MAXATTRIBUTE.JOBTASK.TMG_ORAPSAFVAL
    - MAXATTRIBUTE.JOBTASK.TMG_ORARADVAL
    - MAXATTRIBUTE.JOBTASK.TMG_ORASECVAL
    - MAXATTRIBUTE.PLUSPERMIT.TMG_ORARADVAL
    - MAXATTRIBUTE.PLUSPERMIT.TMG_ORAPSAFVAL
    - MAXATTRIBUTE.PLUSPERMIT.TMG_ORANSVAL
    - MAXATTRIBUTE.PLUSPERMIT.TMG_ORASECVAL
    - MAXATTRIBUTE.PLUSPERMIT.TMG_ORAENVVAL
    - MAXATTRIBUTE.PLUSPERMIT.TMG_ORAECONVAL
    - MAXATTRIBUTE.PM.TMG_ORAECONVAL
    - MAXATTRIBUTE.PM.TMG_ORAENVVAL
    - MAXATTRIBUTE.PM.TMG_ORANSVAL
    - MAXATTRIBUTE.PM.TMG_ORAPSAFVAL
    - MAXATTRIBUTE.PM.TMG_ORARADVAL
    - MAXATTRIBUTE.PM.TMG_ORASECVAL
    - MAXATTRIBUTE.WOACTIVITY.TMG_ORAECONVAL
    - MAXATTRIBUTE.WOACTIVITY.TMG_ORAENVVAL
    - MAXATTRIBUTE.WOACTIVITY.TMG_ORANSVAL
    - MAXATTRIBUTE.WOACTIVITY.TMG_ORAPSAFVAL
    - MAXATTRIBUTE.WOACTIVITY.TMG_ORARADVAL
    - MAXATTRIBUTE.WOACTIVITY.TMG_ORASECVAL
    - MAXATTRIBUTE.WOCHANGE.TMG_ORAECONVAL
    - MAXATTRIBUTE.WOCHANGE.TMG_ORAENVVAL
    - MAXATTRIBUTE.WOCHANGE.TMG_ORANSVAL
    - MAXATTRIBUTE.WOCHANGE.TMG_ORAPSAFVAL
    - MAXATTRIBUTE.WOCHANGE.TMG_ORARADVAL
    - MAXATTRIBUTE.WOCHANGE.TMG_ORASECVAL
    - MAXATTRIBUTE.WORELEASE.TMG_ORAECONVAL
    - MAXATTRIBUTE.WORELEASE.TMG_ORAENVVAL
    - MAXATTRIBUTE.WORELEASE.TMG_ORANSVAL
    - MAXATTRIBUTE.WORELEASE.TMG_ORAPSAFVAL
    - MAXATTRIBUTE.WORELEASE.TMG_ORARADVAL
    - MAXATTRIBUTE.WORELEASE.TMG_ORASECVAL
    - MAXATTRIBUTE.WORKORDER.TMG_ORAECONVAL
    - MAXATTRIBUTE.WORKORDER.TMG_ORAENVVAL
    - MAXATTRIBUTE.WORKORDER.TMG_ORANSVAL
    - MAXATTRIBUTE.WORKORDER.TMG_ORAPSAFVAL
    - MAXATTRIBUTE.WORKORDER.TMG_ORARADVAL
    - MAXATTRIBUTE.WORKORDER.TMG_ORASECVAL

Original Java Class: tmg.plus.app.workorder.TMG_FldOraValue

Revision History:
    Rev   Date          Editor   Defect#    Description
    ---   ----          ------   -------    -----------
    001   09-Apr-2007   SPVA                Initial creation
    002   2025-01-XX    SDK                 Converted to Python automation script for MAS 9
"""

from psdi.mbo import MboConstants

# Get the organization ID
orgid = mbo.getString("ORGID")

# Only process for ORG1 organization
if orgid == "ORG1":
    # Get all 5 ORA value fields
    tmg_oransval = mbo.getString("TMG_ORANSVAL")
    tmg_oraradval = mbo.getString("TMG_ORARADVAL")
    tmg_orapsafval = mbo.getString("TMG_ORAPSAFVAL")
    tmg_oraenvval = mbo.getString("TMG_ORAENVVAL")
    tmg_oraeconval = mbo.getString("TMG_ORAECONVAL")
    
    # Concatenate all ORA values into a single string
    allOraValues = ""
    if tmg_oransval:
        allOraValues += tmg_oransval
    if tmg_oraradval:
        allOraValues += tmg_oraradval
    if tmg_orapsafval:
        allOraValues += tmg_orapsafval
    if tmg_oraenvval:
        allOraValues += tmg_oraenvval
    if tmg_oraeconval:
        allOraValues += tmg_oraeconval
    
    # Determine the ORA level based on priority: H > M > L
    if "H" in allOraValues:
        mbo.setValue("TMG_ORALEVEL", "H", MboConstants.NOACCESSCHECK)
    elif "M" in allOraValues:
        mbo.setValue("TMG_ORALEVEL", "M", MboConstants.NOACCESSCHECK)
    elif "L" in allOraValues:
        mbo.setValue("TMG_ORALEVEL", "L", MboConstants.NOACCESSCHECK)
    else:
        # No H, M, or L found - set to null
        mbo.setValueNull("TMG_ORALEVEL", MboConstants.NOACCESSCHECK)


# scriptConfig
scriptConfig = """{
    "autoscript": "WORKORDER.ORAVALUE.ACTION",
    "description": "Updates TMG_ORALEVEL based on 5 ORA assessment field values (H>M>L priority)",
    "version": "1.0.0",
    "active": true,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "WORKORDER.TMG_ORAECONVAL",
            "launchPointType": "ATTRIBUTE",
            "active": true,
            "objectName": "WORKORDER",
            "attributeName": "TMG_ORAECONVAL",
            "description": "Update ORA level when ECON value changes"
        },
        {
            "launchPointName": "WORKORDER.TMG_ORAENVVAL",
            "launchPointType": "ATTRIBUTE",
            "active": true,
            "objectName": "WORKORDER",
            "attributeName": "TMG_ORAENVVAL",
            "description": "Update ORA level when ENV value changes"
        },
        {
            "launchPointName": "WORKORDER.TMG_ORANSVAL",
            "launchPointType": "ATTRIBUTE",
            "active": true,
            "objectName": "WORKORDER",
            "attributeName": "TMG_ORANSVAL",
            "description": "Update ORA level when NS value changes"
        },
        {
            "launchPointName": "WORKORDER.TMG_ORAPSAFVAL",
            "launchPointType": "ATTRIBUTE",
            "active": true,
            "objectName": "WORKORDER",
            "attributeName": "TMG_ORAPSAFVAL",
            "description": "Update ORA level when PSAF value changes"
        },
        {
            "launchPointName": "WORKORDER.TMG_ORARADVAL",
            "launchPointType": "ATTRIBUTE",
            "active": true,
            "objectName": "WORKORDER",
            "attributeName": "TMG_ORARADVAL",
            "description": "Update ORA level when RAD value changes"
        },
        {
            "launchPointName": "WOACTIVITY.TMG_ORAECONVAL",
            "launchPointType": "ATTRIBUTE",
            "active": true,
            "objectName": "WOACTIVITY",
            "attributeName": "TMG_ORAECONVAL",
            "description": "Update ORA level when ECON value changes"
        },
        {
            "launchPointName": "WOACTIVITY.TMG_ORAENVVAL",
            "launchPointType": "ATTRIBUTE",
            "active": true,
            "objectName": "WOACTIVITY",
            "attributeName": "TMG_ORAENVVAL",
            "description": "Update ORA level when ENV value changes"
        },
        {
            "launchPointName": "WOACTIVITY.TMG_ORANSVAL",
            "launchPointType": "ATTRIBUTE",
            "active": true,
            "objectName": "WOACTIVITY",
            "attributeName": "TMG_ORANSVAL",
            "description": "Update ORA level when NS value changes"
        },
        {
            "launchPointName": "WOACTIVITY.TMG_ORAPSAFVAL",
            "launchPointType": "ATTRIBUTE",
            "active": true,
            "objectName": "WOACTIVITY",
            "attributeName": "TMG_ORAPSAFVAL",
            "description": "Update ORA level when PSAF value changes"
        },
        {
            "launchPointName": "WOACTIVITY.TMG_ORARADVAL",
            "launchPointType": "ATTRIBUTE",
            "active": true,
            "objectName": "WOACTIVITY",
            "attributeName": "TMG_ORARADVAL",
            "description": "Update ORA level when RAD value changes"
        },
        {
            "launchPointName": "JOBTASK.TMG_ORAECONVAL",
            "launchPointType": "ATTRIBUTE",
            "active": true,
            "objectName": "JOBTASK",
            "attributeName": "TMG_ORAECONVAL",
            "description": "Update ORA level when ECON value changes"
        },
        {
            "launchPointName": "JOBTASK.TMG_ORAENVVAL",
            "launchPointType": "ATTRIBUTE",
            "active": true,
            "objectName": "JOBTASK",
            "attributeName": "TMG_ORAENVVAL",
            "description": "Update ORA level when ENV value changes"
        },
        {
            "launchPointName": "JOBTASK.TMG_ORANSVAL",
            "launchPointType": "ATTRIBUTE",
            "active": true,
            "objectName": "JOBTASK",
            "attributeName": "TMG_ORANSVAL",
            "description": "Update ORA level when NS value changes"
        },
        {
            "launchPointName": "JOBTASK.TMG_ORAPSAFVAL",
            "launchPointType": "ATTRIBUTE",
            "active": true,
            "objectName": "JOBTASK",
            "attributeName": "TMG_ORAPSAFVAL",
            "description": "Update ORA level when PSAF value changes"
        },
        {
            "launchPointName": "JOBTASK.TMG_ORARADVAL",
            "launchPointType": "ATTRIBUTE",
            "active": true,
            "objectName": "JOBTASK",
            "attributeName": "TMG_ORARADVAL",
            "description": "Update ORA level when RAD value changes"
        },
        {
            "launchPointName": "PLUSPERMIT.TMG_ORAECONVAL",
            "launchPointType": "ATTRIBUTE",
            "active": true,
            "objectName": "PLUSPERMIT",
            "attributeName": "TMG_ORAECONVAL",
            "description": "Update ORA level when ECON value changes"
        },
        {
            "launchPointName": "PLUSPERMIT.TMG_ORAENVVAL",
            "launchPointType": "ATTRIBUTE",
            "active": true,
            "objectName": "PLUSPERMIT",
            "attributeName": "TMG_ORAENVVAL",
            "description": "Update ORA level when ENV value changes"
        },
        {
            "launchPointName": "PLUSPERMIT.TMG_ORANSVAL",
            "launchPointType": "ATTRIBUTE",
            "active": true,
            "objectName": "PLUSPERMIT",
            "attributeName": "TMG_ORANSVAL",
            "description": "Update ORA level when NS value changes"
        },
        {
            "launchPointName": "PLUSPERMIT.TMG_ORAPSAFVAL",
            "launchPointType": "ATTRIBUTE",
            "active": true,
            "objectName": "PLUSPERMIT",
            "attributeName": "TMG_ORAPSAFVAL",
            "description": "Update ORA level when PSAF value changes"
        },
        {
            "launchPointName": "PLUSPERMIT.TMG_ORARADVAL",
            "launchPointType": "ATTRIBUTE",
            "active": true,
            "objectName": "PLUSPERMIT",
            "attributeName": "TMG_ORARADVAL",
            "description": "Update ORA level when RAD value changes"
        },
        {
            "launchPointName": "PM.TMG_ORAECONVAL",
            "launchPointType": "ATTRIBUTE",
            "active": true,
            "objectName": "PM",
            "attributeName": "TMG_ORAECONVAL",
            "description": "Update ORA level when ECON value changes"
        },
        {
            "launchPointName": "PM.TMG_ORAENVVAL",
            "launchPointType": "ATTRIBUTE",
            "active": true,
            "objectName": "PM",
            "attributeName": "TMG_ORAENVVAL",
            "description": "Update ORA level when ENV value changes"
        },
        {
            "launchPointName": "PM.TMG_ORANSVAL",
            "launchPointType": "ATTRIBUTE",
            "active": true,
            "objectName": "PM",
            "attributeName": "TMG_ORANSVAL",
            "description": "Update ORA level when NS value changes"
        },
        {
            "launchPointName": "PM.TMG_ORAPSAFVAL",
            "launchPointType": "ATTRIBUTE",
            "active": true,
            "objectName": "PM",
            "attributeName": "TMG_ORAPSAFVAL",
            "description": "Update ORA level when PSAF value changes"
        },
        {
            "launchPointName": "PM.TMG_ORARADVAL",
            "launchPointType": "ATTRIBUTE",
            "active": true,
            "objectName": "PM",
            "attributeName": "TMG_ORARADVAL",
            "description": "Update ORA level when RAD value changes"
        },
        {
            "launchPointName": "WOCHANGE.TMG_ORAECONVAL",
            "launchPointType": "ATTRIBUTE",
            "active": true,
            "objectName": "WOCHANGE",
            "attributeName": "TMG_ORAECONVAL",
            "description": "Update ORA level when ECON value changes"
        },
        {
            "launchPointName": "WOCHANGE.TMG_ORAENVVAL",
            "launchPointType": "ATTRIBUTE",
            "active": true,
            "objectName": "WOCHANGE",
            "attributeName": "TMG_ORAENVVAL",
            "description": "Update ORA level when ENV value changes"
        },
        {
            "launchPointName": "WOCHANGE.TMG_ORANSVAL",
            "launchPointType": "ATTRIBUTE",
            "active": true,
            "objectName": "WOCHANGE",
            "attributeName": "TMG_ORANSVAL",
            "description": "Update ORA level when NS value changes"
        },
        {
            "launchPointName": "WOCHANGE.TMG_ORAPSAFVAL",
            "launchPointType": "ATTRIBUTE",
            "active": true,
            "objectName": "WOCHANGE",
            "attributeName": "TMG_ORAPSAFVAL",
            "description": "Update ORA level when PSAF value changes"
        },
        {
            "launchPointName": "WOCHANGE.TMG_ORARADVAL",
            "launchPointType": "ATTRIBUTE",
            "active": true,
            "objectName": "WOCHANGE",
            "attributeName": "TMG_ORARADVAL",
            "description": "Update ORA level when RAD value changes"
        },
        {
            "launchPointName": "WORELEASE.TMG_ORAECONVAL",
            "launchPointType": "ATTRIBUTE",
            "active": true,
            "objectName": "WORELEASE",
            "attributeName": "TMG_ORAECONVAL",
            "description": "Update ORA level when ECON value changes"
        },
        {
            "launchPointName": "WORELEASE.TMG_ORAENVVAL",
            "launchPointType": "ATTRIBUTE",
            "active": true,
            "objectName": "WORELEASE",
            "attributeName": "TMG_ORAENVVAL",
            "description": "Update ORA level when ENV value changes"
        },
        {
            "launchPointName": "WORELEASE.TMG_ORANSVAL",
            "launchPointType": "ATTRIBUTE",
            "active": true,
            "objectName": "WORELEASE",
            "attributeName": "TMG_ORANSVAL",
            "description": "Update ORA level when NS value changes"
        },
        {
            "launchPointName": "WORELEASE.TMG_ORAPSAFVAL",
            "launchPointType": "ATTRIBUTE",
            "active": true,
            "objectName": "WORELEASE",
            "attributeName": "TMG_ORAPSAFVAL",
            "description": "Update ORA level when PSAF value changes"
        },
        {
            "launchPointName": "WORELEASE.TMG_ORARADVAL",
            "launchPointType": "ATTRIBUTE",
            "active": true,
            "objectName": "WORELEASE",
            "attributeName": "TMG_ORARADVAL",
            "description": "Update ORA level when RAD value changes"
        }
    ]
}"""
