################################################################################
# Script: incident.tmg_itaacnum.listfilter.py
# Purpose: Field validation list filter for TMG_ITAACNUM in INCIDENTITAAC
#
# Business Logic:
#   - Filters TMG_ITAAC lookup based on TMG_SYSCOMP and SITEID relationship
#   - For zombie MBOs (QBE): Returns all TMG_ITAAC for organization
#   - For normal MBOs: Returns TMG_ITAAC filtered by selected TMG_SYSCOMP
#   - If TMG_SYSCOMP is null, returns all TMG_ITAAC for site
#   - Ensures site consistency across ITAAC relationships
#
# Original Java Class: tmg.app.ticket.TMG_FldIncidentItaacItaacNum
#   - Extends: psdi.mbo.MAXTableDomain
#   - History:
#     * 05102004 JPK: Created
#     * 06102004 JPK: Removed upper() from relationship
#
# PWC Analysis:
#   1. Function/Method Summary
#      - Method Name: TMG_FldIncidentItaacItaacNum
#        * Purpose: Initializes domain with specific relationship criteria for
#          TMG_ITAAC based on tmg_itaacnum and siteid
#        * Business Area: ITAAC (Inspection, Test, Analysis, and Acceptance
#          Criteria) management within Incident Ticketing
#        * Expected Outcome: Sets up relationship for filtered TMG_ITAAC lookup
#
#      - Method Name: getList
#        * Purpose: Returns filtered or complete list of TMG_ITAAC records
#        * Business Area: ITAAC selection based on system component
#        * Expected Outcome:
#          - Zombie MBO: All TMG_ITAAC for organization (QBE scenario)
#          - Normal MBO with TMG_SYSCOMP: TMG_ITAAC filtered by TMG_SYSCOMP
#          - Normal MBO without TMG_SYSCOMP: All TMG_ITAAC for site
#
#   2. Superclass Invocation Detection
#      - Methods calling superclass: getList (for non-zombie scenario)
#
#   3. Code Metrics
#      - Complexity: Medium
#      - Lines of Code: 59
#
#   4. Conversion Assessment to Jython Automation Script
#      - Convert to AutoScript: Yes
#      - Business Area: Incident/ITAAC Management
#      - Field Validation Type: List Filter
#      - Complexity: Medium
#      - External Libraries: None
#      - Code Quality: Good
#
# Launch Point:
#   - MAXATTRIBUTE.TMG_INCIDENTITAAC.TMG_ITAACNUM (Attribute validation)
#
# Dependencies:
#   - TMG_ITAAC: ITAAC master table
#   - TMG_ITAACSYSCOMP: System component to ITAAC relationship table
#   - TMG_INCIDENTITAAC: Incident to ITAAC relationship table
#
# Usage:
#   This script executes when TMG_ITAACNUM field is accessed in TMG_INCIDENTITAAC
#   table, filtering available ITAAC records based on selected system component.
#
# Notes:
#   - Zombie MBOs are used for Query By Example (QBE) scenarios
#   - Zombie scenario returns all TMG_ITAAC for organization
#   - Normal scenario optionally filters by TMG_SYSCOMP if populated
#   - If TMG_SYSCOMP is null, all TMG_ITAAC for site are returned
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


def get_itaacnum_list():
    """
    Get filtered list of TMG_ITAAC records based on context.
    
    Zombie MBO (QBE) scenario:
    1. Check if MBO is zombie (used for Query By Example)
    2. Get owner INCIDENT object
    3. Get default organization from user profile
    4. Return all TMG_ITAAC for that organization
    
    Normal MBO scenario:
    1. Check if TMG_SYSCOMP is populated
    2. If TMG_SYSCOMP is null: Return all TMG_ITAAC for site
    3. If TMG_SYSCOMP has value: Filter TMG_ITAAC by system component relationship
    4. Ensure site consistency
    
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
            # Zombie scenario - return all TMG_ITAAC for organization
            owner = mbo_current.getOwner()
            
            if owner is not None and owner.isBasedOn("INCIDENT"):
                # Get default organization from user profile
                orgid = mbo_current.getProfile().getDefaultOrg()
                
                # Build SQL format with organization filter
                sqf = SqlFormat(mbo_current, "orgid = :1")
                sqf.setObject(1, "INCIDENT", "orgid", orgid)
                
                # Create temporary MboSet for zombie list
                zombie_set_name = "$ZOMBIE_ITAACNUM_" + orgid
                mbo_set = mbo_current.getMboSet(zombie_set_name, 
                                               "TMG_INCIDENTITAAC", 
                                               sqf.format())
                
                # Set this as the list for the MboValue
                # Note: In automation scripts, we set criteria rather than return set
                if mbo_set is not None:
                    mboValue.setValueFromMboSet(mbo_set)
                return
        
        # Normal scenario - filter by TMG_SYSCOMP if populated
        # If TMG_SYSCOMP is null, this where clause returns all TMG_ITAAC for site
        # If TMG_SYSCOMP has value, filters to related TMG_ITAAC records
        where_clause = ("((:tmg_syscomp is null) or tmg_itaacid in " +
                       "(select tmg_itaacid from tmg_itaacsyscomp " +
                       "where (tmg_syscomp = :tmg_syscomp and siteid = :siteid))) " +
                       "and siteid = :siteid")
        
        # Set the list criteria
        mboValue.setListCriteria(where_clause)
        
    except MXException as e:
        print("Error getting TMG_ITAACNUM list: " + str(e))
        raise


# Main execution
try:
    # Set up relationship first
    mboValue.setRelationship("TMG_ITAAC", 
                            "tmg_itaacnum = :tmg_itaacnum and siteid = :siteid")
    
    # Get the filtered list
    get_itaacnum_list()
    
except MXException as e:
    print("Error in TMG_ITAACNUM list filter: " + str(e))
    raise
except Exception as e:
    print("Unexpected error: " + str(e))
    sys.exit(1)


# Script Configuration for Launch Point Creation
scriptConfig = {
    "autoscript": "incident.tmg_itaacnum.listfilter",
    "description": "Field validation list filter for TMG_ITAACNUM in INCIDENTITAAC",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "SCITAACNUM_LISTFILTER",
            "launchPointType": "ATTRIBUTE",
            "objectName": "TMG_INCIDENTITAAC",
            "attributeName": "TMG_ITAACNUM",
            "description": "Filter TMG_ITAACNUM list based on TMG_SYSCOMP selection",
            "retrieveList": True
        }
    ]
}
