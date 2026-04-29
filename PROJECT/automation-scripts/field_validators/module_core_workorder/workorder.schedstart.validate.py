################
# Script: Work Order Schedule Start Field Validator
# Attribute Launch Point
#
# Launch Point: TMG_WOSCHEDSTART_ACTION
# Object: WORKORDER
# Attribute: SCHEDSTART
#
# Author: SDK Conversion Tool
#
# Naming Convention: workorder.schedstart.validate.py
#
# Conversion: Converted from TMG_FldWOSchedstart.java
# Original: TMGMaximo\businessobjects\tmg\app\workorder\TMG_FldWOSchedstart.java
#
# ** PWC Recommendation **
# Complexity: Medium
# Convert to AutoScript: Partially
# Additional Comments: No External Libraries used
# Status: Good
# Usage: It is being used in MAXATTRIBUTE.WORKORDER.SCHEDSTART
#
# History:
# 20100601  CMM   TR018567 - Code cleanup
# 20120627  MarkF CC 5173874-1 Change status from SCHED to APPR on schedule date change
# 20130110  MarkF 132351-38848 - (ORG1) do not set status back or clear support ack
# 2025-11-13  SDK Conversion - Converted to Python automation script
#
# Revision:
# Date        User                        Comment
# 2025-11-13  SDK Conversion              Initial creation - Field validator for WO Schedule Start
################

from psdi.mbo import MboConstants

# Script: TMG_FldWOSchedstart - action() method
# Purpose: Handle schedule start date changes - clear support acknowledgments for non-ORG1 orgs

# Get the current Work Order MBO
workorder = mbo

# Get the status and organization of the work order
status = workorder.getString("STATUS")
org = workorder.getString("ORGID")

# Check if status is APPR or SCHED
if status and (status.upper() == "SCHED" or status.upper() == "APPR"):
    
    # Only for non-ORG1 organizations, uncheck and allow editability of Planner Review checkbox
    if org.upper() != "ORG1":
        # Get the support records for this work order
        supportSet = workorder.getMboSet("TMG_WO_SUPPORT")
        
        if not supportSet.isEmpty():
            # Loop through all support records
            count = supportSet.count()
            for i in range(count):
                supportMbo = supportSet.getMbo(i)
                
                # If support acknowledgment is checked, clear it
                if supportMbo.getBoolean("TMG_SUPPORTACK"):
                    supportMbo.setValue("TMG_SUPPORTACK", False, MboConstants.READONLY)
                    supportMbo.setValueNull("TMG_SUPPORTACKBY", MboConstants.READONLY)
                    supportMbo.setValueNull("TMG_SUPPORTACKDATE", MboConstants.READONLY)
        
        # Close the support set
        if supportSet:
            supportSet.close()
    
    # Clear the ORG1 POD flag
    workorder.setValue("TMG_SNCPOD", False, MboConstants.READONLY)

scriptConfig="""{
    "autoscript": "TMG.WOSCHEDSTART.ACTION",
    "description": "Clears support acknowledgments when schedule start date changes for non-ORG1 organizations",
    "version": "1.0",
    "active": true,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "TMG_WOSCHEDSTART_ACTION",
            "launchPointType": "ATTRIBUTE",
            "active": true,
            "description": "Work Order Schedule Start Action",
            "objectName": "WORKORDER",
            "attributeName": "SCHEDSTART",
            "runAction": true
        }
    ]
}"""
