################################################################################
# Script:
# Object Launch Point - SAVE (beforeSave)
#
# Launch Point: INVTRANS.OBJ.BEFORESAVE
# Object: INVTRANS
#
# Author: Converted from Java MBO TMG_InvTrans
#
# Revision:
# Date        User                        Comment
# ----------  --------------------------  ---------------------------------------
# 2025-12-08  Automation                  Converted from TMG_InvTrans.java appValidate() method
#                                         Populate POET values for FERC subsidiaries
#
# PWC Review:
# - Convert to AutoScript: Completed
# - Complexity: Simple
# - Status: Converted to Python automation script
# - Business Area: Inventory Management
#
################################################################################
#
# DESCRIPTION:
#   Handles INVTRANS validation before save. Populates POET (Project/Org/Entity/Task)
#   values for inventory adjustment transactions based on FERC subsidiary validation.
#
# BUSINESS REQUIREMENTS:
#   - Only process new records (toBeAdded)
#   - Only for adjustment transaction types (CURBALADJ, RECBALADJ, AVGCSTADJ)
#   - Validate GL debit account against FERC subsidiary domain
#   - Populate credito/debito/credite/debite fields from site defaults
#   - Set tmg_debite based on FERC project status (000=FERC, MMN=non-FERC)
#   - Uses NOACCESSCHECK | NOVALIDATION_AND_NOACTION for performance
#
# CONVERTED FROM: tmg.app.inventory.TMG_InvTrans.appValidate()
#   Original: Java MBO appValidate() and helper methods
#   Dependencies: TMG_POETValidation (not directly used in Python)
#
################################################################################

from psdi.util.logging import MXLoggerFactory
from psdi.mbo import MboConstants
from psdi.mbo import SqlFormat
from psdi.mbo import GLFormat

# Initialize logger
logger = MXLoggerFactory.getLogger("maximo.application.INVTRANS")
className = "invtrans.obj.beforesave"


def is_project_for_ferc(glaccount, orgid):
    """
    Check if the GL account is for a FERC subsidiary project.
    
    Args:
        glaccount: GL account string
        orgid: Organization ID
        
    Returns:
        Boolean indicating if project is FERC subsidiary
    """
    is_project_for_ferc = False
    
    try:
        # Parse GL account to get FERC component
        gl_account = GLFormat(glaccount, orgid)
        comp = gl_account.getSegments()
        
        if comp and len(comp) > 0:
            ferc = comp[0]
            
            if ferc and len(ferc) > 0:
                # Check against FERC subsidiary domain
                sqlformat = SqlFormat(mbo, "domainid = 'TMG_STKINVFERCSUBS' and value = :1")
                sqlformat.setObject(1, "ALNDOMAIN", "value", ferc)
                
                tmg_ferc = mbo.getMboSet("$ALNDOMAIN", "ALNDOMAIN", sqlformat.format())
                try:
                    if not tmg_ferc.isEmpty():
                        is_project_for_ferc = True
                finally:
                    tmg_ferc.close()
    
    except Exception as e:
        logger.error(className + ": Error checking FERC project status", e)
    
    return is_project_for_ferc


def populate_poet_values():
    """
    Populate POET (Project/Org/Entity/Task) values for adjustment transactions.
    
    Business Rules:
    - Only for new records of type CURBALADJ, RECBALADJ, or AVGCSTADJ
    - Get site defaults for charge/material departments
    - Set tmg_debite based on FERC project validation (000 or MMN)
    - Set tmg_credite to MIA
    """
    try:
        # Only process new adjustment transaction records
        transtype = mbo.getString("TRANSTYPE").upper()
        
        if (mbo.toBeAdded() and 
            transtype in ["CURBALADJ", "RECBALADJ", "AVGCSTADJ"]):
            
            logger.debug(className + ": Populating POET values for " + transtype)
            
            # Check if GL debit account is for FERC subsidiary
            is_ferc = is_project_for_ferc(mbo.getString("gldebitacct"), mbo.getString("orgid"))
            
            # Get site defaults
            siteMboSet = mbo.getMboSet("TMG_SITE")
            try:
                if not siteMboSet.isEmpty():
                    siteMbo = siteMboSet.getMbo(0)
                    
                    # Set credito (charge department) values
                    mbo.setValue("tmg_credito", siteMbo.getString("tmg_chargedept"),
                        MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION)
                    mbo.setValue("tmg_creditodesc", siteMbo.getString("tmg_chargedeptdesc"),
                        MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION)
                    
                    # Set debito (material department) values
                    mbo.setValue("tmg_debito", siteMbo.getString("tmg_materialdept"),
                        MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION)
                    mbo.setValue("tmg_debitodesc", siteMbo.getString("tmg_materialdeptdesc"),
                        MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION)
                    
                    # Set entity codes based on FERC status
                    if is_ferc:
                        mbo.setValue("tmg_debite", "000",
                            MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION)
                    else:
                        mbo.setValue("tmg_debite", "MMN",
                            MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION)
                    
                    # Set credit entity
                    mbo.setValue("tmg_credite", "MIA",
                        MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION)
                    
                    logger.debug(className + ": POET values populated successfully (FERC: " + str(is_ferc) + ")")
            
            finally:
                siteMboSet.close()
    
    except Exception as e:
        logger.error(className + ": Error populating POET values", e)
        raise


# ==========================================================================================
# MAIN EXECUTION
# ==========================================================================================

try:
    # Populate POET values for adjustment transactions
    populate_poet_values()
    
    logger.debug(className + ": INVTRANS validation completed successfully")

except Exception as e:
    logger.error(className + ": Error in INVTRANS validation", e)
    raise


# ==========================================================================================
# SCRIPT CONFIGURATION
# ==========================================================================================
scriptConfig = {
    "autoscript": "INVTRANS.OBJ.BEFORESAVE",
    "description": "INVTRANS before save - Populate POET values for FERC subsidiaries",
    "version": "1.0.0",
    "active": True,
    "logLevel": "DEBUG",
    "scriptLaunchPoints": [
        {
            "launchPointName": "INVTRANS_OBJ_BEFORESAVE",
            "launchPointType": "OBJECT",
            "active": True,
            "description": "Populate POET values for inventory adjustment transactions",
            "objectName": "INVTRANS",
            "save": True,
            "add": True,
            "update": True,
            "delete": False,
            "beforeSave": True
        }
    ]
}
