    ################
# Script: MR Work Order Number List Filter
# Object/Field: MR.WONUM
# Event: RETRIEVE_LIST
#
# Author: SDK Conversion Tool
#
# Naming Convention: mr.wonum.listfilter.py
#
# Conversion: Converted from TMG_FldMRWonum.java
# Original: TMGMaximo_MAS\businessobjects\tmg\app\mr\TMG_FldMRWonum.java
# PWC Analysis: Convert to AutoScript: Yes, Complexity: Simple, Status: Good
#
# Purpose: Filters work order lookup for material requests to exclude commitment
#          work orders and ECSSCS work orders that are not completed.
#
# PWC Business Context:
#   - Business Area: Material Requirements (MR) Work Order Integration
#   - Module: Material Request (MR) Work Order Linking
#   - Purpose: Filters WO lookup to valid work orders only,
#     excludes commitment-based WOs and incomplete ECSSCS (Contract Services) WOs,
#     ensuring MRs are linked to appropriate operational work orders
#   - Prevents linking to incorrect WO types (commitments)
#   - Ensures contract services WOs are complete before MR association
#
# Business Logic:
# - Excludes work orders with worktype='CMT' (commitments) or null worktype
# - Excludes ECSSCS site work orders with status WKCOMP or COMP
# - Ensures only valid work orders appear in MR work order lookups
# - Retains any existing list criteria and appends additional filters
# - Enhances data accuracy and relevance in Maintenance Request operations
# - Prevents MRs from being associated with commitment or incomplete contract WOs
#
# PWC Recommendation:
# - Complexity: Simple
# - Convert to AutoScript: Yes
# - Status: Good
# - Business Case: Maintenance Requests within IBM Maximo
#
# Launch Points: 1
# - SCMRWONUM_LIST (MR.WONUM, RETRIEVE_LIST event)
#
# Dependencies: None
#
# Revision:
# Date        User                        Comment
# 2025-01-18  SDK Conversion              Initial Python conversion from Java
# Source: TMG_FldMRWonum.java (TR21144, 37314)
# 20110323    JK                          Original Java creation
# 20181001    Fawley                      37314 - Allow null worktypes
# 20181019    Fawley                      37314 - Disallow ECSSCS WKCOMP WOs
################

from psdi.util.logging import MXLoggerFactory

# Initialize logger
logger = MXLoggerFactory.getLogger("maximo.script.mr.wonum.listfilter")

try:
    # Get the MboValue and parent MR MBO
    mbo_value = mbo
    mr_mbo = mbo_value.getMbo()
    
    logger.debug("=== MR Work Order Number List Filter ===")
    
    # Build filter criteria to exclude commitment WOs and ECSSCS completed WOs
    # TR21144: Exclude Commitments (worktype='CMT')
    # 37314: Allow null worktypes, disallow ECSSCS WKCOMP/COMP
    list_where_after = " (worktype != 'CMT' or worktype is null) and (siteid != 'ECSSCS' or status not in ('WKCOMP', 'COMP')) "
    
    # Retain existing criteria, if any
    list_where_before = mbo_value.getListCriteria()
    
    if list_where_before is not None and list_where_before.strip() != "":
        # Append to existing criteria
        list_where_after = list_where_before + " and " + list_where_after
        logger.debug("Appending to existing list criteria: {}".format(list_where_before))
    
    # Set the combined list criteria
    mbo_value.setListCriteria(list_where_after)
    
    logger.debug("Applied work order filter: {}".format(list_where_after))
    
except Exception as e:
    logger.error("Error filtering MR work order list: {}".format(str(e)))
    # Don't raise - allow list to display with base criteria

# Script Configuration for Launch Point Creation
scriptConfig = {
    "autoscript": "mr.wonum.listfilter",
    "description": "Filter MR work order lookup to exclude commitments and ECSSCS incomplete WOs",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "SCMRWONUM_LIST",
            "launchPointType": "ATTRIBUTE",
            "active": True,
            "description": "Restrict MR work orders to exclude commitments and ECSSCS WKCOMP/COMP",
            "objectName": "MR",
            "attributeName": "WONUM",
            "event": "RETRIEVE_LIST"
        }
    ]
}
