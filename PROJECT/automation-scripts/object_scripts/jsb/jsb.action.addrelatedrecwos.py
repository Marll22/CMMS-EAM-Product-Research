################################################################################
#
#  SCRIPT:  jsb.action.addrelatedrecwos.py
#
#  DESCRIPTION:  Process related work orders multiselect dialog. Creates
#                related records for selected WOs with JSB relationship.
#
#  PWC Review:
#  - Convert to AutoScript: Yes
#  - Complexity: Simple
#  - Status: Converted to Python automation script
#  - Business Area: Job Safety Briefing (JSB)
#  - Conversion Date: 2025-12-08
#
#  REVISION HISTORY:
#  - 2025-12-08: Python conversion from TMG_Jsb.java addRelatedRecWOs()
#  - Java History:
#    * 2019-08-21 MarkF: PPM 39919 - Process related WOs multi-select
#
#  BUSINESS REQUIREMENTS:
#  - Process selected work orders from multiselect dialog
#  - Create related records with JSB -> WO relationship
#  - Called from tmg.webclient.beans.tmg_jsb.TMG_SelectRelWOsBean
#
#  TR REFERENCES: PPM 39919
#
################################################################################

from psdi.mbo import MboConstants

# Get selected WO set from scriptVariables
tmg_selectedWOSet = None
if 'selectedWOSet' in scriptVariables:
    tmg_selectedWOSet = scriptVariables['selectedWOSet']

if not tmg_selectedWOSet:
    scriptVariables['result'] = False
else:
    resultsize = len(tmg_selectedWOSet.getSelection())
    
    if resultsize == 0:
        scriptVariables['result'] = False
    else:
        tmg_selectedWOSet.resetWithSelection()
        relatedRecSet = mbo.getMboSet("TMG_RELATEDWO")
        
        try:
            # Process selected WO records - create related records
            selectedWO = tmg_selectedWOSet.getMbo(0)
            i = 0
            
            while selectedWO:
                relatedRec = relatedRecSet.add()
                relatedRec.setValue("class", "JSB",
                    MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION)
                relatedRec.setValue("recordkey", mbo.getString("tmg_jsbnum"),
                    MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION)
                relatedRec.setValue("siteid", mbo.getString("siteid"),
                    MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION)
                relatedRec.setValue("orgid", mbo.getString("orgid"),
                    MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION)
                relatedRec.setValue("relatedrecclass", "WORKORDER",
                    MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION)
                relatedRec.setValue("relatedreckey", selectedWO.getString("wonum"),
                    MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION)
                relatedRec.setValue("relatedrecsiteid", selectedWO.getString("siteid"),
                    MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION)
                relatedRec.setValue("relatedrecorgid", selectedWO.getString("orgid"),
                    MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION)
                relatedRec.setValue("relatetype", "RELATED",
                    MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION)
                
                i += 1
                selectedWO = tmg_selectedWOSet.getMbo(i)
            
            scriptVariables['result'] = True
        
        finally:
            relatedRecSet.close()

scriptConfig = {
    "autoscript": "TMG_JSB.ACT.ADDRELATEDRECWOS",
    "description": "Process related work orders multiselect dialog",
    "version": "1.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [{
        "launchPointName": "TMG_JSB_ACT_ADDRELATEDRECWOS",
        "launchPointType": "ACTION",
        "objectName": "TMG_JSB",
        "action": "ADDRELATEDRECWOS",
        "active": True,
        "description": "Add selected work orders as related records to JSB"
    }],
    "scriptVariables": [
        {
            "varName": "selectedWOSet",
            "varBindingType": "INPARAM",
            "varBindingValue": "selectedWOSet",
            "varType": "MBOSET"
        },
        {
            "varName": "result",
            "varBindingType": "OUTPARAM",
            "varBindingValue": "result",
            "varType": "YORN"
        }
    ]
}
