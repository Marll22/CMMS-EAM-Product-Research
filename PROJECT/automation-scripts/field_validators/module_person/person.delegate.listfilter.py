################################################################################
# Script: person.delegate.listfilter.py
# Purpose: Field validation list filter for Person Delegate field
#
# Business Logic:
#   - Filters person list to show only active users when selecting delegate
#   - Combines existing list criteria with active user status filter
#   - Ensures delegates are both active persons and active Maximo users
#
# Original Java Class: tmg.app.person.TMG_FldPersonDelegate
#   - Extends: psdi.app.person.FldPersonDelegate
#   - PPM 32003: Make delegate an active user and active person
#
# PWC Analysis:
#   1. Function/Method Summary
#      - Method Name: TMG_FldPersonDelegate
#        * Purpose: Initializes TMG_FldPersonDelegate class by setting custom
#          list criteria for person selection and configuring error message
#        * Business Area: Person Management within IBM Maximo, specifically
#          focusing on user administration and ensuring only active users
#          are selectable
#        * Expected Outcome: Filters list of persons to include only those
#          with active user statuses and sets error message
#          ("TMG_ActiveUserAndPerson") to inform users if criteria not met
#
#   2. Superclass Invocation Detection
#      - Methods not calling superclass: None
#
#   3. Code Metrics
#      - Complexity: Medium
#      - Lines of Code: 31
#
#   4. Conversion Assessment to Jython Automation Script
#      - Convert to AutoScript: Partially
#      - Business Area: Person Management
#      - Field Validation Type: List Filter
#      - Complexity: Medium
#      - External Libraries: No External Libraries used
#      - Code Quality: Good
#      - Usage: MAXATTRIBUTE.PERSON.DELEGATE
#
# Launch Point:
#   - PERSON.DELEGATE (ATTRIBUTE validation)
#
# Dependencies:
#   - MAXUSER: Maximo user table
#   - SYNONYMDOMAIN: Domain value translation (MAXUSERSTATUS)
#
# Usage:
#   This script is executed automatically when the DELEGATE field in the
#   PERSON object is accessed, filtering the person lookup to show only
#   active users who can be assigned as delegates.
#
# Notes:
#   - Combines any existing list criteria with active user filter using AND
#   - Uses SYNONYMDOMAIN to translate MAXUSERSTATUS domain value 'ACTIVE'
#   - Error message 'TMG_ActiveUserAndPerson' should be defined in Maximo
#
# Change History:
#   2024-01-XX - Initial conversion from Java to Python automation script
#
################################################################################

from psdi.util import MXException
from psdi.mbo import MboConstants
import sys


def filter_active_delegates():
    """
    Filter person delegate list to show only active users.
    
    Retrieves the current list criteria and appends a condition to ensure
    only persons who are active Maximo users can be selected as delegates.
    Uses SYNONYMDOMAIN to get the internal value for 'ACTIVE' status.
    
    Returns:
        None - List criteria set directly on the mboValue
    
    Raises:
        MXException: If error occurs setting list criteria or error message
    """
    try:
        # Get the current MboValue for the delegate field
        # Note: mboValue is provided by Maximo runtime context
        
        # Get existing list criteria from parent class
        list_where_before = mboValue.getList().getCompleteWhere()
        
        # Build active user filter using SYNONYMDOMAIN for status translation
        list_where_after = ("personid in (select personid from maxuser where status in " +
                           "(select value from synonymdomain where domainid='MAXUSERSTATUS' " +
                           "and maxvalue='ACTIVE'))")
        
        # Combine with existing criteria if present
        if list_where_before is not None and len(list_where_before.strip()) > 0:
            list_where_after = list_where_before + " and " + list_where_after
        
        # Set the combined list criteria
        mboValue.setListCriteria(list_where_after)
        
        # Set error message for when validation fails
        mboValue.setErrorMessage("person", "TMG_ActiveUserAndPerson")
        
    except MXException as e:
        print("Error setting delegate list criteria: " + str(e))
        raise


# Main execution
try:
    filter_active_delegates()
    
except MXException as e:
    print("Error filtering delegate list: " + str(e))
    raise
except Exception as e:
    print("Unexpected error: " + str(e))
    sys.exit(1)


# Script Configuration for Launch Point Creation
scriptConfig = {
    "autoscript": "person.delegate.listfilter",
    "description": "Field validation list filter for Person Delegate field",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "SCDELEGATE_LISTFILTER",
            "launchPointType": "ATTRIBUTE",
            "objectName": "PERSON",
            "attributeName": "DELEGATE",
            "description": "Filter delegate list to show only active users",
            "retrieveList": True
        }
    ]
}
