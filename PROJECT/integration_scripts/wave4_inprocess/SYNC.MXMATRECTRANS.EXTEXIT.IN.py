# ==============================================================================
# SCRIPT:          TMG_SNDISSXFERS_MATRECTRANS_INPROCESS
# LP:              N/A (Name-based integration binding)
# OBJECT:          MATRECTRANS (Enterprise Service InProcess)
# DESCRIPTION:     SendIssuesTransfers MATRECTRANS inbound processing:
#                  1) Validates FROMSTORELOC/FROMSITEID combination exists
#                  2) Creates MATRECTRANSOUT transfer MBO via LOCATIONS relationship
#                  3) Maps 25+ fields from inbound structure to transfer record
#
# CONVERTED FROM:  tmg.iface.app.inventory.TMG_SndIssXfers_MatrectransInProcess
#
# ORIGINAL HISTORY:
# CHG DATE   DEV NTID   DESCRIPTION
# --------   --------   ---------------------------------------------------------
# 20090409   X2CJCOUR   Created
# 20110802   X2MANORT   Added debugging to track down difficult problem
# 20130620   X2KMOHAN   Updated MX 7.5 Upgrade and Rename
# 20130708   JJPEABOD   Updated comments, formatting, removed debug statements
# 20130905   X2SCHOUD   Modified the createMboSet() method
# 20151005   X2GPARAS   ALM 4321: Correct SendIssuesTransfers class file names
# 20151005   X2GPARAS   ALM 3048: SendIssuesTransfers Code Review Cleanup items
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
from psdi.util import MXApplicationException
from psdi.mbo import MboConstants
from psdi.mbo import SqlFormat

# --- Logger and Constants ---
logger = MicUtil.INTEGRATIONLOGGER
class_name = "TMG_SNDISSXFERS_MATRECTRANS_INPROCESS"
NOACCESSCHECK = MboConstants.NOACCESSCHECK


def create_mbo_set(is_primary_mbo, parent_mbo):
    # Creates MATRECTRANSOUT transfer MBO set. Validates that the
    # FROMSTORELOC/FROMSITEID combination exists in LOCATIONS table,
    # then creates a new transfer record with 25+ field mappings
    # from the inbound structure data.
    #
    # Args:
    #   is_primary_mbo: boolean - True if this is the primary MBO
    #   parent_mbo: MboRemote - the parent MBO
    #
    # Returns:
    #   MboSetRemote - the transfer MBO set
    #
    # Uses implicit variables: struc, userInfo

    if logger.isDebugEnabled():
        logger.debug(class_name + ": Entering create_mbo_set()")

    struc.breakData()

    if not is_primary_mbo:
        if logger.isDebugEnabled():
            logger.debug(class_name + ": Not primary MBO, returning None")
        return None

    location_set = None

    if logger.isDebugEnabled():
        logger.debug(class_name + ": FROMSTORELOC=" + str(struc.getCurrentData("FROMSTORELOC")))
        logger.debug(class_name + ": FROMSITEID=" + str(struc.getCurrentData("FROMSITEID")))

    try:
        location_set = MXServer.getMXServer().getMboSet("LOCATIONS", userInfo)
        sqf = SqlFormat(userInfo, "location = :1 and siteid = :2")
        sqf.setObject(1, "LOCATIONS", "LOCATION", struc.getCurrentData("FROMSTORELOC"))
        sqf.setObject(2, "LOCATIONS", "SITEID", struc.getCurrentData("FROMSITEID"))
        location_set.setWhere(sqf.format())

        if logger.isDebugEnabled():
            logger.debug(class_name + ": Find FROMSTORELOC and SITEID combo where " + str(location_set.getWhere()))

        loc = location_set.moveFirst()

        # Validate FROMSTORELOC and SITEID combo exists
        if location_set.isEmpty():
            location_set.close()
            if logger.isDebugEnabled():
                logger.debug(class_name + ": FROMSTORELOC/SITEID combo does not exist - throwing error")
            raise MXApplicationException("locations", "invalidlocation")

        location_set.close()

        # Create MATRECTRANSOUT transfer via LOCATIONS relationship
        transfer_set = loc.getMboSet("MATRECTRANSOUT")
        transfer_mbo = transfer_set.add()

        if logger.isDebugEnabled():
            logger.debug(class_name + ": Setting transfer MBO field values")

        # Map all fields from inbound structure to transfer MBO
        transfer_mbo.setValue("ITEMNUM", struc.getCurrentData("ITEMNUM"), NOACCESSCHECK)
        transfer_mbo.setValue("TRANSDATE", struc.getCurrentData("TRANSDATE"), NOACCESSCHECK)
        transfer_mbo.setValue("ACTUALDATE", struc.getCurrentData("ACTUALDATE"), NOACCESSCHECK)
        transfer_mbo.setValue("QUANTITY", struc.getCurrentData("QUANTITY"), NOACCESSCHECK)
        transfer_mbo.setValue("RECEIVEDUNIT", struc.getCurrentData("RECEIVEDUNIT"), NOACCESSCHECK)
        transfer_mbo.setValue("ISSUETYPE", struc.getCurrentData("ISSUETYPE"), NOACCESSCHECK)
        transfer_mbo.setValue("PONUM", struc.getCurrentData("PONUM"), NOACCESSCHECK)
        transfer_mbo.setValue("POLINENUM", struc.getCurrentData("POLINENUM"), NOACCESSCHECK)
        transfer_mbo.setValue("CURRENCYCODE", struc.getCurrentData("CURRENCYCODE"), NOACCESSCHECK)
        transfer_mbo.setValue("FROMSTORELOC", struc.getCurrentData("FROMSTORELOC"), NOACCESSCHECK)
        transfer_mbo.setValue("FROMBIN", struc.getCurrentData("FROMBIN"), NOACCESSCHECK)
        transfer_mbo.setValue("PRORATED", struc.getCurrentData("PRORATED"), NOACCESSCHECK)
        transfer_mbo.setValue("ORGID", struc.getCurrentData("ORGID"), NOACCESSCHECK)
        transfer_mbo.setValue("SITEID", struc.getCurrentData("SITEID"), NOACCESSCHECK)
        transfer_mbo.setValue("LINETYPE", struc.getCurrentData("LINETYPE"), NOACCESSCHECK)
        transfer_mbo.setValue("COURIER", struc.getCurrentData("COURIER"), NOACCESSCHECK)
        transfer_mbo.setValue("CONVERSION", struc.getCurrentData("CONVERSION"), NOACCESSCHECK)
        transfer_mbo.setValue("UNITCOST", struc.getCurrentData("UNITCOST"), NOACCESSCHECK)
        transfer_mbo.setValue("REJECTQTY", struc.getCurrentData("REJECTQTY"), NOACCESSCHECK)
        transfer_mbo.setValue("ENTERBY", struc.getCurrentData("ENTERBY"), NOACCESSCHECK)
        transfer_mbo.setValue("OUTSIDE", struc.getCurrentData("OUTSIDE"), NOACCESSCHECK)
        transfer_mbo.setValue("ISSUE", struc.getCurrentData("ISSUE"), NOACCESSCHECK)
        transfer_mbo.setValue("SENDERSYSID", struc.getCurrentData("SENDERSYSID"), NOACCESSCHECK)
        transfer_mbo.setValue("COSTINFO", struc.getCurrentData("COSTINFO"), NOACCESSCHECK)
        transfer_mbo.setValue("ENTEREDASTASK", struc.getCurrentData("ENTEREDASTASK"), NOACCESSCHECK)
        transfer_mbo.setValue("FROMSITEID", struc.getCurrentData("FROMSITEID"), NOACCESSCHECK)

        if logger.isDebugEnabled():
            logger.debug(class_name + ": Transfer MBO field values set successfully")
            logger.debug(class_name + ": Leaving create_mbo_set()")

        return transfer_set

    except MXApplicationException, mxe:
        raise
    except Exception, e:
        logger.error(class_name + ": Error in create_mbo_set: " + str(e))
        raise


# ==============================================================================
# MAIN SCRIPT EXECUTION
# ==============================================================================
# This is an InProcess script (createMboSet override).
# Implicit variables available in Enterprise Service InProcess scripts:
#   struc       - StructureData for the inbound record
#   primaryMbo  - The primary MBO being processed
#   mboSet      - The MBO set being processed
#   userInfo    - UserInfo for the current integration user
#   tableName   - The target table name
#   mbo         - The current MBO being processed
# ==============================================================================

if logger.isDebugEnabled():
    logger.debug(class_name + ": Entering main execution (InProcess)")

try:
    # The createMboSet override is the main logic for this InProcess script.
    # It validates locations and creates the MATRECTRANSOUT transfer record.
    result_set = create_mbo_set(True, None)

except MXApplicationException, mxe:
    error_group = str(mxe.getErrorGroup()) if mxe.getErrorGroup() is not None else "unknown"
    error_key = str(mxe.getErrorKey()) if mxe.getErrorKey() is not None else "unknown"
    if logger.isDebugEnabled():
        logger.debug(class_name + ": MXApplicationException - group='" + error_group + "', key='" + error_key + "'")
    raise

except Exception, e:
    logger.error(class_name + ": Unexpected error: " + str(e))
    raise

if logger.isDebugEnabled():
    logger.debug(class_name + ": Exiting main execution (InProcess)")


# ==============================================================================
# SCRIPT CONFIGURATION (Reference Only - Not Executed)
# ==============================================================================
# Integration scripts bind by NAME CONVENTION, NOT via launch points.
#
# SETUP INSTRUCTIONS:
# 1. Go to: Automation Scripts > Create > Script for Integration
# 2. Component: Enterprise Service
# 3. Name: TMG_SndIssXfers (or the appropriate Enterprise Service name)
# 4. Processing Point: InProcess (createMboSet)
# 5. Object Structure: MXMATRECTRANS
# 6. Script Language: Python
# 7. Paste this script
#
# NOTE: This script replaces the Java class
# tmg.iface.app.inventory.TMG_SndIssXfers_MatrectransInProcess
# which extended MicSetIn and implemented MboConstants.
#
# The original Java code used transferSet.setValue() on the MboSet directly.
# In Jython, we use transfer_mbo.setValue() on the added MBO record.
# ==============================================================================
scriptConfig = {
    "autoscript": "TMG_SNDISSXFERS_MATRECTRANS_INPROCESS",
    "description": "SendIssuesTransfers MATRECTRANS inbound - validates locations, creates transfer with 25+ field mappings",
    "version": "1.0",
    "active": True,
    "logLevel": "DEBUG"
}
