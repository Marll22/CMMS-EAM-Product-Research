################################################################################
# Script: ticket.tmg_commodity.init.py
# Purpose: Field validation initialization for TMG_COMMODITY in PM/ROUTES
#
# Business Logic:
#   - Initializes COMMODITIES relationship for commodity selection
#   - Filters to show only child commodities (parent is not null)
#   - Filters by service types: BOTH or PROVIDE
#   - Conditionally filters by parent group if tmg_commoditygroup is set
#   - Sets up lookup key mapping for both group and commodity
#   - Validates selected commodity against group hierarchy
#
# Original Java Class: tmg.app.ticket.TMG_FldTkCommodity
#   - Extends: psdi.mbo.MAXTableDomain
#   - Created: 20110209 by AF for ES_MAXIMO
#
# PWC Analysis:
#   1. Function/Method Summary
#      - Method Name: TMG_FldTkCommodity
#        * Purpose: Initializes COMMODITIES domain by setting up relationships,
#          list criteria, conditional list filters, lookup key mappings, and
#          error messages for commodity field
#        * Business Area: Commodity Management within Ticketing module
#        * Expected Outcome: Configures commodity selection criteria and
#          relationships, ensuring only valid commodities are selectable based
#          on defined service types and commodity groups. Also sets up error
#          messaging for invalid commodity codes
#
#   2. Superclass Invocation Detection
#      - Methods not calling superclass: None
#        (All methods properly invoke superclass methods where necessary)
#
#   3. Code Metrics
#      - Complexity: Simple
#      - Lines of Code: 27
#      - Number of Functions: 1
#
#   4. Conversion Assessment to Jython Automation Script
#      - Convert to AutoScript: Yes
#      - Business Area: Commodity/Ticket Management
#      - Field Validation Type: Initialization
#      - Complexity: Simple
#      - External Libraries: No External Libraries used
#      - Code Quality: Good
#
# Launch Points:
#   - PM.TMG_COMMODITY (ATTRIBUTE validation)
#   - ROUTES.TMG_COMMODITY (ATTRIBUTE validation)
#
# Dependencies:
#   - COMMODITIES: Main commodity table
#   - SERVICETYPE: Domain for service type translation
#   - TMG_COMMODITYGROUP: Parent group field (conditional filtering)
#
# Usage:
#   This script executes automatically when TMG_COMMODITY field is accessed
#   in PM or ROUTES objects, setting up proper commodity selection criteria
#   that respects the commodity group hierarchy.
#
# Notes:
#   - Child commodities have parent is not null
#   - Conditional list where adds filter when parent group is selected
#   - Service types BOTH and PROVIDE indicate commodities that can be supplied
#   - Lookup key mapping includes both parent and commodity for proper selection
#   - Error message "invalidcode" should be defined in Maximo
#
# Change History:
#   2024-01-XX - Initial conversion from Java to Python automation script
#
################################################################################

from psdi.util import MXException
from psdi.mbo import MboConstants
import sys


def initialize_commodity():
    """
    Initialize commodity field with proper relationship and criteria.
    
    Sets up:
    1. COMMODITIES relationship mapping
    2. List criteria filtering to:
       - Parent is not null (child commodities only)
       - isservice = yes
       - servicetype in (BOTH, PROVIDE)
    3. Conditional list criteria:
       - If tmg_commoditygroup is set (condition "1"), add filter:
         parent = :tmg_commoditygroup
    4. Lookup key mapping:
       - Target: [tmg_commoditygroup, tmg_commodity]
       - Source: [parent, commodity]
    5. Error message for invalid commodity code
    
    Returns:
        None - Configuration set directly on mboValue
    
    Raises:
        MXException: If error occurs setting relationship or criteria
    """
    try:
        # Get the current MboValue
        # Note: mboValue is provided by Maximo runtime context
        
        # Set relationship between tmg_commodity and commodity table
        mboValue.setRelationship("COMMODITIES", "commodity = :tmg_commodity")
        
        # Get the current MBO to access translator
        mbo_current = mboValue.getMbo()
        
        # Define service types to filter by
        service_types = ["BOTH", "PROVIDE"]
        
        # Translate service types to external list format
        type_codes = mboValue.getTranslator().toExternalList(
            "SERVICETYPE", service_types, mbo_current)
        
        # Build base list criteria:
        # - Only child commodities (parent is not null)
        # - Only service commodities (isservice = yes)
        # - Only BOTH or PROVIDE service types
        criteria = ("parent is not null and isservice=:yes and servicetype in (" + 
                   type_codes + ")")
        mboValue.setListCriteria(criteria)
        
        # Add conditional list where clause
        # When tmg_commoditygroup has value (condition "1"), 
        # filter commodities by parent group
        mboValue.addConditionalListWhere("tmg_commoditygroup", "1", 
                                        "parent=:tmg_commoditygroup")
        
        # Set lookup key mapping for both group and commodity
        target_fields = ["tmg_commoditygroup", "tmg_commodity"]
        source_fields = ["parent", "commodity"]
        mboValue.setLookupKeyMapInOrder(target_fields, source_fields)
        
        # Set error message for invalid commodity code
        mboValue.setErrorMessage("commodity", "invalidcode")
        
    except MXException as e:
        print("Error initializing commodity: " + str(e))
        raise


# Main execution
try:
    # Initialize relationship and criteria
    initialize_commodity()
    
except MXException as e:
    print("Error in commodity initialization: " + str(e))
    raise
except Exception as e:
    print("Unexpected error: " + str(e))
    sys.exit(1)


# Script Configuration for Launch Point Creation
scriptConfig = {
    "autoscript": "ticket.tmg_commodity.init",
    "description": "Field validation initialization for TMG_COMMODITY",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "SCCOMMODITY_PM_INIT",
            "launchPointType": "ATTRIBUTE",
            "objectName": "PM",
            "attributeName": "TMG_COMMODITY",
            "description": "Initialize commodity selection criteria for PM.TMG_COMMODITY",
            "runInitialize": True
        },
        {
            "launchPointName": "SCCOMMODITY_ROUTES_INIT",
            "launchPointType": "ATTRIBUTE",
            "objectName": "ROUTES",
            "attributeName": "TMG_COMMODITY",
            "description": "Initialize commodity selection criteria for ROUTES.TMG_COMMODITY",
            "runInitialize": True
        }
    ]
}
