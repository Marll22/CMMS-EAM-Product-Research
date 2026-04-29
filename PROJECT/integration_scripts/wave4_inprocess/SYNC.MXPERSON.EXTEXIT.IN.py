# ==============================================================================
# SCRIPT:          TMG_SNDEMP_PERSON_INPROCESS
# LP:              N/A (Name-based integration binding)
# OBJECT:          PERSON (Enterprise Service InProcess)
# DESCRIPTION:     SendEmployee PERSON inbound processing:
#                  Validates incoming person data - checks TMG_SCID not null,
#                  checks for duplicate TMG_SCID (inactivates duplicates),
#                  finds active supervisor chain when inactivating. Uses
#                  StatefulMbo.changeStatus() for status changes. Has
#                  mxTrans1/mxTrans2 for multiple transactions.
#
# CONVERTED FROM:  tmg.iface.app.person.TMG_SndEmp_PersonInProcess
#
# ORIGINAL HISTORY:
# CHG DATE   DEV NTID   DESCRIPTION
# --------   --------   ---------------------------------------------------------
# 20101114   X2SCHOUD   CC4484683-8: Created
# 20130716   X2SCHOUD   MX 7.5 Upgrade: Renamed the class, removed redundant
#                        statements, added logic for person group alternates
# 20130722   X2SCHOUD   Fixed code for alternates and other incompatible code
# 20161104   X2SCHOUD   PPM32017: Moved code to delete/insert person group
#                        associations to a common class
# 20220118   X2AKATUK   B-21951: Renamed NotifyEmployee to SendEmployee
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
from psdi.mbo import MboConstants
from psdi.server import MXServer
from psdi.util import MXApplicationException, MXSystemException

# --- Logger and Constants ---
logger = MicUtil.INTEGRATIONLOGGER
class_name = "TMG_SNDEMP_PERSON_INPROCESS"

# --- Module-Level Transaction State ---
mx_trans1 = None
mx_trans2 = None


def check_null_sc_id():
    # Checks whether the TMG_SCID is null on incoming transaction.
    # Raises MXApplicationException if TMG_SCID is null or empty.

    if logger.isDebugEnabled():
        logger.debug(class_name + ": Entering check_null_sc_id()")

    tmg_id = struc.getCurrentDataAsString("TMG_SCID")

    if tmg_id is None or len(tmg_id) == 0:
        raise MXApplicationException("iface",
            "TMG_SCID is null for the person id: "
            + str(struc.getCurrentDataAsString("PERSONID")))

    if logger.isDebugEnabled():
        logger.debug(class_name + ": Leaving check_null_sc_id()")


def check_supervisor(person_id1, status, supervisor):
    # Finds an active supervisor when needed. When a person is being
    # inactivated, walks up the supervisor chain to find an active
    # supervisor and reassigns all subordinates.
    #
    # Args:
    #   person_id1: String - the person being inactivated
    #   status: String - the target status
    #   supervisor: String - the current supervisor

    global mx_trans2

    if logger.isDebugEnabled():
        logger.debug(class_name + ": Entering check_supervisor()")

    if status.equalsIgnoreCase("INACTIVE"):
        person_id2 = None
        person_mbo_set1 = None
        person_mbo_set2 = None
        person_mbo_set1 = MXServer.getMXServer().getMboSet("PERSON", userInfo)

        try:
            if person_id1 is not None and len(person_id1) > 0:
                mx_trans2 = person_mbo_set1.getMXTransaction()
                person_mbo_set1.setWhere("supervisor = '" + str(person_id1) + "'")
                person_mbo_set1.reset()

                if not person_mbo_set1.isEmpty():
                    person_id2 = person_id1
                    keep_looping = True

                    while keep_looping:
                        status = None
                        if supervisor is None or len(supervisor) == 0:
                            person_mbo_set2 = MXServer.getMXServer().getMboSet(
                                "PERSON", userInfo)
                            person_mbo_set2.setWhere(
                                "personid = '" + str(person_id2) + "'")
                            person_mbo_set2.reset()

                            if not person_mbo_set2.isEmpty():
                                supervisor = person_mbo_set2.getMbo(0).getString(
                                    "SUPERVISOR")

                            if person_mbo_set2 is not None:
                                person_mbo_set2.clear()

                        if supervisor is not None and len(supervisor) > 0:
                            person_mbo_set2 = MXServer.getMXServer().getMboSet(
                                "PERSON", userInfo)
                            person_mbo_set2.setWhere(
                                "personid = '" + str(supervisor) + "'")
                            person_mbo_set2.reset()

                            if not person_mbo_set2.isEmpty():
                                status = person_mbo_set2.getMbo(0).getString(
                                    "STATUS")

                                if status is not None \
                                        and status.equalsIgnoreCase("INACTIVE"):
                                    person_id2 = person_mbo_set2.getMbo(0) \
                                        .getString("PERSONID")
                                    supervisor = person_mbo_set2.getMbo(0) \
                                        .getString("SUPERVISOR")

                                if status is None or len(status) == 0:
                                    raise MXApplicationException("iface",
                                        "The status of person id '"
                                        + str(supervisor)
                                        + "' is null in Maximo.")

                                if person_mbo_set2 is not None:
                                    person_mbo_set2.clear()
                            else:
                                raise MXApplicationException("iface",
                                    "The supervisor '" + str(supervisor)
                                    + "' does not have a person record in Maximo. "
                                    + "The exception occured while "
                                    + "assigning this supervisor to all "
                                    + "those person records where person id '"
                                    + str(person_id1)
                                    + " ' is a supervisor.")
                        else:
                            raise MXApplicationException("iface",
                                "There is no supervisor for personid '"
                                + str(person_id2)
                                + "' in Maximo. This personid "
                                + "needs to have a supervisor "
                                + "so that this supervisor can be assigned as "
                                + "a new supervisor to all those person records "
                                + "where the personid '" + str(person_id1)
                                + "' is a supervisor. ")

                        # Continue loop while status is INACTIVE
                        keep_looping = status.equalsIgnoreCase("INACTIVE")

                    if status.equalsIgnoreCase("ACTIVE"):
                        for k in range(person_mbo_set1.count()):
                            person_mbo_set1.getMbo(k).setValue("SUPERVISOR",
                                supervisor,
                                MboConstants.NOACCESSCHECK
                                    | MboConstants.NOVALIDATION_AND_NOACTION)
                        person_mbo_set1.save()
                    else:
                        raise MXApplicationException("iface",
                            "There is no active supervisor available for "
                            + "personid '" + str(person_id1)
                            + "'. The interface is trying to inactivate this "
                            + "personid. This personid is a supervisor on one "
                            + "or more records. The interface is unable to find "
                            + "an active supervisor for replacement.")
        finally:
            if person_mbo_set1 is not None:
                person_mbo_set1.close()
            if person_mbo_set2 is not None:
                person_mbo_set2.close()

    if logger.isDebugEnabled():
        logger.debug(class_name + ": Leaving check_supervisor()")


def check_duplicate_sc_id():
    # Checks in Maximo whether the TMG_SCID attached to incoming personid
    # is already associated to some other personid(s). If so, inactivates
    # those duplicate persons.

    global mx_trans1

    if logger.isDebugEnabled():
        logger.debug(class_name + ": Entering check_duplicate_sc_id()")

    if struc.getCurrentDataAsString("STATUS").equalsIgnoreCase("ACTIVE"):
        person_id = struc.getCurrentDataAsString("PERSONID")
        person_mbo_set = None
        person_mbo = None

        try:
            person_mbo_set = MXServer.getMXServer().getMboSet("PERSON", userInfo)

            if person_id is not None and len(person_id) > 0:
                mx_trans1 = person_mbo_set.getMXTransaction()
                person_mbo_set.setWhere("TMG_SCID = '"
                    + str(struc.getCurrentDataAsString("TMG_SCID"))
                    + "' AND PERSONID != '" + str(person_id)
                    + "' AND STATUS = 'ACTIVE'")
                person_mbo_set.reset()

                if not person_mbo_set.isEmpty():
                    i = 0
                    person_mbo = person_mbo_set.getMbo(i)
                    while person_mbo is not None:
                        check_supervisor(
                            person_mbo.getString("PERSONID"),
                            "INACTIVE",
                            person_mbo.getString("SUPERVISOR"))

                        from java.util import Date as JavaDate
                        person_mbo.changeStatus("INACTIVE",
                            JavaDate(MXServer.getMXServer().getDate().getTime()),
                            struc.getCurrentData("NP_STATUSMEMO"))

                        i += 1
                        person_mbo = person_mbo_set.getMbo(i)

                    person_mbo_set.save()
        finally:
            if person_mbo_set is not None:
                person_mbo_set.close()

    if logger.isDebugEnabled():
        logger.debug(class_name + ": Leaving check_duplicate_sc_id()")


def set_additional_data(mbo_set, table_name):
    # Validates the incoming person data and sets additional data
    # based on the validation. Calls base MaxPersonProcess logic first,
    # then checks TMG_SCID, duplicates, and supervisor chain.
    #
    # Args:
    #   mbo_set: MboSetRemote - the inbound MBO set
    #   table_name: String - the target table name

    global mx_trans1, mx_trans2

    if logger.isDebugEnabled():
        logger.debug(class_name + ": Entering set_additional_data()")

    try:
        # Set status memo from transaction sender
        struc.setCurrentData("NP_STATUSMEMO",
            "Transaction from " + str(extSystem))

        if table_name.equalsIgnoreCase("PERSON"):
            check_null_sc_id()
            check_duplicate_sc_id()

            person_id = struc.getCurrentDataAsString("PERSONID")
            status = struc.getCurrentDataAsString("STATUS")
            supervisor = struc.getCurrentDataAsString("SUPERVISOR")

            check_supervisor(person_id, status, supervisor)
    except Exception, e:
        if mxTrans is not None:
            mxTrans.rollback()
        if mx_trans1 is not None:
            mx_trans1.rollback()
        if mx_trans2 is not None:
            mx_trans2.rollback()

        if isinstance(e, MXApplicationException):
            raise

        raise MXSystemException("system", "unknownerror", e)

    if logger.isDebugEnabled():
        logger.debug(class_name + ": Leaving set_additional_data()")


# ==============================================================================
# MAIN SCRIPT EXECUTION
# ==============================================================================
# This is a MaxPersonProcess InProcess script (setAdditionalData equivalent).
# Implicit variables available in Enterprise Service InProcess scripts:
#   struc       - StructureData for the inbound record
#   primaryMbo  - The primary MBO being processed
#   mboSet      - The MBO set being processed
#   userInfo    - UserInfo for the current integration user
#   mxTrans     - MXTransaction for the current processing
#   extSystem   - External system name (sender)
#   tableName   - The target table name
# ==============================================================================

if logger.isDebugEnabled():
    logger.debug(class_name + ": Entering main execution (InProcess)")

try:
    # Phase 1: setAdditionalData - validate TMG_SCID, duplicates, supervisor
    set_additional_data(mboSet, tableName)

except MXApplicationException, mxe:
    error_group = str(mxe.getErrorGroup()) if mxe.getErrorGroup() is not None else "unknown"
    error_key = str(mxe.getErrorKey()) if mxe.getErrorKey() is not None else "unknown"
    if logger.isDebugEnabled():
        logger.debug(class_name + ": MXApplicationException raised - group = '"
            + error_group + "', key = '" + error_key + "'")
    raise

except Exception, e:
    logger.error(class_name + ": Unexpected error in InProcess execution: " + str(e))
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
# 3. Name: SendEmployee (or the appropriate Enterprise Service name)
# 4. Processing Point: InProcess (setAdditionalData)
# 5. Object Structure: MXPERSON
# 6. Script Language: Python
# 7. Paste this script
#
# NOTE: This script replaces the Java class
# tmg.iface.app.person.TMG_SndEmp_PersonInProcess
# which extended MaxPersonProcess.
#
# The setAdditionalData logic validates TMG_SCID is not null, checks for
# duplicate TMG_SCID (inactivates duplicates), and walks the supervisor
# chain to reassign subordinates when inactivating a person.
# ==============================================================================
scriptConfig = {
    "autoscript": "TMG_SNDEMP_PERSON_INPROCESS",
    "description": "SendEmployee PERSON inbound InProcess - TMG_SCID validation, duplicate check, supervisor chain",
    "version": "1.0",
    "active": True,
    "logLevel": "DEBUG"
}
