# ==============================================================================
# SCRIPT:          TMG_INV_UTIL
# LP:              N/A (Utility module - imported by other scripts)
# OBJECT:          N/A (Utility module)
# DESCRIPTION:     Utility module for inventory/integration operations:
#                  1) Retrieve Maximo ORGID and SITEID based on storeroom location
#                  2) Retrieve SITEID based on GL Account and storeroom location
#
# CONVERTED FROM:  tmg.iface.app.common.TMG_InvUtil
#
# ORIGINAL HISTORY:
# CHG DATE   DEV NTID   DESCRIPTION
# --------   --------   ---------------------------------------------------------
# 20081014   X2WDING    Created
# 20100414   X2WDING    Revision TR016565: created a new MXItemNum method with
#                       MboSetRemote as a parameter so the MboSetRemote doesn't
#                       get open/closed for each call
# 20130421   X2CJCOUR   MX 7.5 Upgrade: Upgrade and Rename
# 20130709   X2SCHOUD   Removed the unnecessary else blocks
# 20160325   X2CJCOUR   PPM 30881 - Update TEAMs to MAXIMO Interface to remove
#                       Legacy Item dependency.  Removal of MXItemNum methods as
#                       no longer needed in common class.
#
# CONVERSION HISTORY:
# CHG DATE   DEV NTID   DESCRIPTION
# --------   --------   ---------------------------------------------------------
# 20260226   SPIDERMAN  Converted from Java to Jython automation script for MAS 9
#
# PWC REVIEW: Pending
# ==============================================================================

from psdi.mbo import MboConstants
from psdi.mbo import SqlFormat
from psdi.server import MXServer
from psdi.util import MXApplicationException
from psdi.util.logging import MXLoggerFactory

# Logger for integration utility operations
logger = MXLoggerFactory.getLogger("maximo.integration")
class_name = "TMG_INV_UTIL"


def mx_site(storeroom_loc, org_id, user_info):
    # Retrieve SITEID and/or ORGID based on a Storeroom Location.
    # If org_id is None, retrieves both SITEID and ORGID.
    # If org_id is provided, retrieves only SITEID.
    #
    # Parameters:
    #   storeroom_loc - storeroom location string
    #   org_id        - organization ID (or None to retrieve both org and site)
    #   user_info     - Maximo UserInfo object
    #
    # Returns:
    #   list of [orgid, siteid] - orgid may be None if org_id was provided
    #
    # Raises:
    #   MXApplicationException if storeroom not found

    method_name = "mx_site"
    if logger.isDebugEnabled():
        logger.debug("ENTER %s.%s storeroom_loc=%s org_id=%s" % (class_name, method_name, str(storeroom_loc), str(org_id)))

    site = [None, None]
    loc_set = None

    try:
        loc_set = MXServer.getMXServer().getMboSet("LOCATIONS", user_info)

        if org_id is not None:
            if logger.isDebugEnabled():
                logger.debug("%s.%s Building query with ORGID filter" % (class_name, method_name))
            sqf = SqlFormat(user_info, "LOCATION = :1 AND ORGID = :2 AND TYPE = 'STOREROOM'")
            sqf.setObject(1, "LOCATIONS", "LOCATION", storeroom_loc)
            sqf.setObject(2, "LOCATIONS", "ORGID", org_id)
        else:
            if logger.isDebugEnabled():
                logger.debug("%s.%s Building query without ORGID filter" % (class_name, method_name))
            sqf = SqlFormat(user_info, "LOCATION = :1 AND TYPE = 'STOREROOM'")
            sqf.setObject(1, "LOCATIONS", "LOCATION", storeroom_loc)

        loc_set.setWhere(sqf.format())

        if loc_set.count() == 0:
            logger.info("%s.%s Storeroom '%s' not found in Maximo (org_id=%s)" % (class_name, method_name, str(storeroom_loc), str(org_id)))
            raise MXApplicationException("iface", "Storeroom is not found in Maximo.")

        loc_mbo = loc_set.moveFirst()

        if org_id is None:
            site[0] = loc_mbo.getString("ORGID")
            if logger.isDebugEnabled():
                logger.debug("%s.%s Retrieved ORGID=%s from storeroom" % (class_name, method_name, str(site[0])))

        site[1] = loc_mbo.getString("SITEID")
        if logger.isDebugEnabled():
            logger.debug("%s.%s Retrieved SITEID=%s from storeroom" % (class_name, method_name, str(site[1])))

    finally:
        if loc_set is not None:
            loc_set.close()
            if logger.isDebugEnabled():
                logger.debug("%s.%s LOCATIONS MboSet closed" % (class_name, method_name))

    if logger.isDebugEnabled():
        logger.debug("EXIT %s.%s returning site=%s" % (class_name, method_name, str(site)))

    return site


def mx_org_site(gl_acct, storeroom_loc, user_info):
    # Retrieve SITEID based on an ORGID (derived from GL Account) and
    # Storeroom Location. The ORGID is extracted as the last 3 characters
    # of the GL Account string.
    #
    # Parameters:
    #   gl_acct       - GL Account string (ORGID = last 3 chars)
    #   storeroom_loc - storeroom location string
    #   user_info     - Maximo UserInfo object
    #
    # Returns:
    #   list of [orgid, siteid] - siteid may be None if location not found

    method_name = "mx_org_site"
    if logger.isDebugEnabled():
        logger.debug("ENTER %s.%s gl_acct=%s storeroom_loc=%s" % (class_name, method_name, str(gl_acct), str(storeroom_loc)))

    site = [None, None]

    # Extract ORGID from last 3 characters of GL Account
    org_id = gl_acct[(len(gl_acct) - 3):len(gl_acct)]
    if logger.isDebugEnabled():
        logger.debug("%s.%s Extracted org_id=%s from gl_acct" % (class_name, method_name, str(org_id)))

    if org_id is not None:
        site[0] = org_id

    # Find SITEID based on ORGID and Storeroom
    loc_set = None

    try:
        loc_set = MXServer.getMXServer().getMboSet("LOCATIONS", user_info)

        sqf = SqlFormat(user_info, "LOCATION = :1 AND ORGID = :2")
        sqf.setObject(1, "LOCATIONS", "LOCATION", storeroom_loc)
        sqf.setObject(2, "LOCATIONS", "ORGID", org_id)

        loc_set.setWhere(sqf.format())
        loc_mbo = loc_set.moveFirst()

        if loc_mbo is not None:
            site[1] = loc_mbo.getString("SITEID")
            if logger.isDebugEnabled():
                logger.debug("%s.%s Retrieved SITEID=%s for org_id=%s" % (class_name, method_name, str(site[1]), str(org_id)))
        else:
            logger.info("%s.%s No location found for storeroom='%s' org_id='%s'" % (class_name, method_name, str(storeroom_loc), str(org_id)))

    finally:
        if loc_set is not None:
            loc_set.close()
            if logger.isDebugEnabled():
                logger.debug("%s.%s LOCATIONS MboSet closed" % (class_name, method_name))

    if logger.isDebugEnabled():
        logger.debug("EXIT %s.%s returning site=%s" % (class_name, method_name, str(site)))

    return site
