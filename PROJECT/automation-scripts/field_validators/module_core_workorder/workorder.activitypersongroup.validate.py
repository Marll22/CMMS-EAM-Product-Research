################
# Script: Work Order Activity Person Group Field Validator
# Attribute Launch Point
#
# Launch Point: TMG_WOACTIVITYPERSONGROUP_VALIDATE
# Object: WOACTIVITY
# Attribute: PERSONGROUP
#
# Author: SDK Conversion Tool
#
# Naming Convention: workorder.activitypersongroup.validate.py
#
# Conversion: Converted from TMG_FldWOActivityPersonGroup.java
# Original: TMGMaximo\businessobjects\tmg\app\workorder\TMG_FldWOActivityPersonGroup.java
#
# ** PWC Recommendation **
# Complexity: Medium
# Convert to AutoScript: Partially
# Additional Comments: No External Libraries used
# Status: Good
# Usage: It is being used in MAXATTRIBUTE.WOACTIVITY.PERSONGROUP
# Purpose: Populates LEAD from PERSONGROUPTEAM and TMG_DEPARTMENT based on person group selection
#
# Revision:
# Date        User                        Comment
# 2025-11-13  SDK Conversion              Initial creation - Field validator for WO Activity Person Group
# 2019-12-03  MarkF                       1.4 EF Program - Remove updateGLaccount
# 2015-11-20  SS                          1.2,1.3 ALM 3658 Copy GLACCOUNT on parent change
# 2015-07-30  VJB                         1.1 ALM 3761 - Added logic to populate department
# 2013-12-17  Ola                         Created - 349253 - 096287
################

from psdi.mbo import MboConstants, SqlFormat
from psdi.util import MXApplicationException

# Script: TMG_FldWOActivityPersonGroup - action() method
# Purpose: Populate LEAD and TMG_DEPARTMENT when person group is selected

# Get the Work Order Activity MBO
woactivity = mbo

# Check if person group is populated
if not woactivity.isNull("PERSONGROUP"):
    # Populate lead from PERSONGROUPTEAM
    populateLead(woactivity)
    
    # For non-ORG1 organizations, populate department
    orgId = woactivity.getInsertOrganization()
    if orgId and orgId.upper() != "ORG1":
        populateDepartment(woactivity)
else:
    # Person group is null - clear department for non-ORG1 orgs
    orgId = woactivity.getInsertOrganization()
    if orgId and orgId.upper() != "ORG1":
        woactivity.setValueNull("TMG_DEPARTMENT")


def populateLead(woactivity):
    """
    Populate LEAD field from PERSONGROUPTEAM based on person group and site.
    Looks for site default first, then group default.
    """
    if woactivity.isNull("PERSONGROUP"):
        return
    
    personGroup = woactivity.getString("PERSONGROUP")
    siteId = woactivity.getString("SITEID")
    
    # First try: Look for site default team member
    whereClause = "persongroup=:1 and useforsite=:2 and sitedefault=1"
    sqlFormat = SqlFormat(woactivity, whereClause)
    sqlFormat.setObject(1, "PERSONGROUPTEAM", "persongroup", personGroup)
    sqlFormat.setObject(2, "PERSONGROUPTEAM", "useforsite", siteId)
    
    teamSet = woactivity.getMboSet("$persongroupteam", "PERSONGROUPTEAM", sqlFormat.format())
    
    try:
        if teamSet.count() > 0:
            # Found site default - use this responsible party
            respParty = teamSet.getMbo(0).getString("RESPPARTY")
            woactivity.setValue("LEAD", respParty, MboConstants.NOACCESSCHECK)
        else:
            # No site default found - try group default
            whereClause2 = "persongroup=:1 and useforsite=:2 and groupdefault=1"
            sqlFormat2 = SqlFormat(woactivity, whereClause2)
            sqlFormat2.setObject(1, "PERSONGROUPTEAM", "persongroup", personGroup)
            sqlFormat2.setObject(2, "PERSONGROUPTEAM", "useforsite", siteId)
            
            teamSet2 = woactivity.getMboSet("$persongroupteam2", "PERSONGROUPTEAM", sqlFormat2.format())
            try:
                if teamSet2.count() > 0:
                    # Found group default - use this responsible party
                    respParty = teamSet2.getMbo(0).getString("RESPPARTY")
                    woactivity.setValue("LEAD", respParty, MboConstants.NOACCESSCHECK)
            finally:
                teamSet2.close()
    finally:
        teamSet.close()


def populateDepartment(woactivity):
    """
    Populate TMG_DEPARTMENT by matching person group description with domain values.
    ALM 3761 - Added logic to populate department if person group populated.
    """
    # Get person group description
    personGroupSet = woactivity.getMboSet("WORKORDERPERSONGROUP")
    try:
        personGroupDesc = ""
        if not personGroupSet.isEmpty():
            personGroupMbo = personGroupSet.getMbo(0)
            if personGroupMbo is not None:
                personGroupDesc = personGroupMbo.getString("DESCRIPTION")
    finally:
        personGroupSet.close()
    
    if not personGroupDesc:
        return
    
    # Get domain values for TMG_PERGRPDSCR
    domainValues = getALNDOMAINValues(woactivity, "TMG_PERGRPDSCR")
    
    # Find matching domain value in person group description
    matchingValue = None
    for domainValue in domainValues:
        if domainValue and personGroupDesc.find(domainValue) != -1:
            matchingValue = domainValue.upper()
            break
    
    if not matchingValue:
        return
    
    # Get department set and find matching department
    deptSet = woactivity.getMboSet("TMG_DEPTID")
    try:
        if not deptSet.isEmpty():
            for i in range(deptSet.count()):
                deptMbo = deptSet.getMbo(i)
                if deptMbo is not None:
                    deptDesc = deptMbo.getString("DESCRIPTION")
                    if deptDesc and deptDesc.find(matchingValue) != -1:
                        # Found matching department - set value
                        deptValue = deptMbo.getString("VALUE")
                        woactivity.setValue("TMG_DEPARTMENT", deptValue, MboConstants.NOACCESSCHECK)
                        break
    finally:
        deptSet.close()


def getALNDOMAINValues(woactivity, domainId):
    """
    Get all values for a specified domain from ALNDOMAIN table.
    
    Args:
        woactivity: Work Order Activity MBO
        domainId: Domain ID to query
        
    Returns:
        List of domain values
    """
    whereClause = "domainid = '" + domainId + "'"
    sqlFormat = SqlFormat(woactivity.getUserInfo(), whereClause)
    
    alnDomainSet = woactivity.getMboSet("$ALNDOMAIN", "ALNDOMAIN", sqlFormat.format())
    
    valueArray = []
    try:
        for i in range(alnDomainSet.count()):
            alnDomainMbo = alnDomainSet.getMbo(i)
            if alnDomainMbo is not None:
                value = alnDomainMbo.getString("VALUE")
                valueArray.append(value)
    finally:
        alnDomainSet.close()
    
    return valueArray


scriptConfig="""{
    "autoscript": "TMG.WOACTIVITYPERSONGROUP.VALIDATE",
    "description": "Populates lead and department when person group is selected on work order activity",
    "version": "1.0",
    "active": true,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "TMG_WOACTIVITYPERSONGROUP_VALIDATE",
            "launchPointType": "ATTRIBUTE",
            "active": true,
            "description": "WO Activity Person Group Validator",
            "objectName": "WOACTIVITY",
            "attributeName": "PERSONGROUP",
            "runAction": true
        }
    ]
}"""
