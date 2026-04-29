################################################################################
#
#  SCRIPT:  pmcr.action.addrelatedrec.py
#
#  DESCRIPTION:  Add related records action for TMG_Pmcr MBO
#                Process multiselect dialogs to create related records
#                for Work Orders, Tickets, Locations, Assets, PMs, and Job Plans
#
#  PWC Review:
#  - Convert to AutoScript: Yes
#  - Complexity: Medium
#  - Status: Converted to Python automation script
#  - Business Area: PM/Change Management
#  - Conversion Date: 2025-12-08 (Batch 10)
#  - Conversion Notes: Consolidated 6 similar methods into parameterized action
#
#  REVISION HISTORY:
#  - 2025-12-08: Initial Python conversion from TMG_Pmcr.java
#  - Java History:
#    * 20091118 PP: Initial creation
#    * Multiple custom methods for different record types
#
#  BUSINESS REQUIREMENTS:
#  - Process multiselect dialog selections to create related records
#  - Support 6 record types: WO, Ticket, Location, Asset, PM, JobPlan
#  - Create relationship records linking PMCR to selected records
#  - Set appropriate class, keys, and relationship type
#
#  TR REFERENCES: None documented
#
################################################################################

from psdi.mbo import MboConstants
from psdi.util import MXException
from java.rmi import RemoteException

# Configuration for each record type
RECORD_TYPE_CONFIG = {
    "WO": {
        "relationship": "TMG_RELATEDWO",
        "relatedClass": "WORKORDER",
        "keyField": "wonum",
        "siteField": "siteid",
        "orgField": "orgid"
    },
    "TICKET": {
        "relationship": "TMG_RELATEDTICKET",
        "relatedClass": None,  # Use ticket's class field
        "keyField": "ticketid",
        "siteField": "siteid",
        "orgField": "orgid"
    },
    "LOCATION": {
        "relationship": "TMG_RELATEDTICKET",  # Uses same table
        "relatedClass": "LOCATION",
        "keyField": "location",
        "siteField": "siteid",
        "orgField": "orgid"
    },
    "ASSET": {
        "relationship": "TMG_RELATEDTICKET",  # Uses same table
        "relatedClass": "ASSET",
        "keyField": "assetnum",
        "siteField": "siteid",
        "orgField": "orgid"
    },
    "PM": {
        "relationship": "TMG_RELATEDPM",
        "relatedClass": "PM",
        "keyField": "pmnum",
        "siteField": "siteid",
        "orgField": "orgid"
    },
    "JOBPLAN": {
        "relationship": "TMG_RELATEDJP",
        "relatedClass": "JOBPLAN",
        "keyField": "jpnum",
        "siteField": "siteid",
        "orgField": "orgid"
    }
}

try:
    # Get input parameters
    recordType = scriptContext.getScriptVariable("recordType")  # WO, TICKET, LOCATION, etc.
    selectedSet = scriptContext.getScriptVariable("selectedSet")  # MboSet of selected records
    
    if not recordType or recordType not in RECORD_TYPE_CONFIG:
        raise MXException("tmg_pmcr", "invalidRecordType", 
            "Invalid record type: " + str(recordType))
    
    # Get configuration for this record type
    config = RECORD_TYPE_CONFIG[recordType]
    
    # Check if any records selected
    selectionSize = selectedSet.getSelection().size()
    if selectionSize == 0:
        # No records selected, just return
        scriptContext.exit()
    
    # Reset with selection
    selectedSet.resetWithSelection()
    
    # Get the relationship set for creating related records
    relatedRecSet = mbo.getMboSet(config["relationship"])
    
    # Get PMCR identifiers
    pmcrNum = mbo.getString("tmg_pmcrnum")
    pmcrSiteId = mbo.getString("siteid")
    pmcrOrgId = mbo.getString("orgid")
    
    # Process each selected record
    selectedMbo = None
    i = 0
    while True:
        selectedMbo = selectedSet.getMbo(i)
        if selectedMbo is None:
            break
        
        # Create new related record
        relatedRec = relatedRecSet.add()
        
        # Set common fields
        relatedRec.setValue("class", "PMCR", 
            MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION)
        relatedRec.setValue("recordkey", pmcrNum, 
            MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION)
        relatedRec.setValue("siteid", pmcrSiteId, 
            MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION)
        relatedRec.setValue("orgid", pmcrOrgId, 
            MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION)
        
        # Set related record class
        if config["relatedClass"]:
            relatedClass = config["relatedClass"]
        else:
            # For tickets, use the ticket's class field
            relatedClass = selectedMbo.getString("class")
        
        relatedRec.setValue("relatedrecclass", relatedClass, 
            MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION)
        
        # Set related record key
        relatedKey = selectedMbo.getString(config["keyField"])
        relatedRec.setValue("relatedreckey", relatedKey, 
            MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION)
        
        # Set related record site and org
        relatedSite = selectedMbo.getString(config["siteField"])
        relatedOrg = selectedMbo.getString(config["orgField"])
        
        relatedRec.setValue("relatedrecsiteid", relatedSite, 
            MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION)
        relatedRec.setValue("relatedrecorgid", relatedOrg, 
            MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION)
        
        # Set relationship type
        relatedRec.setValue("relatetype", "RELATED", 
            MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION)
        
        i += 1
    
except MXException as mxe:
    # Log and re-raise to mark script as failed
    print("Error adding related records to PMCR: " + str(mxe))
    raise
except RemoteException as re:
    print("Remote exception in PMCR addRelatedRec: " + str(re))
    raise
except Exception as e:
    print("Unexpected error in PMCR addRelatedRec: " + str(e))
    raise


################################################################################
# scriptConfig - Automation Script Configuration
################################################################################

scriptConfig = {
    "autoscript": "PMCR.ACT.ADDRELATEDREC",
    "description": "Add related records from multiselect dialogs",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [{
        "launchPointName": "PMCR_ACT_ADDRELATEDREC",
        "launchPointType": "ACTION",
        "objectName": "TMG_PMCR",
        "action": "ADDRELATEDREC",
        "active": True,
        "description": "Process multiselect dialog to add related records"
    }],
    "scriptVariables": [
        {
            "varName": "recordType",
            "varBindingType": "INPARAM",
            "varBindingValue": "recordType",
            "varType": "String"
        },
        {
            "varName": "selectedSet",
            "varBindingType": "INPARAM",
            "varBindingValue": "selectedSet",
            "varType": "OBJECT"
        }
    ]
}

################################################################################
# CONVERSION NOTES:
#
# 1. Consolidation:
#    - Java: 6 separate methods (addRelatedRecWOs, addRelatedRecTkts, etc.)
#    - Python: Single parameterized action with record type config
#    - Benefits: DRY principle, easier maintenance, single launch point
#
# 2. Method Calls:
#    - Java: Called from custom beans (TMG_SelectRelWOsBean, etc.)
#    - Python: Called via ACTION launch point with parameters
#    - Bean code will need updates to pass recordType parameter
#
# 3. Configuration Pattern:
#    - Uses dictionary to map record types to their configurations
#    - Eliminates code duplication across 6 similar methods
#    - Easy to extend with new record types
#
# 4. MboSet Iteration:
#    - Java: for (int i=0; (mbo = set.getMbo(i)) != null; i++)
#    - Python: While loop with getMbo() and null check
#
# 5. Relationship Tables:
#    - WO: Uses TMG_RELATEDWO
#    - PM: Uses TMG_RELATEDPM
#    - JP: Uses TMG_RELATEDJP
#    - Ticket/Location/Asset: All use TMG_RELATEDTICKET (polymorphic)
#
# 6. Special Cases:
#    - Tickets: Use the ticket's own class field (SR, INCIDENT, etc.)
#    - Other types: Use hardcoded class name
#
# 7. Bean Implementation:
#    - Original Java beans will need updates to call this action
#    - Pass recordType as parameter (WO, TICKET, LOCATION, ASSET, PM, JOBPLAN)
#    - Pass selected MboSet as parameter
#
################################################################################
