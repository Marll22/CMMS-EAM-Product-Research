################################################################################
# Script: incident.tmg_syscomp.listfilter.py
# Purpose: Field validation list filter for TMG_SYSCOMP in INCIDENTITAAC
#
# Business Logic:
#   - Filters TMG_SYSCOMP lookup based on TMG_ITAACNUM and SITEID relationship
#   - For zombie MBOs (QBE): Returns all TMG_SYSCOMP for organization
#   - For normal MBOs: Returns TMG_SYSCOMP filtered by selected TMG_ITAACNUM
#   - Requires TMG_ITAACNUM to be populated for filtered results
#   - Ensures site consistency across ITAAC relationships
#
# Original Java Class: tmg.app.ticket.TMG_FldIncidentItaacSysComp
#   - Extends: psdi.mbo.MAXTableDomain
#   - History:
#     * 05102004 JPK: Created
#     * 06102004 JPK: Removed upper() from setRelationship, corrected object name
#
# PWC Analysis:
#   1. Function/Method Summary
#      - Method Name: TMG_FldIncidentItaacSysComp
#        * Purpose: Initializes domain with specific relationship criteria for
#          TMG_ITAACSYSCOMP based on tmg_itaacnum and siteid
#        * Business Area: ITAAC (Inspection, Test, Analysis, and Acceptance
#          Criteria) management within Incident Ticketing
#        * Expected Outcome: Sets up relationship for filtered TMG_SYSCOMP lookup
#
#      - Method Name: getList
#        * Purpose: Returns filtered or complete list of TMG_SYSCOMP records
#        * Business Area: ITAAC System Component selection
#        * Expected Outcome:
#          - Zombie MBO: All TMG_SYSCOMP for organization (QBE scenario)
#          - Normal MBO: TMG_SYSCOMP filtered by TMG_ITAACNUM and SITEID
#
#   2. Superclass Invocation Detection
#      - Methods calling superclass: getList (for non-zombie scenario)
#
#   3. Code Metrics
#      - Complexity: Medium
#      - Lines of Code: 60
#
#   4. Conversion Assessment to Jython Automation Script
#      - Convert to AutoScript: Partially
#      - Business Area: Incident/ITAAC Management
#      - Field Validation Type: List Filter
#      - Complexity: Medium
#      - External Libraries: None
#      - Code Quality: Good
#
# Launch Point:
#   - MAXATTRIBUTE.TMG_INCIDENTITAAC.TMG_SYSCOMP (Attribute validation)
#
# Dependencies:
#   - TMG_ITAACSYSCOMP: System component to ITAAC relationship table
#   - TMG_ITAAC: ITAAC master table
#   - TMG_INCIDENTITAAC: Incident to ITAAC relationship table
#
# Usage:
#   This script executes when TMG_SYSCOMP field is accessed in TMG_INCIDENTITAAC
#   table, filtering available system components based on selected ITAAC number.
#
# Notes:
#   - Zombie MBOs are used for Query By Example (QBE) scenarios
#   - Zombie scenario returns all TMG_SYSCOMP for organization
#   - Normal scenario requires TMG_ITAACNUM to be populated
#   - Uses SqlFormat for parameterized queries in zombie scenario
#   - Upper case removed in v1.1 for case-insensitive matching
#
# Change History:
#   2024-01-XX - Initial conversion from Java to Python automation script
#
################################################################################

from psdi.util import MXException, SqlFormat
from psdi.mbo import MboConstants
import sys


def get_syscomp_list():
    """
    Get filtered list of TMG_SYSCOMP records based on context.
    
    Zombie MBO (QBE) scenario:
    1. Check if MBO is zombie (used for Query By Example)
    2. Get owner INCIDENT object
    3. Get default organization from user profile
    4. Return all TMG_SYSCOMP for that organization
    
    Normal MBO scenario:
    1. Build where clause filtering by TMG_ITAACNUM and SITEID
    2. Only return TMG_SYSCOMP records that are related to selected ITAAC
    3. Ensure site consistency
    
    Returns:
        None - List criteria set on mboValue for Maximo framework to use
    
    Raises:
        MXException: If error occurs building list or accessing data
    """
    try:
        # Get the current MBO
        # Note: mboValue is provided by Maximo runtime context
        mbo_current = mboValue.getMbo()
        
        # Check if this is a zombie MBO (used for QBE)
        if mbo_current.isZombie():
            # Zombie scenario - return all TMG_SYSCOMP for organization
            owner = mbo_current.getOwner()
            
            if owner is not None and owner.isBasedOn("INCIDENT"):
                # Get default organization from user profile
                orgid = mbo_current.getProfile().getDefaultOrg()
                
                # Build SQL format with organization filter
                sqf = SqlFormat(mbo_current, "orgid = :1")
                sqf.setObject(1, "INCIDENT", "orgid", orgid)
                
                # Create temporary MboSet for zombie list
                zombie_set_name = "$ZOMBIE_SYSCOMP_" + orgid
                mbo_set = mbo_current.getMboSet(zombie_set_name, 
                                               "TMG_INCIDENTITAAC", 
                                               sqf.format())
                
                # Set this as the list for the MboValue
                # Note: In automation scripts, we set criteria rather than return set
                if mbo_set is not None:
                    mboValue.setValueFromMboSet(mbo_set)
                return
        
        # Normal scenario - filter by TMG_ITAACNUM and SITEID
        where_clause = ("((:tmg_itaacnum is not null) " +
                       "and tmg_itaacid in (select tmg_itaacid from tmg_itaac " +
                       "where (tmg_itaacnum = :tmg_itaacnum and siteid = :siteid))) " +
                       "and siteid = :siteid")
        
        # Set the list criteria
        mboValue.setListCriteria(where_clause)
        
    except MXException as e:
        print("Error getting TMG_SYSCOMP list: " + str(e))
        raise


# Main execution
try:
    # Set up relationship first
    mboValue.setRelationship("TMG_ITAACSYSCOMP", 
                            "tmg_itaacnum = :tmg_itaacnum and siteid = :siteid")
    
    # Get the filtered list
    get_syscomp_list()
    
except MXException as e:
    print("Error in TMG_SYSCOMP list filter: " + str(e))
    raise
except Exception as e:
    print("Unexpected error: " + str(e))
    sys.exit(1)


# Script Configuration for Launch Point Creation
scriptConfig = {
    "autoscript": "incident.tmg_syscomp.listfilter",
    "description": "Field validation list filter for TMG_SYSCOMP in INCIDENTITAAC",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "SCITAACSYSCOMP_LISTFILTER",
            "launchPointType": "ATTRIBUTE",
            "objectName": "TMG_INCIDENTITAAC",
            "attributeName": "TMG_SYSCOMP",
            "description": "Filter TMG_SYSCOMP list based on TMG_ITAACNUM selection",
            "retrieveList": True
        }
    ]
}
