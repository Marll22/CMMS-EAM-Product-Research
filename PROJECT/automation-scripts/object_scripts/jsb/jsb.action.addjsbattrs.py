################################################################################
#
#  SCRIPT:  jsb.action.addjsbattrs.py
#
#  DESCRIPTION:  Process JSB attributes multiselect dialog. Creates JSB
#                Attributes records for selected attributes.
#
#  PWC Review:
#  - Convert to AutoScript: Yes
#  - Complexity: Simple
#  - Status: Converted to Python automation script
#  - Business Area: Job Safety Briefing (JSB)
#  - Conversion Date: 2025-12-08
#
#  REVISION HISTORY:
#  - 2025-12-08: Python conversion from TMG_Jsb.java addJsbAttrs()
#  - Java History:
#    * 2019-08-21 MarkF: PPM 39919 - Process attributes multi-select
#
#  BUSINESS REQUIREMENTS:
#  - Process selected attributes from multiselect dialog
#  - Create JSB Attributes records for selected items
#  - Called from tmg.webclient.beans.tmg_jsb.TMG_SelectHazardsBean
#
#  TR REFERENCES: PPM 39919
#
################################################################################

from psdi.mbo import MboConstants

# Get selected attribute set from scriptVariables
tmg_selectedAttrSet = None
if 'selectedAttrSet' in scriptVariables:
    tmg_selectedAttrSet = scriptVariables['selectedAttrSet']

if not tmg_selectedAttrSet:
    scriptVariables['result'] = False
else:
    resultsize = len(tmg_selectedAttrSet.getSelection())
    
    if resultsize == 0:
        scriptVariables['result'] = False
    else:
        tmg_selectedAttrSet.resetWithSelection()
        jsbAttrSet = mbo.getMboSet("TMG_JSBATTRS")
        
        try:
            # Process selected records - create JSB Attribute records
            selectedAttr = tmg_selectedAttrSet.getMbo(0)
            i = 0
            
            while selectedAttr:
                jsbAttr = jsbAttrSet.add()
                jsbAttr.setValue("tmg_jsbnum", mbo.getString("tmg_jsbnum"),
                    MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION)
                jsbAttr.setValue("siteid", mbo.getString("siteid"),
                    MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION)
                jsbAttr.setValue("orgid", mbo.getString("orgid"),
                    MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION)
                jsbAttr.setValue("tmg_category", selectedAttr.getString("tmg_category"),
                    MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION)
                jsbAttr.setValue("tmg_jsbattr", selectedAttr.getString("tmg_jsbattr"),
                    MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION)
                
                i += 1
                selectedAttr = tmg_selectedAttrSet.getMbo(i)
            
            scriptVariables['result'] = True
        
        finally:
            jsbAttrSet.close()

scriptConfig = {
    "autoscript": "TMG_JSB.ACT.ADDJSBATTRS",
    "description": "Process JSB attributes multiselect dialog",
    "version": "1.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [{
        "launchPointName": "TMG_JSB_ACT_ADDJSBATTRS",
        "launchPointType": "ACTION",
        "objectName": "TMG_JSB",
        "action": "ADDJSBATTRS",
        "active": True,
        "description": "Add selected attributes to JSB"
    }],
    "scriptVariables": [
        {
            "varName": "selectedAttrSet",
            "varBindingType": "INPARAM",
            "varBindingValue": "selectedAttrSet",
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
