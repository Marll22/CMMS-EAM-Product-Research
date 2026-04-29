# ==============================================================================
# SCRIPT:          TMG_IMPMM_INVENTORY_INPROCESS
# LP:              N/A (Name-based integration binding)
# OBJECT:          INVENTORY (Enterprise Service InProcess)
# DESCRIPTION:     Import MM inventory inbound processing:
#                  1) Verifies TMG_TRANSCODE (A or D) is present
#                  2) For transcode A: validates bin transfer conditions,
#                     captures current balance and avg cost
#                  3) Skips INVBALANCES MBO for transfer cases
#                  4) Creates MATRECTRANS transfer records for bin transfers
#
# CONVERTED FROM:  tmg.iface.app.inventory.TMG_ImpMM_InventoryInProcess
#
# ORIGINAL HISTORY:
# CHG DATE   DEV NTID   DESCRIPTION
# --------   --------   ---------------------------------------------------------
# 20100123   X2WDING    New for MM-I49/I50 - TR14800
# 20130421   X2CJCOUR   Updated MX 7.5 Upgrade and Rename
# 20140604   X2SCHOUD   Moved code from User Exit, fixed multi object structure
# 20140730   X2SCHOUD   Included code for a test case
# 20160818   X2SCHOUD   PPM32345: Redesigned the transfer process
# 20170927   X2CJCOUR   PPM33012: Ensure ORGID populated from MIF transaction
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
from psdi.iface.mos import MosConstants
from psdi.server import MXServer
from psdi.util import MXApplicationException
from psdi.util import MXMath
from psdi.mbo import MboConstants

# --- Logger and Constants ---
logger = MicUtil.INTEGRATIONLOGGER
class_name = "TMG_IMPMM_INVENTORY_INPROCESS"
NOACCESSCHECK = MboConstants.NOACCESSCHECK
READONLY = MboConstants.READONLY
DISCARDABLE = MboConstants.DISCARDABLE

# --- Module-Level State ---
mx_inv_bin = None
cur_bal = 0.0
unit_cost = 0.0


def set_current_field_flags_read_only(mat_rec_mbo, curr_action):
    # Overrides data protection flags on MATRECTRANS fields.
    #
    # Args:
    #   mat_rec_mbo: MboRemote - the material receipt transaction MBO
    #   curr_action: boolean - True to set readonly, False to clear

    if logger.isDebugEnabled():
        logger.debug(class_name + ": Entering set_current_field_flags_read_only()")

    mat_rec_mbo.setFieldFlag("TRANSDATE", READONLY, curr_action)
    mat_rec_mbo.setFieldFlag("QUANTITY", READONLY, curr_action)
    mat_rec_mbo.setFieldFlag("ISSUETYPE", READONLY, curr_action)
    mat_rec_mbo.setFieldFlag("CURRENCYCODE", READONLY, curr_action)
    mat_rec_mbo.setFieldFlag("PRORATED", READONLY, curr_action)
    mat_rec_mbo.setFieldFlag("COURIER", READONLY, curr_action)
    mat_rec_mbo.setFieldFlag("TOSTORELOC", READONLY, curr_action)
    mat_rec_mbo.setFieldFlag("LOCATION", READONLY, curr_action)
    mat_rec_mbo.setFieldFlag("UNITCOST", READONLY, curr_action)

    if logger.isDebugEnabled():
        logger.debug(class_name + ": Leaving set_current_field_flags_read_only()")


def create_transfers():
    # Creates a MATRECTRANS transfer record to move inventory from old bin
    # to new bin. Sets all required fields including item, site, cost,
    # quantity, and GL accounts.
    #
    # Uses implicit variables: primaryMbo, userInfo, struc, mxTrans
    # Uses module state: mx_inv_bin, cur_bal, unit_cost

    if logger.isDebugEnabled():
        logger.debug(class_name + ": Entering create_transfers()")

    mat_rec_mbo_set = None
    try:
        mat_rec_mbo_set = MXServer.getMXServer().getMboSet("MATRECTRANS", userInfo)
        mat_rec_mbo = mat_rec_mbo_set.add(11)
        mat_rec_mbo_set.setOwner(primaryMbo)

        set_current_field_flags_read_only(mat_rec_mbo, False)

        # Use getTranslator to get the external default value for TRANSFER issuetype
        mat_rec_mbo.setValue("issuetype", "TRANSFER", 2)
        mat_rec_mbo.setValue("itemnum", primaryMbo.getString("itemnum"))
        mat_rec_mbo.setValue("itemsetid", primaryMbo.getString("itemsetid"), 11)
        mat_rec_mbo.setValue("receivedunit", primaryMbo.getString("issueunit"), 11)
        mat_rec_mbo.setValue("consignment", primaryMbo.getBoolean("consignment"), 2)
        mat_rec_mbo.setValue("consvendor", primaryMbo.getString("consvendor"), 2)
        mat_rec_mbo.setValue("newsite", primaryMbo.getString("SITEID"), 11)
        mat_rec_mbo.setValue("fromsiteid", primaryMbo.getString("SITEID"), 11)
        mat_rec_mbo.setPropagateKeyFlag(False)
        mat_rec_mbo.setValue("siteid", primaryMbo.getString("SITEID"), 11)
        mat_rec_mbo.setValue("orgid", primaryMbo.getString("ORGID"), 11)
        mat_rec_mbo.setValue("prorated", 0, 11)
        mat_rec_mbo.setPropagateKeyFlag(True)
        mat_rec_mbo.setValue("fromstoreloc", primaryMbo.getString("LOCATION"), 11)
        mat_rec_mbo.setValue("frombin", mx_inv_bin, 11)
        mat_rec_mbo.setValue("tostoreloc", primaryMbo.getString("LOCATION"), 11)
        mat_rec_mbo.setValue("tobin", struc.getCurrentData("BINNUM"), 11)

        conversion_factor = 1.0
        mat_rec_mbo.setValue("conversion", conversion_factor, 11)
        mat_rec_mbo.setValue("fromlot", "", 11)
        mat_rec_mbo.setValue("tolot", "", 11)

        if conversion_factor > 0.0 and conversion_factor != 0.0:
            mat_rec_mbo.setValue("unitcost",
                MXMath.divide(unit_cost, conversion_factor), 2)
        else:
            mat_rec_mbo.setValue("unitcost", unit_cost, 2)

        mat_rec_mbo.setValue("currencyunitcost",
            mat_rec_mbo.getDouble("unitcost"), 2)
        mat_rec_mbo.setValue("actualcost",
            mat_rec_mbo.getDouble("unitcost"), 2)
        mat_rec_mbo.setValue("receiptquantity", cur_bal, 2)
        mat_rec_mbo.setValue("quantity", cur_bal * conversion_factor, 2)
        mat_rec_mbo.setValue("glcreditacct",
            primaryMbo.getString("CONTROLACC"), 2)
        mat_rec_mbo.setValue("gldebitacct",
            primaryMbo.getString("CONTROLACC"), 2)
        mat_rec_mbo.setValue("remark",
            "Created by TMG_BT_ImportMM integration", 2)
        mat_rec_mbo_set.setMXTransaction(mxTrans)

    finally:
        if mat_rec_mbo_set is not None:
            mat_rec_mbo_set.close()

    if logger.isDebugEnabled():
        logger.debug(class_name + ": Leaving create_transfers()")


def check_business_rules(mbo_set_param, table_name):
    # Validates inbound inventory data. For INVENTORY table: checks
    # TMG_TRANSCODE, validates item existence, handles bin transfer skip logic.
    # For INVBALANCES table: skips MBO if transfer already creates the record.
    #
    # Args:
    #   mbo_set_param: MboSetRemote - the inbound MBO set
    #   table_name: String - the target table name
    #
    # Returns:
    #   int - result code (0=continue, SKIP, SKIPMBO)

    global mx_inv_bin, cur_bal, unit_cost

    if logger.isDebugEnabled():
        logger.debug(class_name + ": Entering check_business_rules() table=" + str(table_name))

    i = 0
    invb_mbo_set = None

    try:
        if table_name == "INVENTORY":
            trans_code = struc.getCurrentData("TMG_TRANSCODE")

            # TMG_TRANSCODE cannot be null
            if trans_code is None or len(str(trans_code)) == 0:
                raise MXApplicationException("iface",
                    " TMG_TRANSCODE cannot be null")

            # Get INVENTORY from Maximo
            inv_mbo_set = MXServer.getMXServer().getMboSet("INVENTORY", userInfo)
            inv_mbo_set.setFlag(DISCARDABLE, True)
            inv_mbo_set.setWhere("itemnum = '"
                + str(struc.getCurrentData("ITEMNUM")) + "' and location = '"
                + str(struc.getCurrentData("LOCATION")) + "' and siteid = '"
                + str(struc.getCurrentData("SITEID")) + "' and itemsetid = '"
                + str(struc.getCurrentData("ITEMSETID")) + "'")

            if inv_mbo_set.isEmpty():
                raise MXApplicationException("iface",
                    " No inventory found for item '"
                    + str(struc.getCurrentData("ITEMNUM"))
                    + "' and storeroom '"
                    + str(struc.getCurrentData("LOCATION")) + "'")

            if trans_code == "A":
                xml_inv_bin = struc.getCurrentData("BINNUM")

                if xml_inv_bin is None or len(str(xml_inv_bin)) == 0:
                    raise MXApplicationException("iface",
                        " XML.INVENTORY.BINNUM cannot be null for TMG_TRANSCODE A")

                inv_mbo = inv_mbo_set.moveFirst()
                mx_inv_bin = inv_mbo.getString("BINNUM")

                # If Maximo BINNUM exists and equals XML BINNUM, skip for transcode A
                if mx_inv_bin is not None and len(str(mx_inv_bin)) > 0:
                    if mx_inv_bin == xml_inv_bin:
                        i = MosConstants.SKIP
                    else:
                        # Get current balance and avg unit cost for transfer
                        cur_bal = inv_mbo.getCurrentBalance(mx_inv_bin, "")
                        unit_cost = inv_mbo.getDefaultAverageCost()

            elif trans_code == "D":
                mx_inv_bin = None

        # Skip INVBALANCES MBO for bin transfer case
        if table_name == "INVBALANCES":
            xml_invb_bin = struc.getCurrentData("BINNUM")

            if xml_invb_bin is None or len(str(xml_invb_bin)) == 0:
                raise MXApplicationException("iface",
                    " XML.INVBALANCES.BINNUM cannot be null for TMG_TRANSCODE A or D")

            if primaryMbo.getString("TMG_TRANSCODE") == "A":
                # If transfer case, app code already creates INVBALANCES during transfer
                if cur_bal > 0:
                    invb_mbo_set = MXServer.getMXServer().getMboSet("INVBALANCES", userInfo)
                    invb_mbo_set.setFlag(DISCARDABLE, True)
                    invb_mbo_set.setWhere("itemnum = '"
                        + str(primaryMbo.getString("ITEMNUM"))
                        + "' and location = '"
                        + str(primaryMbo.getString("LOCATION"))
                        + "' and siteid = '"
                        + str(primaryMbo.getString("SITEID"))
                        + "' and binnum = '"
                        + str(struc.getCurrentData("BINNUM"))
                        + "' and itemsetid = '"
                        + str(primaryMbo.getString("ITEMSETID"))
                        + "' and lotnum is null and conditioncode is null")

                    if invb_mbo_set.isEmpty():
                        i = MosConstants.SKIPMBO

    finally:
        if invb_mbo_set is not None:
            invb_mbo_set.clear()

    if logger.isDebugEnabled():
        logger.debug(class_name + ": Leaving check_business_rules() result=" + str(i))

    return i


def check_additional_rules():
    # Invokes the item transfer process after business rules pass.
    # Only transfers for TMG_TRANSCODE A when current balance > 0.
    #
    # Uses implicit variables: primaryMbo

    if logger.isDebugEnabled():
        logger.debug(class_name + ": Entering check_additional_rules()")

    if primaryMbo.getString("TMG_TRANSCODE") == "A":
        if cur_bal > 0:
            create_transfers()

    if logger.isDebugEnabled():
        logger.debug(class_name + ": Leaving check_additional_rules()")


# ==============================================================================
# MAIN SCRIPT EXECUTION
# ==============================================================================
# This is an InProcess script (checkBusinessRules + checkAdditionalRules).
# Implicit variables available in Enterprise Service InProcess scripts:
#   struc       - StructureData for the inbound record
#   primaryMbo  - The primary MBO being processed
#   mboSet      - The MBO set being processed
#   userInfo    - UserInfo for the current integration user
#   tableName   - The target table name
#   mxTrans     - The current MXTransaction
# ==============================================================================

if logger.isDebugEnabled():
    logger.debug(class_name + ": Entering main execution (InProcess)")

try:
    # Phase 1: Business rules validation
    check_business_rules(mboSet, tableName)

    # Phase 2: Additional rules - bin transfers
    check_additional_rules()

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
# 3. Name: TMG_ImpMM (or the appropriate Enterprise Service name)
# 4. Processing Point: InProcess (checkBusinessRules + checkAdditionalRules)
# 5. Object Structure: MXINVENTORY
# 6. Script Language: Python
# 7. Paste this script
#
# NOTE: This script replaces the Java class
# tmg.iface.app.inventory.TMG_ImpMM_InventoryInProcess
# which extended MicSetIn and implemented MboConstants.
#
# References tmg.app.inventory.TMG_MatRecTrans and TMG_MatRecTransSet.
# In Jython, use MXServer.getMXServer().getMboSet("MATRECTRANS", userInfo)
# for cast-free access.
# ==============================================================================
scriptConfig = {
    "autoscript": "TMG_IMPMM_INVENTORY_INPROCESS",
    "description": "Import MM inventory inbound - transcode validation, bin transfers, INVBALANCES skip logic",
    "version": "1.0",
    "active": True,
    "logLevel": "DEBUG"
}
