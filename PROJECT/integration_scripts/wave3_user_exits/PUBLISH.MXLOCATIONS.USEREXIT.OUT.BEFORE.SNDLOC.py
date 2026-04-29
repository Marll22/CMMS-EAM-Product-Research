# ==============================================================================
# SCRIPT:          TMG_SNDLOC_LOCATIONS_USEREXIT
# LP:              N/A (Name-based integration binding)
# OBJECT:          LOCATIONS (Publish Channel UserExit)
# DESCRIPTION:     Sets TMG_DEEPLINK URL in outbound Locations transaction.
#                  Queries MAXPROPVALUE for mxe.hostname and builds a deep
#                  link URL using the LOCATIONSID. This script uses the
#                  two-parameter setUserValueOut signature (irData, erData).
#
# CONVERTED FROM:  tmg.iface.app.locations.TMG_SndLoc_LocationsUserExit
#
# ORIGINAL HISTORY:
# CHG DATE   DEV NTID   DESCRIPTION
# --------   --------   ---------------------------------------------------------
# 20140317   X2SCHOUD   MX 7.5 Upgrade: Created
# 20140515   X2SCHOUD   Corrected the value of locUrl.
# 20141027   X2SCHOUD   ALM3495: Correct the TMG_DEEPLINK value.
# 20201008   X2AKATUK   PPM42327: Class has been updated with WNEXUS instead of EB.
# 20201130   X2CJCOUR   PPM42327: Update to remove check for WNEXUS.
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
from psdi.server import MXServer

# --- Logger and Constants ---
logger = MicUtil.INTEGRATIONLOGGER
class_name = "TMG_SNDLOC_LOCATIONS_USEREXIT"


# ==============================================================================
# MAIN SCRIPT EXECUTION
# ==============================================================================
# This is a UserExit outbound script (setUserValueOut with TWO StructureData params).
# Implicit variables available in Publish Channel User Exit scripts:
#   erData    - StructureData for the external (outbound) record
#   irData    - StructureData for the internal record (read-only reference)
#   userInfo  - UserInfo object for the current user
#   extSystem - String name of the external system
#   ifaceName - String name of the publish channel
# NOTE: This script operates on erData (outbound) and reads from erData.
#       Both irData and erData are available as implicit variables.
# ==============================================================================

if logger.isDebugEnabled():
    logger.debug(class_name + ": Entering setUserValueOut (main execution)")

max_prop_val_set = None

try:
    # Read TMG_LOCOWNER from erData
    loc_owner = erData.getCurrentDataAsString("TMG_LOCOWNER")
    if logger.isDebugEnabled():
        logger.debug(class_name + ": TMG_LOCOWNER = '" + str(loc_owner) + "'")

    loc_url = None

    try:
        max_prop_val_set = MXServer.getMXServer().getMboSet("MAXPROPVALUE", userInfo)
        if logger.isDebugEnabled():
            logger.debug(class_name + ": Retrieved MAXPROPVALUE MboSet")

        if not max_prop_val_set.isEmpty():
            max_prop_val_set.setWhere("propname = 'mxe.hostname'")
            max_prop_val_set.reset()

            if not max_prop_val_set.isEmpty():
                prop_value = max_prop_val_set.getMbo(0).getString("propvalue")
                if logger.isDebugEnabled():
                    logger.debug(class_name + ": mxe.hostname propvalue = '" + str(prop_value) + "'")

                if prop_value is not None and len(prop_value) > 0:
                    locations_id = erData.getCurrentDataAsString("LOCATIONSID")
                    loc_url = "https://" + str(prop_value) + "/maximo/ui/maximo.jsp?event=loadapp&value=pluslocat&uniqueid=" + str(locations_id)
                    erData.setCurrentData("TMG_DEEPLINK", loc_url)
                    if logger.isDebugEnabled():
                        logger.debug(class_name + ": Set TMG_DEEPLINK = '" + str(loc_url) + "'")
                else:
                    if logger.isDebugEnabled():
                        logger.debug(class_name + ": mxe.hostname propvalue is null or empty - TMG_DEEPLINK not set")
            else:
                if logger.isDebugEnabled():
                    logger.debug(class_name + ": No MAXPROPVALUE found with propname='mxe.hostname' after where clause")
        else:
            if logger.isDebugEnabled():
                logger.debug(class_name + ": MAXPROPVALUE MboSet is empty")

        if logger.isDebugEnabled():
            logger.debug(class_name + ": locUrl = '" + str(loc_url) + "'")

    finally:
        if max_prop_val_set is not None:
            max_prop_val_set.close()
            if logger.isDebugEnabled():
                logger.debug(class_name + ": Closed max_prop_val_set")

except Exception, e:
    logger.error(class_name + ": Error in setUserValueOut: " + str(e))
    raise

if logger.isDebugEnabled():
    logger.debug(class_name + ": Leaving setUserValueOut (main execution)")


# ==============================================================================
# SCRIPT CONFIGURATION (Reference Only - Not Executed)
# ==============================================================================
scriptConfig = {
    "autoscript": "TMG_SNDLOC_LOCATIONS_USEREXIT",
    "description": "Sets TMG_DEEPLINK URL in outbound Locations transaction using mxe.hostname",
    "version": "1.0",
    "active": True,
    "logLevel": "DEBUG"
}
