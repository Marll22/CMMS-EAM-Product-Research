"""
================================================================================
TMG_STTUpdate Cron Task - Inventory Transaction Summary
================================================================================

MAXIMO OBJECT: CRONTASKINSTANCE
SCRIPT TYPE: Automation Script (Cron Task Action)
LAUNCH POINT: TMG_STTUpdate_CRON (Cron Task)

PURPOSE:
    Summarizes inventory transactions daily for each organization. Processes
    MATRECTRANS, MATUSETRANS, and INVTRANS records into the TMG_INVSUMMARY table
    for financial reporting and inventory tracking purposes.

SCRIPT VARIABLES:
    - croninstance (MboRemote): The cron task instance being executed
    - mbo (MboRemote): Not used directly in this script

PARAMETERS (from croninstance):
    - ORGID (String): Organization ID to process transactions for
    - EXCLUDESITES (String): Comma-delimited list of sites to exclude

FUNCTIONAL OVERVIEW:
    1. Retrieves all sites for the specified organization
    2. For each site, gets all storerooms
    3. For ORG1 org: processes items in batches by mod(itemnum, 10) for 
       performance optimization
    4. For each storeroom/batch:
       - Gets last update timestamp from TMG_INVSUMMARY
       - Determines financial periods to process
       - Accumulates transaction data (receipts, issues, transfers, adjustments)
       - Updates or creates TMG_INVSUMMARY records
    5. Commits changes at storeroom level (ORG1: at item batch level)

TRANSACTION TYPES PROCESSED:
    MATRECTRANS:
        - RECEIPT, RETURN (receipts to storeroom)
        - TRANSFER (in/out, complete status, courier transfers)
        - SHIPTRANSFER, SHIPRECEIPT, SHIPRETURN
        - INVOICE (non-zero balance)
        - KITMAKE, KITBREAK
        - Rotating asset transfers (non-receipt)
    
    MATUSETRANS:
        - ISSUE, RETURN
        - KITMAKE, KITBREAK
    
    INVTRANS:
        - CURBALADJ (current balance adjustment)
        - AVGCSTADJ (average cost adjustment)
        - RECBALADJ (reconcile balance adjustment)

BUSINESS RULES:
    1. Excludes tool items (linetype != 'TOOL' or itemtype != 'TOOL')
    2. For transfers, determines debit/credit account based on direction:
       - Outbound transfers: credit account
       - Inbound transfers: debit account
    3. For invoices, uses totalcurbal != 0 and loadedcost field
    4. Excludes obsolete items with zero invbalances
    5. For ORG1 org: commits at item level using mod(10) batching
    6. For other orgs: commits at storeroom level
    7. Processes transactions by financial period boundaries
    8. Creates new TMG_INVSUMMARY records for new item/account combinations
    9. Rolls forward TMG_INVSUMMARY records across financial periods
    10. Sets lastupdate to 30 days ago if storeroom has no prior records

ERROR HANDLING:
    - Database connection errors
    - Missing financial periods
    - Missing organization ID
    - SQL execution errors
    - Transaction rollback on storeroom processing failure

DEPENDENCIES:
    - TMG_INVSUMMARY (custom summary table)
    - MATRECTRANS (material receipt transactions)
    - MATUSETRANS (material usage transactions)
    - INVTRANS (inventory adjustment transactions)
    - FINANCIALPERIODS (financial period definitions)
    - SITE, LOCATIONS, ITEM, INVCOST, INVENTORY, INVBALANCES

PERFORMANCE NOTES:
    - ORG1 org uses mod(10) batching to process large item sets
    - Direct JDBC used for bulk transaction queries
    - HashMap caching for TMG_INVSUMMARY lookups
    - Commits at storeroom/batch level to minimize transaction size
    - Excludes sites via EXCLUDESITES parameter for targeted processing

CHANGE HISTORY:
    Date        Developer   Version  Description
    ----------  ----------  -------  ------------------------------------------
    2010-10-26  SS          New      Initial creation
    2010-10-28  SS                   Modified parameter description
    2010-12-08  SS                   MA-IBE-10/IBE-11
    2010-12-17  JK          1.4      Updated revision number
    2011-01-05  SS          1.5      TR 20397 - Get financial period for closed
    2011-01-12  SS          1.6      TR 20447 IBE-10/11 STT Table scenario
    2011-01-24  SS          1.7      TR 20543 Performance - commit at item level
    2011-01-26  SS          1.8      TR 20568/20536 Performance improvements
    2011-02-16  SS          1.9      TR 20845 Use totalcurbal for invoices
    2011-02-18  SS          1.11     TR 20879 Set lastupdate to -30 days
    2011-03-15  SS          1.12     TR 21148/21038 Exclude asset assignments
    2011-11-14  SS                   Accommodate ExcludeSites parameter
    2014-02-21  VJB         1.2      EMR 465917-85711 Exclude tool items
    2015-03-30  VJB         1.4      ALM 3579 Exclude bin-to-bin rotating
    2015-07-27  VJB         1.5      ALM 4061 Remove duplicate in-transit processing
    2016-03-25  VJB         1.6      ALM 4816 Include Inventory Usage transactions
    2025-11-06  SDK         2.0      Converted to Python/Jython for Maximo 7.6.1.3+

TESTING CHECKLIST:
    [ ] ORG1 org processes all 10 mod(itemnum,10) batches
    [ ] Non-ORG1 orgs process all items in single batch
    [ ] EXCLUDESITES parameter filters sites correctly
    [ ] Financial period boundaries handled correctly
    [ ] New TMG_INVSUMMARY records created for new item/account combinations
    [ ] Existing records updated with accumulated transaction data
    [ ] MATRECTRANS records processed with correct debit/credit logic
    [ ] Tool items excluded from all transaction types
    [ ] Obsolete items with zero balance excluded
    [ ] Commits occur at appropriate batch/storeroom level
    [ ] Error handling rolls back failed storeroom processing
    [ ] Last update date set to -30 days for new storerooms

================================================================================
"""

from psdi.server import MXServer
from psdi.mbo import MboConstants
from psdi.util import MXApplicationException
from java.util import Calendar, GregorianCalendar, Date, ArrayList, HashMap, StringTokenizer
from java.sql import Timestamp

# Initialize logger
logger = MXServer.lookup("LOGGING")


def main():
    """
    Main entry point for TMG_STTUpdate cron task.
    Processes inventory transactions for the specified organization and updates
    the TMG_INVSUMMARY table with daily transaction summaries.
    """
    storeroom = None
    
    try:
        # Get parameters from cron task instance
        orgid = croninstance.getParamAsString("ORGID")
        exclude_sites = croninstance.getParamAsString("EXCLUDESITES")
        
        if not orgid:
            raise MXApplicationException("scinvsummary", "orgnotfound")
        
        userinfo = croninstance.getRunasUserInfo()
        
        logger.info("TMG_STTUpdate: Starting for orgid=" + str(orgid))
        
        # Get all sites for the organization
        site_list = get_all_sites_for_org(orgid, exclude_sites, userinfo)
        
        # Process each site
        for site_id in site_list:
            logger.info("TMG_STTUpdate: Processing site=" + str(site_id))
            
            # Get all storerooms for the site
            storeroom_list = get_all_storeroom_for_site(site_id, orgid, userinfo)
            
            # Process each storeroom
            for storeroom in storeroom_list:
                # ORG1 org uses mod(10) batching for performance
                if orgid == "ORG1":
                    for i in range(10):
                        process_stt_for_storerooms(site_id, storeroom, i, orgid, userinfo)
                else:
                    # Other orgs process all items at once (modindex=11 means no mod filter)
                    process_stt_for_storerooms(site_id, storeroom, 11, orgid, userinfo)
        
        logger.info("TMG_STTUpdate: Completed successfully for orgid=" + str(orgid))
    
    except Exception as e:
        error_msg = "TMG_STTUpdate: Error processing storeroom=" + str(storeroom) + ": " + str(e)
        logger.error(error_msg)
        raise


def get_all_sites_for_org(orgid, exclude_sites, userinfo):
    """
    Gets all sites for the specified organization, excluding sites from the
    EXCLUDESITES parameter if provided.
    
    Args:
        orgid: Organization ID
        exclude_sites: Comma-delimited string of sites to exclude
        userinfo: User information for database connection
    
    Returns:
        ArrayList of site IDs
    """
    sites_array_list = ArrayList()
    con = None
    stmt = None
    rs = None
    
    try:
        con = userinfo.getConnection()
        stmt = con.createStatement()
        
        # Build SQL
        sql_buffer = "SELECT siteid FROM site WHERE orgid = '" + str(orgid) + "'"
        
        # Add exclusion clause if sites to exclude
        if exclude_sites:
            exclude_clause = get_exclude_sites_sql_format(exclude_sites)
            sql_buffer += exclude_clause
        
        stmt.executeQuery(sql_buffer)
        rs = stmt.getResultSet()
        
        while rs.next():
            sites_array_list.add(rs.getString("siteid"))
        
        logger.debug("TMG_STTUpdate: Found " + str(sites_array_list.size()) + " sites for orgid=" + str(orgid))
        
        return sites_array_list
    
    except Exception as e:
        error_msg = "Error in get_all_sites_for_org: " + str(e)
        raise MXApplicationException("scinvsummary", "erroroccured", [error_msg])
    
    finally:
        close_all(stmt, rs)


def get_exclude_sites_sql_format(exclude_sites):
    """
    Formats the comma-delimited exclude sites parameter into SQL NOT IN clause.
    
    Args:
        exclude_sites: Comma-delimited string of sites to exclude
    
    Returns:
        String containing SQL NOT IN clause
    """
    sql_format = " AND siteid NOT IN ("
    
    tokens = StringTokenizer(exclude_sites, ",")
    token_count = tokens.countTokens()
    
    for i in range(token_count):
        if i == token_count - 1:
            sql_format += "'" + tokens.nextToken() + "')"
        else:
            sql_format += "'" + tokens.nextToken() + "',"
    
    return sql_format


def get_all_storeroom_for_site(site_id, orgid, userinfo):
    """
    Gets all storerooms for the specified site and organization.
    
    Args:
        site_id: Site ID
        orgid: Organization ID
        userinfo: User information for database connection
    
    Returns:
        ArrayList of storeroom locations
    """
    storeroom_list = ArrayList()
    con = None
    stmt = None
    rs = None
    
    try:
        con = userinfo.getConnection()
        stmt = con.createStatement()
        
        sql = "SELECT location FROM locations WHERE orgid = '" + str(orgid) + "' AND siteid = '" + str(site_id) + "' AND type = 'STOREROOM'"
        
        stmt.executeQuery(sql)
        rs = stmt.getResultSet()
        
        while rs.next():
            storeroom_list.add(rs.getString("location"))
        
        logger.debug("TMG_STTUpdate: Found " + str(storeroom_list.size()) + " storerooms for site=" + str(site_id))
        
        return storeroom_list
    
    except Exception as e:
        error_msg = "Error in get_all_storeroom_for_site: " + str(e)
        raise MXApplicationException("scinvsummary", "erroroccured", [error_msg])
    
    finally:
        close_all(stmt, rs)


def get_last_update_for_storeroom(site_id, storeroom, modindex, orgid, userinfo):
    """
    Gets the maximum tmg_lastupdate timestamp from TMG_INVSUMMARY for the given
    storeroom and optional mod filter.
    
    Args:
        site_id: Site ID
        storeroom: Storeroom location
        modindex: Mod filter value (0-9 for ORG1, 11 for others)
        orgid: Organization ID
        userinfo: User information for database connection
    
    Returns:
        Timestamp of last update, or None if no records exist
    """
    last_update = None
    con = None
    stmt = None
    rs = None
    
    try:
        con = userinfo.getConnection()
        stmt = con.createStatement()
        
        # Build SQL based on whether mod filter is needed
        if orgid == "ORG1":
            sql = "SELECT MAX(tmg_lastupdate) FROM tmg_invsummary WHERE siteid = '" + str(site_id) + \
                  "' AND orgid = '" + str(orgid) + "' AND tmg_storeloc = '" + str(storeroom) + \
                  "' AND MOD(tmg_itemnum, 10) = " + str(modindex)
        else:
            sql = "SELECT MAX(tmg_lastupdate) FROM tmg_invsummary WHERE siteid = '" + str(site_id) + \
                  "' AND orgid = '" + str(orgid) + "' AND tmg_storeloc = '" + str(storeroom) + "'"
        
        stmt.executeQuery(sql)
        rs = stmt.getResultSet()
        
        if rs.next():
            last_update = rs.getTimestamp(1)
        
        return last_update
    
    except Exception as e:
        error_msg = "Error in get_last_update_for_storeroom: " + str(e)
        raise MXApplicationException("scinvsummary", "erroroccured", [error_msg])
    
    finally:
        close_all(stmt, rs)


def round_to_begin_of_day(in_cal):
    """
    Rounds a Calendar object to the beginning of the day (00:00:00.000).
    
    Args:
        in_cal: Calendar object to round
    
    Returns:
        Calendar object set to beginning of day
    """
    in_cal.set(Calendar.HOUR_OF_DAY, 0)
    in_cal.set(Calendar.MINUTE, 0)
    in_cal.set(Calendar.SECOND, 0)
    in_cal.set(Calendar.MILLISECOND, 0)
    return in_cal


def round_to_end_of_day(in_cal):
    """
    Rounds a Calendar object to the end of the day (23:59:59.059).
    
    Args:
        in_cal: Calendar object to round
    
    Returns:
        Calendar object set to end of day
    """
    in_cal.set(Calendar.HOUR_OF_DAY, 23)
    in_cal.set(Calendar.MINUTE, 59)
    in_cal.set(Calendar.SECOND, 59)
    in_cal.set(Calendar.MILLISECOND, 59)
    return in_cal


def get_process_date_start(last_update):
    """
    Gets the process start date, which is the day after the last update date,
    rounded to the beginning of the day.
    
    Args:
        last_update: Timestamp of last update
    
    Returns:
        Date object representing process start
    """
    last_update_cal = GregorianCalendar()
    last_update_cal.setTimeInMillis(last_update.getTime())
    last_update_cal.add(Calendar.DATE, 1)
    
    return Date(round_to_begin_of_day(last_update_cal).getTimeInMillis())


def get_process_date_end(in_cal):
    """
    Gets the process end date, which is the system date minus 1 day,
    rounded to the end of the day. This ensures we process up to the end
    of the previous day.
    
    Args:
        in_cal: Calendar object representing current time
    
    Returns:
        Date object representing process end
    """
    in_cal.add(Calendar.DAY_OF_MONTH, -1)
    return Date(round_to_end_of_day(in_cal).getTimeInMillis())


def get_financial_period(process_start_date, process_end_date, orgid, userinfo):
    """
    Gets the financial period MboSet for periods that overlap with the
    processing date range.
    
    Args:
        process_start_date: Start of processing period
        process_end_date: End of processing period
        orgid: Organization ID
        userinfo: User information
    
    Returns:
        MboSetRemote for FINANCIALPERIODS
    """
    mxserver = MXServer.getMXServer()
    fp_set = mxserver.getMboSet("FINANCIALPERIODS", userinfo)
    
    where_clause = "orgid = '" + str(orgid) + "' AND (periodstart BETWEEN :1 AND :2 OR :1 BETWEEN periodstart AND (periodend - 1))"
    where_clause = where_clause.replace(":1", "TO_DATE('" + str(process_start_date) + "', 'YYYY-MM-DD HH24:MI:SS')")
    where_clause = where_clause.replace(":2", "TO_DATE('" + str(process_end_date) + "', 'YYYY-MM-DD HH24:MI:SS')")
    
    fp_set.setWhere(where_clause)
    fp_set.setOrderBy("periodstart ASC")
    fp_set.reset()
    
    return fp_set


def get_specific_financial_period(trans_date, orgid, userinfo):
    """
    Gets the financial period name for a specific transaction date.
    
    Args:
        trans_date: Transaction date
        orgid: Organization ID
        userinfo: User information for database connection
    
    Returns:
        String containing financial period name
    """
    financial_period = ""
    con = None
    stmt = None
    rs = None
    
    try:
        con = userinfo.getConnection()
        stmt = con.createStatement()
        
        sql = "SELECT financialperiod FROM financialperiods WHERE orgid = '" + str(orgid) + \
              "' AND TO_DATE('" + str(trans_date) + "', 'YYYY-MM-DD HH24:MI:SS') BETWEEN periodstart AND periodend - 1"
        
        stmt.executeQuery(sql)
        rs = stmt.getResultSet()
        
        if rs.next():
            financial_period = rs.getString(1)
        
        if not financial_period:
            error_msg = "Financial period does not exist for " + str(trans_date)
            raise MXApplicationException("scinvsummary", "erroroccured", [error_msg])
        
        return financial_period
    
    except Exception as e:
        error_msg = "Error in get_specific_financial_period: " + str(e)
        raise MXApplicationException("scinvsummary", "erroroccured", [error_msg])
    
    finally:
        close_all(stmt, rs)


def get_process_date(process_start_date, process_end_date, financial_period_mbo, is_start):
    """
    Gets the correct processing start or end date for a financial period.
    Ensures processing dates fall within both the financial period boundaries
    and the overall processing window.
    
    Args:
        process_start_date: Overall processing start date
        process_end_date: Overall processing end date
        financial_period_mbo: Financial period Mbo
        is_start: True to get start date, False to get end date
    
    Returns:
        Date object representing adjusted process date
    """
    if is_start:
        # Use the later of process start or period start
        if process_start_date.before(financial_period_mbo.getDate("periodStart")):
            return financial_period_mbo.getDate("periodStart")
        else:
            return process_start_date
    else:
        # Use the earlier of process end or period end
        if process_end_date.before(financial_period_mbo.getDate("periodEnd")):
            return process_end_date
        else:
            # Period end minus 1 day
            end_date_cal = GregorianCalendar()
            end_date_cal.setTimeInMillis(financial_period_mbo.getDate("periodEnd").getTime())
            return get_process_date_end(end_date_cal)


def process_stt_for_storerooms(site_id, storeroom, modindex, orgid, userinfo):
    """
    Processes STT records for a storeroom. For ORG1 org, processes items in
    batches by mod(itemnum, 10). For other orgs, processes all items at once.
    
    Args:
        site_id: Site ID
        storeroom: Storeroom location
        modindex: Mod filter value (0-9 for ORG1, 11 for others)
        orgid: Organization ID
        userinfo: User information
    """
    financial_period_set = None
    
    try:
        # Get last update timestamp for this storeroom/batch
        last_update = get_last_update_for_storeroom(site_id, storeroom, modindex, orgid, userinfo)
        
        now = Calendar.getInstance()
        
        # If no prior records, set lastupdate to 30 days ago
        if not last_update:
            lastupdate_cal = Calendar.getInstance()
            lastupdate_cal.add(Calendar.DAY_OF_MONTH, -30)
            round_to_begin_of_day(lastupdate_cal)
            last_update = Timestamp(lastupdate_cal.getTimeInMillis())
            logger.debug("TMG_STTUpdate: No prior records for storeroom=" + str(storeroom) + ", using -30 days")
        
        # Calculate processing window
        process_date_start = get_process_date_start(last_update)
        process_date_end = get_process_date_end(now)
        
        # Only process if there are transactions to process
        if process_date_start.after(last_update):
            # Get financial periods that overlap with processing window
            financial_period_set = get_financial_period(process_date_start, process_date_end, orgid, userinfo)
            
            # Process each financial period
            i = 0
            while True:
                financial_period_mbo = financial_period_set.getMbo(i)
                if not financial_period_mbo:
                    break
                
                # Get adjusted start/end dates for this financial period
                fperiod_start = get_process_date(process_date_start, process_date_end, financial_period_mbo, True)
                fperiod_end = get_process_date(process_date_start, process_date_end, financial_period_mbo, False)
                
                # Get financial period names
                fperiod_for_lastupdate = get_specific_financial_period(last_update, orgid, userinfo)
                fperiod_for_fperiodstart = get_specific_financial_period(fperiod_start, orgid, userinfo)
                
                # Update STT records for this period
                update_stt_records(site_id, storeroom, fperiod_start, fperiod_end, 
                                   fperiod_for_lastupdate, fperiod_for_fperiodstart, 
                                   financial_period_mbo, modindex, orgid, userinfo)
                
                # Update last_update to end of this period for next iteration
                lastupdate_cal = Calendar.getInstance()
                lastupdate_cal.setTimeInMillis(fperiod_end.getTime())
                round_to_begin_of_day(lastupdate_cal)
                last_update = Timestamp(lastupdate_cal.getTimeInMillis())
                
                i += 1
        
        if financial_period_set:
            financial_period_set.close()
    
    except Exception as e:
        error_msg = "Error in process_stt_for_storerooms: " + str(e)
        raise MXApplicationException("scinvsummary", "erroroccured", [error_msg])


def update_stt_records(site_id, storeroom, fperiod_start, fperiod_end, 
                       existing_fperiod, new_fperiod, financial_period_mbo, 
                       modindex, orgid, userinfo):
    """
    Updates or creates TMG_INVSUMMARY records for a storeroom and financial period.
    
    Args:
        site_id: Site ID
        storeroom: Storeroom location
        fperiod_start: Financial period start date
        fperiod_end: Financial period end date
        existing_fperiod: Previous financial period name
        new_fperiod: Current financial period name
        financial_period_mbo: Financial period Mbo
        modindex: Mod filter value
        orgid: Organization ID
        userinfo: User information
    """
    stt_set = None
    prev_stt_set = None
    stt_hashmap = HashMap()
    
    try:
        if existing_fperiod == new_fperiod:
            # Same financial period - get existing records
            stt_set = get_sc_inv_summary_records(site_id, storeroom, existing_fperiod, False, 
                                                  financial_period_mbo, modindex, orgid, userinfo)
            
            i = 0
            while True:
                stt_mbo = stt_set.getMbo(i)
                if not stt_mbo:
                    break
                
                key = stt_mbo.getString("tmg_itemnum") + stt_mbo.getString("tmg_controlacc")
                stt_mbo.setValue("tmg_lastupdate", fperiod_end, MboConstants.NOACCESSCHECK)
                stt_hashmap.put(key, stt_mbo)
                
                i += 1
        
        else:
            # New financial period - roll forward from previous period
            prev_stt_set = get_sc_inv_summary_records(site_id, storeroom, existing_fperiod, True, 
                                                       financial_period_mbo, modindex, orgid, userinfo)
            
            stt_set = financial_period_mbo.getMboSet("$NEWSC_INVSUMMARY", "TMG_INVSUMMARY", "1=2")
            
            i = 0
            while True:
                prev_stt_mbo = prev_stt_set.getMbo(i)
                if not prev_stt_mbo:
                    break
                
                key = prev_stt_mbo.getString("tmg_itemnum") + prev_stt_mbo.getString("tmg_controlacc")
                
                # Create new record and copy from previous period
                stt_mbo = stt_set.add()
                stt_mbo.copyFromPreviousFPeriod(prev_stt_mbo)
                stt_mbo.setValue("tmg_financialperiod", new_fperiod, MboConstants.NOACCESSCHECK)
                stt_mbo.setValue("tmg_lastupdate", fperiod_end, MboConstants.NOACCESSCHECK)
                stt_hashmap.put(key, stt_mbo)
                
                i += 1
            
            prev_stt_set.close()
        
        # Process all transaction types and update STT records
        update_stt_from_trans(site_id, storeroom, stt_set, stt_hashmap, fperiod_start, 
                              fperiod_end, new_fperiod, modindex, orgid, userinfo)
        
        # Save and commit changes
        stt_set.save()
        stt_set.commit()
        stt_set.close()
        
        logger.debug("TMG_STTUpdate: Updated STT for storeroom=" + str(storeroom) + ", period=" + str(new_fperiod))
    
    except Exception as e:
        error_msg = "Error in update_stt_records: " + str(e)
        raise MXApplicationException("scinvsummary", "erroroccured", [error_msg])


def get_sc_inv_summary_records(site_id, storeroom, financial_period, is_previous, 
                                financial_period_mbo, modindex, orgid, userinfo):
    """
    Gets TMG_INVSUMMARY records for a storeroom and financial period.
    
    Args:
        site_id: Site ID
        storeroom: Storeroom location
        financial_period: Financial period name
        is_previous: True if getting previous period records (with extra filters)
        financial_period_mbo: Financial period Mbo
        modindex: Mod filter value
        orgid: Organization ID
        userinfo: User information
    
    Returns:
        MboSetRemote for TMG_INVSUMMARY
    """
    if is_previous:
        # Previous period: include extra filters for obsolete items and invcost existence
        if orgid == "ORG1":
            sql = ("orgid = '" + str(orgid) + "' AND siteid = '" + str(site_id) + 
                   "' AND tmg_storeloc = '" + str(storeroom) + "' AND tmg_financialperiod = '" + str(financial_period) + 
                   "' AND MOD(tmg_itemnum, 10) = " + str(modindex) +
                   " AND EXISTS (SELECT 'x' FROM invcost WHERE orgid = tmg_invsummary.orgid AND siteid = tmg_invsummary.siteid" +
                   " AND location = tmg_invsummary.tmg_storeloc AND controlacc = tmg_invsummary.tmg_controlacc AND itemnum = tmg_invsummary.tmg_itemnum)" +
                   " AND NOT EXISTS (SELECT 'x' FROM inventory WHERE itemnum = tmg_invsummary.tmg_itemnum" +
                   " AND location = tmg_invsummary.tmg_storeloc AND siteid = tmg_invsummary.siteid AND orgid = tmg_invsummary.orgid AND status='OBSOLETE'" +
                   " AND 0 = (SELECT NVL(SUM(curbal), 0) FROM invbalances WHERE itemnum = tmg_invsummary.tmg_itemnum" +
                   " AND location = tmg_invsummary.tmg_storeloc AND siteid = tmg_invsummary.siteid AND orgid = tmg_invsummary.orgid))")
        else:
            sql = ("orgid = '" + str(orgid) + "' AND siteid = '" + str(site_id) + 
                   "' AND tmg_storeloc = '" + str(storeroom) + "' AND tmg_financialperiod = '" + str(financial_period) + 
                   "' AND EXISTS (SELECT 'x' FROM invcost WHERE orgid = tmg_invsummary.orgid AND siteid = tmg_invsummary.siteid" +
                   " AND location = tmg_invsummary.tmg_storeloc AND controlacc = tmg_invsummary.tmg_controlacc AND itemnum = tmg_invsummary.tmg_itemnum)" +
                   " AND NOT EXISTS (SELECT 'x' FROM inventory WHERE itemnum = tmg_invsummary.tmg_itemnum" +
                   " AND location = tmg_invsummary.tmg_storeloc AND siteid = tmg_invsummary.siteid AND orgid = tmg_invsummary.orgid AND status='OBSOLETE'" +
                   " AND 0 = (SELECT NVL(SUM(curbal), 0) FROM invbalances WHERE itemnum = tmg_invsummary.tmg_itemnum" +
                   " AND location = tmg_invsummary.tmg_storeloc AND siteid = tmg_invsummary.siteid AND orgid = tmg_invsummary.orgid))")
    else:
        # Current period: simple filter
        if orgid == "ORG1":
            sql = ("orgid = '" + str(orgid) + "' AND siteid = '" + str(site_id) + 
                   "' AND tmg_storeloc = '" + str(storeroom) + "' AND tmg_financialperiod = '" + str(financial_period) + 
                   "' AND MOD(tmg_itemnum, 10) = " + str(modindex))
        else:
            sql = ("orgid = '" + str(orgid) + "' AND siteid = '" + str(site_id) + 
                   "' AND tmg_storeloc = '" + str(storeroom) + "' AND tmg_financialperiod = '" + str(financial_period) + "'")
    
    fp_set = financial_period_mbo.getMboSet("$TMG_INVSUMMARY", "TMG_INVSUMMARY", sql)
    
    return fp_set


def update_stt_from_trans(site_id, storeroom, stt_set, stt_hashmap, fperiod_start, 
                          fperiod_end, new_fperiod, modindex, orgid, userinfo):
    """
    Updates STT records from transaction tables (MATRECTRANS, MATUSETRANS, INVTRANS).
    Creates new STT records for new item/account combinations.
    
    Args:
        site_id: Site ID
        storeroom: Storeroom location
        stt_set: TMG_INVSUMMARY MboSet
        stt_hashmap: HashMap of existing STT records keyed by itemnum+controlacc
        fperiod_start: Financial period start date
        fperiod_end: Financial period end date
        new_fperiod: Financial period name
        modindex: Mod filter value
        orgid: Organization ID
        userinfo: User information
    """
    trans_array = ["matrec", "matuse", "invtrans"]
    
    for trans_type in trans_array:
        con = None
        stmt = None
        rs = None
        
        try:
            con = userinfo.getConnection()
            stmt = con.createStatement()
            
            # Get SQL for this transaction type
            if trans_type == "matrec":
                sql = get_matrec_trans_sql(site_id, storeroom, fperiod_start, fperiod_end, modindex, orgid)
            elif trans_type == "matuse":
                sql = get_matuse_trans_sql(site_id, storeroom, fperiod_start, fperiod_end, modindex, orgid)
            elif trans_type == "invtrans":
                sql = get_invtrans_sql(site_id, storeroom, fperiod_start, fperiod_end, modindex, orgid)
            
            stmt.executeQuery(sql)
            rs = stmt.getResultSet()
            
            # Process each transaction record
            while rs.next():
                control_acct = ""
                
                # Determine which account to use based on transaction type
                if trans_type == "matrec":
                    issuetype = rs.getString("issuetype")
                    fromstoreloc = rs.getString("fromstoreloc")
                    
                    # For outbound transfers, use credit account; otherwise use debit account
                    if ((issuetype in ["TRANSFER", "SHIPTRANSFER", "SHIPRECEIPT"] and fromstoreloc == storeroom) or 
                        issuetype == "KITBREAK"):
                        control_acct = rs.getString("glcreditacct")
                    else:
                        control_acct = rs.getString("gldebitacct")
                
                elif trans_type == "matuse":
                    control_acct = rs.getString("glcreditacct")
                
                elif trans_type == "invtrans":
                    control_acct = rs.getString("gldebitacct")
                
                # Look up existing STT record
                key_item_acct = rs.getString("itemnum") + control_acct
                tmg_inv_summary_mbo = stt_hashmap.get(key_item_acct)
                
                # Create new STT record if doesn't exist
                if not tmg_inv_summary_mbo:
                    tmg_inv_summary_mbo = stt_set.add()
                    tmg_inv_summary_mbo.setValue("tmg_storeloc", storeroom, MboConstants.NOACCESSCHECK)
                    tmg_inv_summary_mbo.setValue("tmg_lastupdate", fperiod_end, MboConstants.NOACCESSCHECK)
                    tmg_inv_summary_mbo.setValue("ORGID", orgid, 
                                                 MboConstants.NOVALIDATION_AND_NOACTION | MboConstants.NOACCESSCHECK)
                    tmg_inv_summary_mbo.setValue("SITEID", site_id, 
                                                 MboConstants.NOVALIDATION_AND_NOACTION | MboConstants.NOACCESSCHECK)
                    tmg_inv_summary_mbo.setValue("TMG_ITEMNUM", rs.getString("itemnum"), MboConstants.NOACCESSCHECK)
                    tmg_inv_summary_mbo.setValue("tmg_financialperiod", new_fperiod, MboConstants.NOACCESSCHECK)
                
                # Update STT record with transaction data
                if trans_type == "matrec":
                    tmg_inv_summary_mbo.updateFromMatrecTrans(rs)
                elif trans_type == "matuse":
                    tmg_inv_summary_mbo.updateFromMatuseTrans(rs)
                elif trans_type == "invtrans":
                    tmg_inv_summary_mbo.updateFromInvTrans(rs)
                
                # Add to hashmap if new record
                key = tmg_inv_summary_mbo.getString("tmg_itemnum") + tmg_inv_summary_mbo.getString("tmg_controlacc")
                if not stt_hashmap.containsKey(key):
                    stt_hashmap.put(key, tmg_inv_summary_mbo)
        
        except Exception as e:
            error_msg = "Error in update_stt_from_trans (" + trans_type + "): " + str(e)
            raise MXApplicationException("scinvsummary", "erroroccured", [error_msg])
        
        finally:
            close_all(stmt, rs)


def get_matrec_trans_sql(site_id, storeroom, fperiod_start, fperiod_end, modindex, orgid):
    """
    Builds SQL to retrieve aggregated MATRECTRANS records for STT processing.
    Handles receipts, transfers, invoices, kit operations, and shipping transactions.
    
    Args:
        site_id: Site ID
        storeroom: Storeroom location
        fperiod_start: Financial period start date
        fperiod_end: Financial period end date
        modindex: Mod filter value
        orgid: Organization ID
    
    Returns:
        String containing SQL query
    """
    # Base SQL - uses loadedcost for INVOICE, linecost for others
    sql = ("SELECT SUM(DECODE(issuetype, 'INVOICE', loadedcost, linecost)) linecost, " +
           "SUM(tax1) tax1, SUM(quantity) quantity, itemnum, issuetype, b.siteid, b.orgid, " +
           "NVL(fromstoreloc, 'NOSTORE') fromstoreloc, NVL(tostoreloc, 'NOSTORE') tostoreloc, " +
           "gldebitacct, glcreditacct, NVL(status, 'NOSTATUS') status, courier, receiptref " +
           "FROM matrectrans a, site b " +
           "WHERE ((a.siteid = '" + str(site_id) + "' AND a.siteid = b.siteid AND b.orgid = '" + str(orgid) + "') " +
           "OR (fromsiteid = '" + str(site_id) + "' AND a.fromsiteid = b.siteid AND b.orgid = '" + str(orgid) + "')) ")
    
    # Add mod filter for ORG1 org
    if orgid == "ORG1":
        sql += "AND MOD(itemnum, 10) = " + str(modindex) + " "
    
    # Transaction type filters
    sql += ("AND ((" +
            # Receipts and returns to storeroom (not rotating assets)
            "issuetype IN ('RECEIPT', 'RETURN') AND rotassetnum IS NULL AND tostoreloc = '" + str(storeroom) + "') " +
            # Transfers from HOLD to storeroom
            "OR (issuetype = 'TRANSFER' AND fromstoreloc = 'HOLD' AND tostoreloc = '" + str(storeroom) + "') " +
            # Inbound transfers to storeroom (complete, not from HOLD)
            "OR (issuetype = 'TRANSFER' AND fromstoreloc != tostoreloc AND (status = 'COMP' OR status IS NULL) " +
            "AND fromstoreloc != 'HOLD' AND tostoreloc = '" + str(storeroom) + "') " +
            # Outbound transfers from storeroom
            "OR (issuetype = 'TRANSFER' AND fromstoreloc != tostoreloc AND (status = 'COMP' OR status IS NULL) " +
            "AND fromstoreloc = '" + str(storeroom) + "') " +
            # Courier transfers from storeroom
            "OR (issuetype = 'TRANSFER' AND courier IS NOT NULL AND fromstoreloc = '" + str(storeroom) + "') " +
            # Rotating asset transfers without receipt (bin to bin excluded by from != to)
            "OR (issuetype = 'TRANSFER' AND receiptref IS NULL AND rotassetnum IS NOT NULL " +
            "AND tostoreloc = '" + str(storeroom) + "' AND fromstoreloc != tostoreloc) " +
            # Invoices with non-zero balance (uses totalcurbal)
            "OR (issuetype = 'INVOICE' AND totalcurbal != 0 AND tostoreloc = '" + str(storeroom) + "') " +
            # Kit operations
            "OR (issuetype IN ('KITBREAK', 'KITMAKE') AND tostoreloc = '" + str(storeroom) + "') " +
            # Ship transfer outbound from storeroom
            "OR (issuetype = 'SHIPTRANSFER' AND fromstoreloc = '" + str(storeroom) + "') " +
            # Ship receipt outbound from storeroom (not to HOLD)
            "OR (issuetype = 'SHIPRECEIPT' AND tostoreloc != 'HOLD' AND fromstoreloc = '" + str(storeroom) + "') " +
            # Ship receipt inbound to storeroom
            "OR (issuetype = 'SHIPRECEIPT' AND tostoreloc = '" + str(storeroom) + "') " +
            # Ship return to storeroom
            "OR (issuetype = 'SHIPRETURN' AND tostoreloc = '" + str(storeroom) + "')) ")
    
    # Date range and tool exclusion
    sql += ("AND transdate BETWEEN TO_DATE('" + str(fperiod_start) + "', 'YYYY-MM-DD HH24:MI:SS') " +
            "AND TO_DATE('" + str(fperiod_end) + "', 'YYYY-MM-DD HH24:MI:SS') " +
            "AND linetype != 'TOOL' " +
            "GROUP BY itemnum, issuetype, b.siteid, b.orgid, NVL(fromstoreloc, 'NOSTORE'), " +
            "NVL(tostoreloc, 'NOSTORE'), gldebitacct, glcreditacct, NVL(status, 'NOSTATUS'), courier, receiptref")
    
    return sql


def get_matuse_trans_sql(site_id, storeroom, fperiod_start, fperiod_end, modindex, orgid):
    """
    Builds SQL to retrieve aggregated MATUSETRANS records for STT processing.
    Handles issues, returns, and kit operations.
    
    Args:
        site_id: Site ID
        storeroom: Storeroom location
        fperiod_start: Financial period start date
        fperiod_end: Financial period end date
        modindex: Mod filter value
        orgid: Organization ID
    
    Returns:
        String containing SQL query
    """
    sql = ("SELECT SUM(linecost) linecost, SUM(quantity) quantity, itemnum, issuetype, " +
           "glcreditacct, gldebitacct, storeloc, siteid, orgid " +
           "FROM matusetrans " +
           "WHERE siteid = '" + str(site_id) + "' " +
           "AND orgid = '" + str(orgid) + "' " +
           "AND storeloc = '" + str(storeroom) + "' ")
    
    # Add mod filter for ORG1 org
    if orgid == "ORG1":
        sql += "AND MOD(itemnum, 10) = " + str(modindex) + " "
    
    # Transaction type filters
    sql += ("AND issuetype IN ('ISSUE', 'RETURN', 'KITMAKE', 'KITBREAK') " +
            "AND transdate BETWEEN TO_DATE('" + str(fperiod_start) + "', 'YYYY-MM-DD HH24:MI:SS') " +
            "AND TO_DATE('" + str(fperiod_end) + "', 'YYYY-MM-DD HH24:MI:SS') " +
            "AND linetype != 'TOOL' " +
            "GROUP BY itemnum, issuetype, glcreditacct, gldebitacct, storeloc, siteid, orgid")
    
    return sql


def get_invtrans_sql(site_id, storeroom, fperiod_start, fperiod_end, modindex, orgid):
    """
    Builds SQL to retrieve aggregated INVTRANS records for STT processing.
    Handles balance and cost adjustments.
    
    Args:
        site_id: Site ID
        storeroom: Storeroom location
        fperiod_start: Financial period start date
        fperiod_end: Financial period end date
        modindex: Mod filter value
        orgid: Organization ID
    
    Returns:
        String containing SQL query
    """
    sql = ("SELECT SUM(linecost) linecost, SUM(quantity) quantity, itemnum, transtype, " +
           "gldebitacct, glcreditacct, storeloc, siteid, orgid " +
           "FROM invtrans " +
           "WHERE siteid = '" + str(site_id) + "' " +
           "AND orgid = '" + str(orgid) + "' " +
           "AND storeloc = '" + str(storeroom) + "' ")
    
    # Add mod filter for ORG1 org
    if orgid == "ORG1":
        sql += "AND MOD(itemnum, 10) = " + str(modindex) + " "
    
    # Transaction type filters
    sql += ("AND transtype IN ('CURBALADJ', 'AVGCSTADJ', 'RECBALADJ') " +
            "AND transdate BETWEEN TO_DATE('" + str(fperiod_start) + "', 'YYYY-MM-DD HH24:MI:SS') " +
            "AND TO_DATE('" + str(fperiod_end) + "', 'YYYY-MM-DD HH24:MI:SS') " +
            "AND EXISTS (SELECT 'x' FROM item WHERE itemnum = invtrans.itemnum AND itemtype != 'TOOL') " +
            "GROUP BY itemnum, transtype, gldebitacct, glcreditacct, storeloc, siteid, orgid")
    
    return sql


def close_all(stmt, rs):
    """
    Closes JDBC statement and result set resources.
    
    Args:
        stmt: Statement object to close
        rs: ResultSet object to close
    """
    try:
        if rs:
            rs.close()
        if stmt:
            stmt.close()
    except Exception as e:
        logger.error("Error closing database resources: " + str(e))


# Entry point
if __name__ == "__main__" or __name__ == "__builtin__":
    main()
