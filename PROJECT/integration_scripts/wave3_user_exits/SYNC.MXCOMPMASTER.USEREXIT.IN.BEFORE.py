# ==============================================================================
# SCRIPT:          TMG_SNDCOMP_COMPMASTER_USEREXIT
# LP:              N/A (Name-based integration binding)
# OBJECT:          COMPMASTER (Enterprise Channel UserExit)
# DESCRIPTION:     Add companies child objects and set status to inactive
#                  for company orgid records which exist in maximo and not
#                  in the transaction.
#
# CONVERTED FROM:  tmg.iface.app.compmaster.TMG_SndComp_CompmasterUserExit
#
# ORIGINAL HISTORY:
# CHG DATE   DEV NTID   DESCRIPTION
# --------   --------   ---------------------------------------------------------
# 20220228   x2akatuk   Created
# 20220324   x2akatuk   Added logic to set tmg_status inactive for company orgid
#                        records which already exists in maximo when company data
#                        doesn't exist in transaction.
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
class_name = "TMG_SNDCOMP_COMPMASTER_USEREXIT"


def get_xml_company_org_ids(data):
    # Get all the child object Orgids list from the COMPANIES children
    # in the inbound StructureData.
    #
    # Args:
    #   data: StructureData (irData) - the inbound record data
    #
    # Returns:
    #   String of comma-separated quoted orgids, or None if no children

    if logger.isDebugEnabled():
        logger.debug(class_name + ": Entering get_xml_company_org_ids()")

    comp_org_ids = None
    child_objects_list = data.getChildrenData("COMPANIES")

    if logger.isDebugEnabled():
        logger.debug(class_name + ": COMPANIES children count = " + str(child_objects_list.size()))

    if child_objects_list.size() > 0:
        for i in range(child_objects_list.size()):
            data.setAsCurrent(child_objects_list, i)
            orgid = data.getCurrentData("ORGID")
            if logger.isDebugEnabled():
                logger.debug(class_name + ": Child[" + str(i) + "] ORGID = '" + str(orgid) + "'")
            if comp_org_ids is None:
                comp_org_ids = "'" + str(orgid) + "'"
            else:
                comp_org_ids = comp_org_ids + ",'" + str(orgid) + "'"
        data.setParentAsCurrent()

    if logger.isDebugEnabled():
        logger.debug(class_name + ": Compiled comp_org_ids = " + str(comp_org_ids))
        logger.debug(class_name + ": Leaving get_xml_company_org_ids()")

    return comp_org_ids


def create_inactive_companies(data, company_id, comp_org_ids):
    # Add inactive status to companies specific to orgids as child objects
    # which are not in the transaction and exist in maximo.
    #
    # Args:
    #   data: StructureData (irData) - the inbound record data
    #   company_id: String - the COMPANY identifier from the transaction
    #   comp_org_ids: String - comma-separated quoted orgids from transaction

    if logger.isDebugEnabled():
        logger.debug(class_name + ": Entering create_inactive_companies()")
        logger.debug(class_name + ": company_id = '" + str(company_id) + "'")
        logger.debug(class_name + ": comp_org_ids = " + str(comp_org_ids))

    existing_companies = None

    try:
        existing_companies = MXServer.getMXServer().getMboSet("COMPANIES", userInfo)

        if not existing_companies.isEmpty():
            if comp_org_ids is None:
                if logger.isDebugEnabled():
                    logger.debug(class_name + ": comp_org_ids is null, querying all for company")
                existing_companies.setWhere("company='" + str(company_id) + "' order by orgid asc")
                existing_companies.reset()
            else:
                if logger.isDebugEnabled():
                    logger.debug(class_name + ": comp_org_ids is not null, excluding transaction orgids")
                existing_companies.setWhere("company='" + str(company_id) + "' and orgid not in (" + str(comp_org_ids) + ")  order by orgid asc")
                existing_companies.reset()

            record_count = existing_companies.count()
            if logger.isDebugEnabled():
                logger.debug(class_name + ": Existing COMPANIES records to deactivate = " + str(record_count))

            if record_count > 0:
                for i in range(record_count):
                    mbo = existing_companies.getMbo(i)
                    orgid = mbo.getString("ORGID")
                    if logger.isDebugEnabled():
                        logger.debug(class_name + ": Creating INACTIVE child for ORGID = '" + str(orgid) + "'")
                    data.createChildrenData("COMPANIES", True)
                    data.setCurrentData("TMG_STATUS", "INACTIVE")
                    data.setCurrentData("ORGID", orgid)
                    data.setCurrentData("DISABLED", 1)
                    data.setCurrentData("TMG_PAYSITE_FLG", 0)
                    data.setCurrentData("TMG_PURCHSITE_FLG", 0)
                    data.setParentAsCurrent()
        else:
            if logger.isDebugEnabled():
                logger.debug(class_name + ": COMPANIES MboSet is empty, no records to process")

    finally:
        if existing_companies is not None:
            existing_companies.close()
            if logger.isDebugEnabled():
                logger.debug(class_name + ": Closed existing_companies MboSet")

    if logger.isDebugEnabled():
        logger.debug(class_name + ": Leaving create_inactive_companies()")


# ==============================================================================
# MAIN SCRIPT EXECUTION
# ==============================================================================
# This is a UserExit inbound script (setUserValueIn equivalent).
# Implicit variables available in Enterprise Channel User Exit scripts:
#   irData    - StructureData for the inbound record
#   userInfo  - UserInfo object for the current user
#   extSystem - String name of the external system
# ==============================================================================

if logger.isDebugEnabled():
    logger.debug(class_name + ": Entering setUserValueIn (main execution)")

try:
    irData.breakData()
    if logger.isDebugEnabled():
        logger.debug(class_name + ": irData.breakData() completed")

    company_id = irData.getCurrentDataAsString("COMPANY")
    if logger.isDebugEnabled():
        logger.debug(class_name + ": COMPANY = '" + str(company_id) + "'")

    xml_comp_org_ids = get_xml_company_org_ids(irData)
    create_inactive_companies(irData, company_id, xml_comp_org_ids)

except Exception, e:
    logger.error(class_name + ": Error in setUserValueIn: " + str(e))
    raise

if logger.isDebugEnabled():
    logger.debug(class_name + ": Leaving setUserValueIn (main execution)")


# ==============================================================================
# SCRIPT CONFIGURATION (Reference Only - Not Executed)
# ==============================================================================
# Integration scripts bind by NAME CONVENTION, NOT via launch points.
#
# SETUP INSTRUCTIONS:
# 1. Go to: Automation Scripts > Create > Script for Integration
# 2. Component: Enterprise Channel
# 3. Name: [Select the appropriate Enterprise Channel]
# 4. Processing Point: User Exit
# 5. Script Language: Python
# 6. Paste this script
# ==============================================================================
scriptConfig = {
    "autoscript": "TMG_SNDCOMP_COMPMASTER_USEREXIT",
    "description": "Add companies child objects and set status to inactive for company orgid records not in transaction",
    "version": "1.0",
    "active": True,
    "logLevel": "DEBUG"
}
