################################################################################
# Script: ticket.tmg_commoditygroup.init.py
# Purpose: Field validation initialization for TMG_COMMODITYGROUP in PM/ROUTES
#
# Business Logic:
#   - Initializes COMMODITIES relationship for commodity group selection
#   - Filters to show only parent commodities (no children)
#   - Filters by service types: BOTH or PROVIDE
#   - Sets up lookup key mapping between tmg_commoditygroup and commodity
#   - Validates that selected commodity is valid parent group
#   - If group cleared, also clears dependent tmg_commodity field
#   - If commodity doesn't match group, clears commodity field
#
# Original Java Class: tmg.app.ticket.TMG_FldTkCommodityGroup
#   - Extends: psdi.mbo.MAXTableDomain
#   - Created: 20110209 by AF for ES_MAXIMO
#
# PWC Analysis:
#   1. Function/Method Summary
#      - Method Name: TMG_FldTkCommodityGroup
#        * Purpose: Initializes COMMODITIES relationship and configures
#          selection criteria for commodity group field
#        * Business Area: Commodity Management within Ticketing application
#        * Expected Outcome: Sets up valid values for commodity group based
#          on service types (BOTH, PROVIDE), establishes lookup key mappings
#          between tmg_commoditygroup and commodity, and defines error messaging
#          for invalid group selections
#
#      - Method Name: action
#        * Purpose: Validates relationship between tmg_commoditygroup and
#          tmg_commodity fields
#        * Business Area: Commodity Management within Ticketing application
#        * Expected Outcome: Ensures selected tmg_commodity is valid for chosen
#          tmg_commoditygroup. If tmg_commoditygroup is null, clears tmg_commodity.
#          If tmg_commodity is null or combination doesn't exist in COMMODITIES
#          table, sets tmg_commodity to null with error code
#
#   2. Superclass Invocation Detection
#      - Methods not calling superclass: action (as expected)
#
#   3. Code Metrics
#      - Complexity: Medium
#      - Lines of Code: 45
#
#   4. Conversion Assessment to Jython Automation Script
#      - Convert to AutoScript: Partially
#      - Business Area: Ticket/PM Management
#      - Field Validation Type: Init + Action
#      - Complexity: Medium
#      - External Libraries: No External Libraries used
#      - Code Quality: Good
#      - Usage: MAXATTRIBUTE.PM.TMG_COMMODITYGROUP,
#               MAXATTRIBUTE.ROUTES.TMG_COMMODITYGROUP
#
# Launch Points:
#   - PM.TMG_COMMODITYGROUP (ATTRIBUTE validation)
#   - ROUTES.TMG_COMMODITYGROUP (ATTRIBUTE validation)
#
# Dependencies:
#   - COMMODITIES: Main commodity table
#   - SERVICETYPE: Domain for service type translation
#
# Usage:
#   This script executes automatically when TMG_COMMODITYGROUP field is
#   accessed in PM or ROUTES objects, setting up proper commodity group
#   selection criteria and validating group-commodity relationships.
#
# Notes:
#   - Service types BOTH and PROVIDE indicate commodities that can be supplied
#   - Parent is null filters to top-level commodity groups only
#   - Flag 11L (NOACCESSCHECK | NOVALIDATION) used when clearing commodity
#   - Temporary MboSet created with specific where clause for validation
#
# Change History:
#   2024-01-XX - Initial conversion from Java to Python automation script
#
################################################################################

from psdi.util import MXException, MXApplicationException
from psdi.mbo import MboConstants
import sys


def initialize_commodity_group():
    """
    Initialize commodity group field with proper relationship and criteria.
    
    Sets up:
    1. COMMODITIES relationship mapping
    2. List criteria filtering to:
       - Parent is null (top-level groups only)
       - isservice = yes
       - servicetype in (BOTH, PROVIDE)
    3. Lookup key mapping: tmg_commoditygroup <-> commodity
    4. Error message for invalid group selection
    
    Returns:
        None - Configuration set directly on mboValue
    
    Raises:
        MXException: If error occurs setting relationship or criteria
    """
    try:
        # Get the current MboValue
        # Note: mboValue is provided by Maximo runtime context
        
        # Set relationship between tmg_commoditygroup and commodity
        mboValue.setRelationship("COMMODITIES", "commodity = :tmg_commoditygroup")
        
        # Get the current MBO to access translator
        mbo_current = mboValue.getMbo()
        
        # Define service types to filter by
        service_types = ["BOTH", "PROVIDE"]
        
        # Translate service types to external list format
        type_codes = mboValue.getTranslator().toExternalList(
            "SERVICETYPE", service_types, mbo_current)
        
        # Build list criteria:
        # - Only parent commodities (parent is null)
        # - Only service commodities (isservice = yes)
        # - Only BOTH or PROVIDE service types
        criteria = ("parent is null and isservice=:yes and servicetype in (" + 
                   type_codes + ")")
        mboValue.setListCriteria(criteria)
        
        # Set lookup key mapping
        target_fields = ["tmg_commoditygroup"]
        source_fields = ["commodity"]
        mboValue.setLookupKeyMapInOrder(target_fields, source_fields)
        
        # Set error message for invalid group
        mboValue.setErrorMessage("commodity", "invalidgroup")
        
    except MXException as e:
        print("Error initializing commodity group: " + str(e))
        raise


def validate_commodity_group_relationship():
    """
    Validate relationship between commodity group and commodity.
    
    Business rules:
    1. If tmg_commoditygroup is null:
       - Clear tmg_commodity field (flag 11L = NOACCESSCHECK | NOVALIDATION)
    
    2. If tmg_commoditygroup has value:
       - If tmg_commodity is null: do nothing (allow empty)
       - If tmg_commodity has value: validate it belongs to the group
       - Query COMMODITIES to verify parent-child relationship
       - If relationship invalid: clear tmg_commodity
    
    Returns:
        None - Field values updated directly on mbo
    
    Raises:
        MXException: If error occurs validating or updating fields
    """
    commset = None
    
    try:
        # Get the current MBO
        mbo_current = mboValue.getMbo()
        
        if mbo_current.isNull("tmg_commoditygroup"):
            # Group is null - clear the commodity field
            # Flag 11L = NOACCESSCHECK (2) | NOVALIDATION (8) | NOACTION (1) = 11
            mbo_current.setValueNull("tmg_commodity", 11)
        else:
            # Group has value - validate commodity if present
            if mbo_current.isNull("tmg_commodity"):
                # Commodity is null - this is OK, just return
                return
            
            # Build where clause to check if commodity belongs to group
            group_value = mbo_current.getString("tmg_commoditygroup")
            commodity_value = mbo_current.getString("tmg_commodity")
            where_clause = ("parent='" + group_value + "' and commodity='" + 
                          commodity_value + "'")
            
            # Query COMMODITIES table with temporary MboSet
            commset = mbo_current.getMboSet("$$ticket-commodity", 
                                           "COMMODITIES", where_clause)
            
            # If no matching record found, clear the commodity
            if commset is None or commset.isEmpty():
                mbo_current.setValueNull("tmg_commodity", 11)
                
    except MXException as e:
        print("Error validating commodity group relationship: " + str(e))
        raise
    finally:
        # Close temporary MboSet
        if commset is not None:
            try:
                commset.close()
            except:
                pass


# Main execution
try:
    # Initialize relationship and criteria
    initialize_commodity_group()
    
    # Validate group-commodity relationship
    validate_commodity_group_relationship()
    
except MXException as e:
    print("Error in commodity group validation: " + str(e))
    raise
except Exception as e:
    print("Unexpected error: " + str(e))
    sys.exit(1)


# Script Configuration for Launch Point Creation
scriptConfig = {
    "autoscript": "ticket.tmg_commoditygroup.init",
    "description": "Field validation initialization for TMG_COMMODITYGROUP",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "SCCOMMODITYGROUP_PM_INIT",
            "launchPointType": "ATTRIBUTE",
            "objectName": "PM",
            "attributeName": "TMG_COMMODITYGROUP",
            "description": "Initialize and validate commodity group for PM.TMG_COMMODITYGROUP",
            "runAction": True
        },
        {
            "launchPointName": "SCCOMMODITYGROUP_ROUTES_INIT",
            "launchPointType": "ATTRIBUTE",
            "objectName": "ROUTES",
            "attributeName": "TMG_COMMODITYGROUP",
            "description": "Initialize and validate commodity group for ROUTES.TMG_COMMODITYGROUP",
            "runAction": True
        }
    ]
}
