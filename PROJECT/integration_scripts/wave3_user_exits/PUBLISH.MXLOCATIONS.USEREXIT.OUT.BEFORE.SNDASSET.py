# ==============================================================================
# SCRIPT:          TMG_SNDASSET_LOCATIONS_USEREXIT
# LP:              N/A (Name-based integration binding)
# OBJECT:          LOCATIONS (Publish Channel UserExit)
# DESCRIPTION:     Trigger asset event when changes to TMG_SPECIALINDLOCS,
#                  ASSET, or LOCATIONS objects from the Locations application.
#                  Iterates through ACTIVEASSET related records and exports
#                  each one via TMG_PC_MXASSET. Always throws SKIP_TRANSACTION.
#
# CONVERTED FROM:  tmg.iface.app.locations.TMG_SndAsset_LocationsUserExit
#
# ORIGINAL HISTORY:
# CHG DATE   DEV NTID   DESCRIPTION
# --------   --------   ---------------------------------------------------------
# 20151130   X2GPARAS   Created
#
# CONVERSION HISTORY:
# CHG DATE   DEV NTID   DESCRIPTION
# --------   --------   ---------------------------------------------------------
# 20260226   SPIDERMAN  Converted from Java to Jython automation script for MAS 9
#
# PWC REVIEW: Pending
# ==============================================================================

# --- Imports ---
from psdi.iface.mic import MicUtil
from psdi.iface.mic import MicServiceRemote
from psdi.iface.proc import ControlsCache
from psdi.server import MXServer
from psdi.util import MXApplicationException
from java.util import ArrayList

# --- Logger and Constants ---
logger = MicUtil.INTEGRATIONLOGGER
class_name = "TMG_SNDASSET_LOCATIONS_USEREXIT"

# --- Export Configuration ---
EXT_SYS_NAME = "TMG_BT_SndAsset"
IFACE_NAME = "TMG_PC_MXASSET"


def trigger_assets(data):
    # Find assets for a given Location and trigger an outbound Asset transaction
    # for each active asset via MicServiceRemote.exportData().
    #
    # Args:
    #   data: StructureData (erData) - the outbound external record data

    if logger.isDebugEnabled():
        logger.debug(class_name + ": Entering trigger_assets()")

    asset_mbo_set = None

    try:
        current_mbo = data.getCurrentMbo()
        if current_mbo is not None:
            asset_mbo_set = current_mbo.getMboSet("ACTIVEASSET")
            if logger.isDebugEnabled():
                logger.debug(class_name + ": Retrieved ACTIVEASSET MboSet from current MBO")
        else:
            if logger.isDebugEnabled():
                logger.debug(class_name + ": getCurrentMbo() returned null - no assets to trigger")
            return

        if asset_mbo_set is not None and not asset_mbo_set.isEmpty():
            m = 0
            while asset_mbo_set.getMbo(m) is not None:
                asset_mbo = asset_mbo_set.getMbo(m)
                if asset_mbo is not None:
                    asset_id = asset_mbo.getInt("ASSETID")
                    where_clause = "ASSETID='" + str(asset_id) + "'"
                    if logger.isDebugEnabled():
                        logger.debug(class_name + ": Exporting asset [" + str(m) + "] ASSETID=" + str(asset_id))

                    mic_service = MXServer.getMXServer().lookup("MIC")
                    mic_service.exportData(IFACE_NAME, EXT_SYS_NAME, where_clause, userInfo, 1)

                    if logger.isDebugEnabled():
                        logger.debug(class_name + ": Export completed for ASSETID=" + str(asset_id))
                    m += 1
        else:
            if logger.isDebugEnabled():
                logger.debug(class_name + ": ACTIVEASSET MboSet is empty - no assets to export")

    finally:
        if asset_mbo_set is not None:
            asset_mbo_set.close()
            if logger.isDebugEnabled():
                logger.debug(class_name + ": Closed asset_mbo_set")

    if logger.isDebugEnabled():
        logger.debug(class_name + ": Exiting trigger_assets()")


# ==============================================================================
# MAIN SCRIPT EXECUTION
# ==============================================================================
# This is a UserExit outbound script (setUserValueOut equivalent).
# Implicit variables available in Publish Channel User Exit scripts:
#   erData    - StructureData for the external (outbound) record
#   irData    - StructureData for the internal record
#   userInfo  - UserInfo object for the current user
#   extSystem - String name of the external system
#   ifaceName - String name of the publish channel
# ==============================================================================

if logger.isDebugEnabled():
    logger.debug(class_name + ": Entering setUserValueOut (main execution)")

try:
    erData.breakData()
    if logger.isDebugEnabled():
        logger.debug(class_name + ": erData.breakData() completed")

    # Skip non-ORG1 transactions
    org_id = erData.getCurrentDataAsString("ORGID")
    if logger.isDebugEnabled():
        logger.debug(class_name + ": ORGID = '" + str(org_id) + "'")

    if org_id != "ORG1":
        if logger.isDebugEnabled():
            logger.debug(class_name + ": Skipping Non ORG1 transactions right away")
        raise MXApplicationException("iface", "SKIP_TRANSACTION")

    trigger_assets_flag = False

    # Get TMG_LSNDFIELDLIST from ControlsCache
    l_snd_field_list = ControlsCache.getInstance().getListControl(EXT_SYS_NAME, "TMG_LSNDFIELDLIST")
    if logger.isDebugEnabled():
        logger.debug(class_name + ": TMG_LSNDFIELDLIST size = " + str(l_snd_field_list.size()))

    locations_attr_list = ArrayList()

    for i in range(l_snd_field_list.size()):
        s_list_item = str(l_snd_field_list.get(i))
        if logger.isDebugEnabled():
            logger.debug(class_name + ": sListItem[" + str(i) + "] = '" + s_list_item + "'")

        if s_list_item is not None and len(s_list_item) > 0:
            control_val_array = s_list_item.split("\\.")
            if control_val_array is not None and len(control_val_array) <= 2:
                obj_name = control_val_array[0].strip()
                attr_name = control_val_array[1].strip()
                if obj_name == "LOCATIONS":
                    locations_attr_list.add(attr_name)
                    if logger.isDebugEnabled():
                        logger.debug(class_name + ": Added LOCATIONS attribute '" + attr_name + "' to check list")

    if logger.isDebugEnabled():
        logger.debug(class_name + ": LOCATIONS attributes to check = " + str(locations_attr_list.size()))

    # Check if any LOCATIONS fields changed
    for j in range(locations_attr_list.size()):
        if not trigger_assets_flag:
            attr = locations_attr_list.get(j)
            if erData.isCurrentDataChanged(attr):
                trigger_assets_flag = True
                if logger.isDebugEnabled():
                    logger.debug(class_name + ": LOCATIONS field '" + str(attr) + "' changed - setting triggerAssets=True")
                break

    if logger.isDebugEnabled():
        logger.debug(class_name + ": After locations fields check triggerAssets = " + str(trigger_assets_flag))

    # Check TMG_SPECIALINDLOCS for DIGITAL/CDA if not already triggered
    if not trigger_assets_flag:
        special_ind_mbo_set = None
        try:
            current_mbo = erData.getCurrentMbo()
            if current_mbo is not None:
                special_ind_mbo_set = current_mbo.getMboSet("TMG_LOC_SC_SPECIALINDLOCS")

            if special_ind_mbo_set is not None and special_ind_mbo_set.toBeSaved():
                special_ind_locs = erData.getChildrenData("TMG_SPECIALINDLOCS")
                if special_ind_locs is not None and special_ind_locs.size() > 0:
                    for i in range(special_ind_locs.size()):
                        if not trigger_assets_flag:
                            erData.setAsCurrent(special_ind_locs, i)
                            scsiid = erData.getCurrentDataAsString("TMG_SIID")
                            if logger.isDebugEnabled():
                                logger.debug(class_name + ": TMG_SIID value = '" + str(scsiid) + "'")
                            if scsiid == "DIGITAL" or scsiid == "CDA":
                                if logger.isDebugEnabled():
                                    logger.debug(class_name + ": TMG_SPECIALINDLOCS record is CDA/DIGITAL - setting triggerAssets=True")
                                trigger_assets_flag = True
                                break
                    erData.setParentAsCurrent()
            else:
                if logger.isDebugEnabled():
                    logger.debug(class_name + ": TMG_LOC_SC_SPECIALINDLOCS has nothing to save or is null")

        finally:
            if special_ind_mbo_set is not None:
                special_ind_mbo_set.close()
                if logger.isDebugEnabled():
                    logger.debug(class_name + ": Closed special_ind_mbo_set")

        if logger.isDebugEnabled():
            logger.debug(class_name + ": After Special Loc Indicators check triggerAssets = " + str(trigger_assets_flag))

    # Export Assets if triggered
    if trigger_assets_flag:
        if logger.isDebugEnabled():
            logger.debug(class_name + ": triggerAssets is True - calling trigger_assets()")
        trigger_assets(erData)
    else:
        if logger.isDebugEnabled():
            logger.debug(class_name + ": triggerAssets is False - no asset export needed")

    # Always skip the transaction at end
    if logger.isDebugEnabled():
        logger.debug(class_name + ": Throwing SKIP_TRANSACTION (always skips)")
    raise MXApplicationException("iface", "SKIP_TRANSACTION")

except MXApplicationException:
    raise
except Exception, e:
    logger.error(class_name + ": Error in setUserValueOut: " + str(e))
    raise

if logger.isDebugEnabled():
    logger.debug(class_name + ": Leaving setUserValueOut (main execution)")


# ==============================================================================
# SCRIPT CONFIGURATION (Reference Only - Not Executed)
# ==============================================================================
scriptConfig = {
    "autoscript": "TMG_SNDASSET_LOCATIONS_USEREXIT",
    "description": "Trigger asset export when LOCATIONS fields or TMG_SPECIALINDLOCS DIGITAL/CDA change, always skips",
    "version": "1.0",
    "active": True,
    "logLevel": "DEBUG"
}
