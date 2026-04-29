# ==========================================================================================
# TMG Services - Maximo Automation Script
# ==========================================================================================
# Script: TMG_PlusFldRelatedRecWonum - Permit Related Work Order Field Validator
# Launch Point: ATTRIBUTE on RELATEDRECORD.RELATEDRECWONUM (no events specified in Java)
# ==========================================================================================
#
# DESCRIPTION:
#   Customizes the application links (go-to menu) for related work order fields in permit
#   and ticket applications. Adds Quick Permit app to menu when permit context is detected,
#   and dynamically determines correct permit app (PLUSPERMIT vs PLUSQPERM) based on work
#   type class.
#
# BUSINESS REQUIREMENTS:
#   - Add PLUSQPERM (Quick Permits) to go-to menu when PLUSPERMIT is present
#   - For WOTRACK app with PERMIT class: Determine correct permit app by work type
#   - Support both standard permits (PLUSPERMIT) and quick permits (PLUSQPERM)
#   - Enhance navigation in ticket and related record applications
#
# CONVERTED FROM: tmg.plus.app.permit.TMG_PlusFldRelatedRecWonum
#   Original: 71 LOC (Medium complexity)
#   Created: 20151006 MarkF (ALM permits in tickets)
#   Updated: 20171023/20171103 MarkF (Quick permits support, close sets)
#
# ==========================================================================================
#
# NOTE: This validator customizes the getAppLink() method which is a Java-specific UI
#       navigation feature. In Jython automation scripts, we cannot directly modify the
#       go-to menu links as this requires UI framework integration not available in scripts.
#
#       The business logic can be preserved for reference, but the actual implementation
#       would need to be:
#       1. Configured in MAXATTRIBUTE.APPLINK or similar configuration table
#       2. Implemented as a custom UI component
#       3. Or handled through other Maximo configuration mechanisms
#
# ==========================================================================================

# This validator cannot be fully implemented as an automation script because:
# 1. getAppLink() is a UI navigation method not exposed to Jython scripts
# 2. Go-to menus are controlled by framework configuration, not runtime logic
# 3. No equivalent automation script events exist for menu customization
#
# RECOMMENDED IMPLEMENTATION:
# - Configure APPLINK relationships in database configuration
# - Use Maximo's built-in application link configuration mechanisms
# - Or implement as a custom UI extension/component

# For documentation purposes only - this logic cannot execute in automation script context
def get_permit_app_for_workorder(mbo):
    """
    Documentation of original Java logic for determining permit app.
    This cannot be called from an automation script - for reference only.
    
    Original Logic:
    1. If RELATEDRECWOCLASS = 'PERMIT', check work order's work type
    2. If work type class = 'QKPERM', use PLUSQPERM app
    3. Otherwise, use PLUSPERMIT app
    4. If PLUSPERMIT is in app list, add PLUSQPERM as well
    """
    
    wo_class = mbo.getString("RELATEDRECWOCLASS")
    
    if wo_class == "PERMIT":
        # Get the related work order
        wo_set = mbo.getMboSet("RELATEDRECWO")
        if not wo_set.isEmpty():
            wo_mbo = wo_set.getMbo(0)
            
            # Check work type class
            wt_set = wo_mbo.getMboSet("WORKTYPE")
            if not wt_set.isEmpty():
                wt_mbo = wt_set.getMbo(0)
                wt_class = wt_mbo.getString("tmg_worktypeclass")
                
                if wt_class == "QKPERM":
                    permit_app = "plusqperm"
                else:
                    permit_app = "pluspermit"
                
                wt_set.close()
            else:
                permit_app = "pluspermit"
            
            wo_set.close()
            return permit_app
    
    return "pluspermit"


# ==========================================================================================
# SCRIPT CONFIGURATION
# ==========================================================================================
scriptConfig = {
    "autoscript": "TMG.PLUSFLDRELATEDRECWONUM",
    "description": "Permit Related WO Field - Customizes go-to menu for permits (NOT IMPLEMENTABLE IN SCRIPT)",
    "version": "1.0",
    "active": False,  # Disabled - cannot be implemented as automation script
    "logLevel": "ERROR",
    "attributes": [
        {
            "object": "RELATEDRECORD",
            "attribute": "RELATEDRECWONUM",
            "events": []  # No events - this validator customizes UI navigation only
        }
    ],
    "references": {
        "extension": "Permit Navigation Enhancement",
        "javaClass": "tmg.plus.app.permit.TMG_PlusFldRelatedRecWonum",
        "priority": "Medium",
        "complexity": "Medium",
        "implementationNote": "UI navigation customization - requires configuration, not automation script",
        "alternativeApproach": "Configure APPLINK relationships or use UI customization"
    }
}
