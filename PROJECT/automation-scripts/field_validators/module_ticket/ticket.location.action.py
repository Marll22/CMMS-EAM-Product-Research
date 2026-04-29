################################################################################
# Script: ticket.location.action.py
# Purpose: Field validation action for LOCATION field in ticket objects
#
# Business Logic:
#   - When location is set, populates related location fields from LOCATIONS
#   - Updates: TMG_PLANTSYSTEM, TMG_SUBSYSTEM, TMG_UNIT, PLUSTECHSPEC, PLUSMRULE
#   - When location is cleared, nullifies all location-related fields
#   - Applies to INCIDENT, PROBLEM, SR, and TICKET objects
#
# Original Java Class: tmg.app.ticket.TMG_FldTKLoc
#   - Extends: psdi.app.ticket.FldTKLoc
#   - History:
#     * 20081105 Vinod V Nallaparaju: Created
#     * 20081112 AG: Updated for defect 1919
#     * 20100203 CMM: TR015511 - Set tmg_plantsystem before tmg_subsystem
#     * 20100204 CMM: TR015567 - Use TMG_SR2LOCATIONS relationship
#     * 20100611 SS: TR 18882 - Check if location record exists before update
#
# PWC Analysis:
#   1. Function/Method Summary
#      - Method Name: TMG_FldTKLoc
#        * Purpose: Constructor for TMG_FldTKLoc class. Initializes field by
#          attaching it to provided MboValue
#        * Business Area: Ticketing within IBM Maximo
#        * Expected Outcome: Sets up field value with necessary relationships
#          or list names and prepares it for subsequent operations
#
#      - Method Name: init
#        * Purpose: Initializes field when object is created. Ensures
#          necessary setup is performed before field is used
#        * Business Area: Ticketing within IBM Maximo
#        * Expected Outcome: Prepares field for use by setting it to read-only
#          or performing other initialization tasks based on specific conditions
#
#   2. Superclass Invocation Detection
#      - Methods calling superclass: All methods properly invoke superclass
#
#   3. Code Metrics
#      - Complexity: Medium
#      - Lines of Code: 139
#
#   4. Conversion Assessment to Jython Automation Script
#      - Convert to AutoScript: Yes
#      - Business Area: Ticket Management
#      - Field Validation Type: Action
#      - Complexity: Medium
#      - External Libraries: None
#      - Code Quality: Good
#
# Launch Points:
#   - INCIDENT.LOCATION (ATTRIBUTE validation)
#   - PROBLEM.LOCATION (ATTRIBUTE validation)
#   - SR.LOCATION (ATTRIBUTE validation)
#   - TICKET.LOCATION (ATTRIBUTE validation)
#
# Dependencies:
#   - TMG_LOCATION: Relationship to LOCATIONS table for location data retrieval
#
# Usage:
#   This script executes automatically when LOCATION field changes in ticket
#   objects (INCIDENT, PROBLEM, SR, TICKET), populating location-related
#   technical fields from the location record.
#
# Notes:
#   - TR015511: Important to set TMG_PLANTSYSTEM before TMG_SUBSYSTEM
#   - TR015567: Uses TMG_SR2LOCATIONS or TMG_LOCATION relationship
#   - TR 18882: Added null check to verify location record exists
#   - Uses NOACCESSCHECK flag when clearing null values
#
# Change History:
#   2024-01-XX - Initial conversion from Java to Python automation script
#
################################################################################

from psdi.util import MXException
from psdi.mbo import MboConstants
import sys


def populate_location_fields():
    """
    Populate ticket location-related fields from LOCATIONS table.
    
    When a location is selected:
    1. Retrieves location record from TMG_LOCATION relationship
    2. Copies location technical fields to ticket:
       - TMG_PLANTSYSTEM
       - TMG_SUBSYSTEM
       - TMG_UNIT
       - PLUSTECHSPEC
       - PLUSMRULE
    
    When location is cleared:
    1. Nullifies all location-related fields with NOACCESSCHECK
    
    Returns:
        None - Field values set directly on mbo
    
    Raises:
        MXException: If error occurs accessing location data or setting values
    """
    mboset_location = None
    
    try:
        # Get the current ticket MBO
        # Note: mbo is provided by Maximo runtime context
        
        if not mbo.isNull("location"):
            # Location is set - populate related fields
            
            # Get location record from TMG_LOCATION relationship
            mboset_location = mbo.getMboSet("TMG_LOCATION")
            
            if mboset_location is not None:
                mboremote_location = mboset_location.getMbo(0)
                
                # TR 18882: Check if location record actually exists
                if mboremote_location is not None:
                    # TR015511: Set TMG_PLANTSYSTEM before TMG_SUBSYSTEM
                    mbo.setValue("TMG_PLANTSYSTEM", 
                               mboremote_location.getString("TMG_PLANTSYSTEM"))
                    mbo.setValue("TMG_SUBSYSTEM", 
                               mboremote_location.getString("TMG_SUBSYSTEM"))
                    mbo.setValue("TMG_UNIT", 
                               mboremote_location.getString("TMG_UNIT"))
                    mbo.setValue("PLUSTECHSPEC", 
                               mboremote_location.getString("PLUSTECHSPEC"))
                    mbo.setValue("PLUSMRULE", 
                               mboremote_location.getString("PLUSMRULE"))
        else:
            # Location is null - clear all related fields
            mbo.setValueNull("TMG_SUBSYSTEM", MboConstants.NOACCESSCHECK)
            mbo.setValueNull("TMG_PLANTSYSTEM", MboConstants.NOACCESSCHECK)
            mbo.setValueNull("TMG_UNIT", MboConstants.NOACCESSCHECK)
            mbo.setValue("PLUSTECHSPEC", False)
            mbo.setValue("PLUSMRULE", False)
            
    except MXException as e:
        print("Error populating location fields: " + str(e))
        raise
    finally:
        # Close MboSet to free resources
        if mboset_location is not None:
            try:
                mboset_location.close()
            except:
                pass


# Main execution
try:
    populate_location_fields()
    
except MXException as e:
    print("Error in location action: " + str(e))
    raise
except Exception as e:
    print("Unexpected error: " + str(e))
    sys.exit(1)


# Script Configuration for Launch Point Creation
scriptConfig = {
    "autoscript": "ticket.location.action",
    "description": "Field validation action for LOCATION field in ticket objects",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "SCTKLOC_INCIDENT_ACTION",
            "launchPointType": "ATTRIBUTE",
            "objectName": "INCIDENT",
            "attributeName": "LOCATION",
            "description": "Populate location fields for INCIDENT.LOCATION",
            "runAction": True
        },
        {
            "launchPointName": "SCTKLOC_PROBLEM_ACTION",
            "launchPointType": "ATTRIBUTE",
            "objectName": "PROBLEM",
            "attributeName": "LOCATION",
            "description": "Populate location fields for PROBLEM.LOCATION",
            "runAction": True
        },
        {
            "launchPointName": "SCTKLOC_SR_ACTION",
            "launchPointType": "ATTRIBUTE",
            "objectName": "SR",
            "attributeName": "LOCATION",
            "description": "Populate location fields for SR.LOCATION",
            "runAction": True
        },
        {
            "launchPointName": "SCTKLOC_TICKET_ACTION",
            "launchPointType": "ATTRIBUTE",
            "objectName": "TICKET",
            "attributeName": "LOCATION",
            "description": "Populate location fields for TICKET.LOCATION",
            "runAction": True
        }
    ]
}
