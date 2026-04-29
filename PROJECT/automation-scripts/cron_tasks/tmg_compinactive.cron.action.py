################
# Script:
# Cron Task Action Launch Point
#
# Launch Point: TMG_COMPINACTIVE.CRON.ACTION
# Object: N/A (Cron Task)
# Action: Cron Task Instance Execution
#
# Author: Converted from Java CronTask (TMG_CompInactiveCronTask.java)
#
# Naming Convention: tmg_compinactive.cron.action.py
#
# Original Java: TMG_CompInactiveCronTask.java (tmg.app.company package)
# Conversion Date: 2025-11-06
#
# Description:
#   Inactivates suppliers (COMPANIES) when there has been a lack of purchasing
#   activity for a specified period of time (5 years = 1825 days).
#   
#   For each company in each organization, checks:
#   1. Company is not listed as RFQ bidder in last 5 years
#   2. No open Purchase Orders with this vendor in last 5 years
#   3. All contracts with this vendor are closed for 5 years
#   4. Company is not listed as primary vendor on any inventory items
#   
#   If all conditions are met, sets COMPANIES.TMG_STATUS = 'INACTIVE'.
#   The field validation then checks if company is inactive in all orgs,
#   and if so, sets COMPMASTER.DISABLED = True.
#
# Parameters: None
#
# Revision:
# Date        User                        Comment
# 2025-11-06  System                      Converted from Java CronTask to Python automation script
# 2008-05-07  Sudha Badarinarayana        Original Java creation
# 2010-03-19  Sujatha Shanmugam           TR 16957 - Close MboSet
################

from psdi.mbo import MboConstants
from psdi.server import MXServer
from psdi.util.logging import MXLogger
from java.util import Date, GregorianCalendar, Calendar
from java.rmi import RemoteException

# Initialize logger
logger = MXServer.getMXServer().lookup("LOGGING")
scriptName = "TMG_COMPINACTIVE.CRON.ACTION"

# Constants
INACTIVE_DAYS = 1825  # 5 years

def main():
    """
    Main cron task execution function.
    Inactivates suppliers with no purchasing activity for 5 years.
    """
    try:
        logger.info(scriptName + ": Starting company inactivation cron task")
        
        mxServer = MXServer.getMXServer()
        userInfo = mxServer.getSystemUserInfo()
        
        # Get all organizations
        orgSet = None
        try:
            orgSet = mxServer.getMboSet("ORGANIZATION", userInfo)
            orgIndex = 0
            orgMbo = orgSet.getMbo(orgIndex)
            
            while orgMbo is not None:
                orgId = orgMbo.getString("orgid")
                logger.info(scriptName + ": Processing organization: " + orgId)
                
                # Process companies in this organization
                processOrganizationCompanies(mxServer, userInfo, orgMbo)
                
                orgIndex += 1
                orgMbo = orgSet.getMbo(orgIndex)
                
            logger.info(scriptName + ": Company inactivation completed successfully")
            
        finally:
            closeMboSet(orgSet)
            
    except Exception, e:
        errorMsg = scriptName + ": Cron task failed with exception"
        logger.error(errorMsg, e)
        # Re-raise to mark cron task as failed
        raise


def processOrganizationCompanies(mxServer, userInfo, orgMbo):
    """
    Process all companies in an organization to check for inactivation.
    
    Args:
        mxServer: MXServer instance
        userInfo: UserInfo for queries
        orgMbo: Organization MBO
    """
    compSet = None
    try:
        orgId = orgMbo.getString("orgid")
        
        # Get companies for this organization (not already INACTIVE)
        from psdi.mbo import SqlFormat
        sqf = SqlFormat(orgMbo, "orgid = :1")
        sqf.setObject(1, "COMPANIES", "company", orgId)
        
        compSet = orgMbo.getMboSet("$companies", "COMPANIES", sqf.format())
        whereClause = "TMG_STATUS not in ('INACTIVE')"
        compSet.setWhere(whereClause)
        compSet.reset()
        
        logger.debug(scriptName + ": Found " + str(compSet.count()) + 
                    " active companies in org " + orgId)
        
        # Process each company
        compIndex = 0
        compMbo = compSet.getMbo(compIndex)
        
        while compMbo is not None:
            company = compMbo.getString("company")
            
            try:
                # Check if company can be inactivated
                if canInactivateCompany(mxServer, compMbo):
                    logger.info(scriptName + ": Inactivating company " + company + 
                               " in org " + orgId)
                    
                    # Set status to INACTIVE
                    compMbo.setValue("TMG_STATUS", "INACTIVE", MboConstants.NOACCESSCHECK)
                    
                    # Save - this triggers field validation which may set
                    # COMPANIES.DISABLED and COMPMASTER.DISABLED
                    compMbo.getThisMboSet().save()
                    
                    logger.info(scriptName + ": Successfully inactivated company " + company)
                else:
                    logger.debug(scriptName + ": Company " + company + 
                                " does not meet inactivation criteria")
                    
            except Exception, e:
                # If validation fails, log and continue with next company
                logger.warn(scriptName + ": Could not inactivate company " + company + 
                           " - validation failed: " + str(e))
                # Don't rollback - continue with next company
                pass
            
            compIndex += 1
            compMbo = compSet.getMbo(compIndex)
            
    finally:
        closeMboSet(compSet)


def canInactivateCompany(mxServer, compMbo):
    """
    Check if a company meets all criteria for inactivation.
    
    Args:
        mxServer: MXServer instance
        compMbo: Company MBO to check
        
    Returns:
        bool: True if company can be inactivated, False otherwise
    """
    try:
        # Check 1: Not listed as RFQ bidder in last 5 years
        if vendorExistsAsRFQBidder(mxServer, compMbo):
            logger.debug(scriptName + ": Company " + compMbo.getString("company") + 
                        " is active RFQ bidder")
            return False
        
        # Check 2: No open POs in last 5 years
        if openPOExists(mxServer, compMbo):
            logger.debug(scriptName + ": Company " + compMbo.getString("company") + 
                        " has open POs")
            return False
        
        # Check 3: No open contracts in last 5 years
        if openContractsExist(mxServer, compMbo):
            logger.debug(scriptName + ": Company " + compMbo.getString("company") + 
                        " has open contracts")
            return False
        
        # Check 4: Not listed as primary vendor on inventory
        if companyExistsAsPrimaryVendor(mxServer, compMbo):
            logger.debug(scriptName + ": Company " + compMbo.getString("company") + 
                        " is primary vendor on inventory")
            return False
        
        # All checks passed
        return True
        
    except Exception, e:
        logger.error(scriptName + ": Error checking company " + 
                    compMbo.getString("company"), e)
        return False


def vendorExistsAsRFQBidder(mxServer, compMbo):
    """
    Check if company is listed as RFQ bidder in last 5 years.
    
    Returns:
        bool: True if active RFQ bidder, False otherwise
    """
    rfqVendorSet = None
    try:
        from psdi.mbo import SqlFormat
        
        company = compMbo.getString("company")
        orgId = compMbo.getString("orgid")
        currentDate = mxServer.getDate()
        
        # Get RFQ vendor records
        sqf = SqlFormat(compMbo, "vendor = :1 and orgid = :2")
        sqf.setObject(1, "RFQVENDOR", "vendor", company)
        sqf.setObject(2, "RFQVENDOR", "orgid", orgId)
        
        rfqVendorSet = compMbo.getMboSet("$rfqvendor", "RFQVENDOR", sqf.format())
        
        if rfqVendorSet.isEmpty():
            return False
        
        # Check each RFQ vendor record
        index = 0
        rfqVendorMbo = rfqVendorSet.getMbo(index)
        
        while rfqVendorMbo is not None:
            rfqStatusSet = None
            try:
                # Get most recent RFQ status
                sqf2 = SqlFormat(rfqVendorMbo, "rfqnum = :1 and siteid = :2")
                sqf2.setObject(1, "RFQSTATUS", "rfqnum", rfqVendorMbo.getString("rfqnum"))
                sqf2.setObject(2, "RFQSTATUS", "siteid", rfqVendorMbo.getString("siteid"))
                
                rfqStatusSet = compMbo.getMboSet("$rfqstatus", "RFQSTATUS", sqf2.format())
                rfqStatusSet.setOrderBy("changedate desc")
                rfqStatusSet.reset()
                
                if not rfqStatusSet.isEmpty():
                    rfqStatusMbo = rfqStatusSet.getMbo(0)
                    changeDate = rfqStatusMbo.getDate("ChangeDate")
                    
                    # Check if change date + 1825 days < current date
                    if not isDateOlderThan(changeDate, INACTIVE_DAYS, currentDate):
                        # Found recent RFQ activity
                        return True
                        
            finally:
                closeMboSet(rfqStatusSet)
            
            index += 1
            rfqVendorMbo = rfqVendorSet.getMbo(index)
        
        return False
        
    finally:
        closeMboSet(rfqVendorSet)


def openPOExists(mxServer, compMbo):
    """
    Check if company has open POs or POs closed within last 5 years.
    
    Returns:
        bool: True if open POs exist, False otherwise
    """
    poSet = None
    try:
        from psdi.mbo import SqlFormat, Mbo
        
        company = compMbo.getString("company")
        orgId = compMbo.getString("orgid")
        currentDate = mxServer.getDate()
        
        # Get PO records for this vendor
        sqf = SqlFormat(compMbo, "vendor = :1 and orgid = :2")
        sqf.setObject(1, "PO", "vendor", company)
        sqf.setObject(2, "PO", "orgid", orgId)
        
        poSet = compMbo.getMboSet("$po", "PO", sqf.format())
        
        if poSet.isEmpty():
            return False
        
        # Check each PO
        index = 0
        poMbo = poSet.getMbo(index)
        
        while poMbo is not None:
            # Get internal status value
            poStatus = poMbo.getTranslator().toInternalString("POSTATUS", 
                                                               poMbo.getString("status"))
            
            if poStatus == "CLOSE":
                # Check if status date + 1825 days < current date
                statusDate = poMbo.getDate("StatusDate")
                
                if not isDateOlderThan(statusDate, INACTIVE_DAYS, currentDate):
                    # PO closed within last 5 years
                    return True
            else:
                # PO is not closed
                return True
            
            index += 1
            poMbo = poSet.getMbo(index)
        
        return False
        
    finally:
        closeMboSet(poSet)


def openContractsExist(mxServer, compMbo):
    """
    Check if company has open contracts or contracts closed within last 5 years.
    
    Returns:
        bool: True if open contracts exist, False otherwise
    """
    contractSet = None
    try:
        from psdi.mbo import SqlFormat, Mbo
        
        company = compMbo.getString("company")
        orgId = compMbo.getString("orgid")
        currentDate = mxServer.getDate()
        
        # Get contract records for this vendor
        sqf = SqlFormat(compMbo, "vendor = :1 and orgid = :2")
        sqf.setObject(1, "CONTRACT", "vendor", company)
        sqf.setObject(2, "CONTRACT", "orgid", orgId)
        
        contractSet = compMbo.getMboSet("$contract", "CONTRACT", sqf.format())
        
        if contractSet.isEmpty():
            return False
        
        # Check each contract
        index = 0
        contractMbo = contractSet.getMbo(index)
        
        while contractMbo is not None:
            # Get internal status value
            contractStatus = contractMbo.getTranslator().toInternalString("CONTRACTSTATUS", 
                                                                           contractMbo.getString("status"))
            
            if contractStatus == "CLOSE":
                # Check if status date + 1825 days < current date
                statusDate = contractMbo.getDate("StatusDate")
                
                if not isDateOlderThan(statusDate, INACTIVE_DAYS, currentDate):
                    # Contract closed within last 5 years
                    return True
            else:
                # Contract is not closed
                return True
            
            index += 1
            contractMbo = contractSet.getMbo(index)
        
        return False
        
    finally:
        closeMboSet(contractSet)


def companyExistsAsPrimaryVendor(mxServer, compMbo):
    """
    Check if company is listed as primary vendor on any inventory items.
    
    Returns:
        bool: True if company is primary vendor, False otherwise
    """
    invSet = None
    try:
        from psdi.mbo import SqlFormat, Mbo
        
        company = compMbo.getString("company")
        orgId = compMbo.getString("orgid")
        
        # Get item set ID for this organization
        from psdi.app.site import SiteServiceRemote
        appService = compMbo.getMboServer()
        siteService = mxServer.lookup("SITE")
        itemSetID = siteService.getItemSetIdForOrg(compMbo.getUserInfo(), orgId)
        
        # Get inventory records where this company is primary vendor
        sqf = SqlFormat(compMbo, "vendor = :1 and orgid = :2 and itemsetid = :3")
        sqf.setObject(1, "INVENTORY", "vendor", company)
        sqf.setObject(2, "INVENTORY", "orgid", orgId)
        sqf.setObject(3, "INVENTORY", "itemsetid", itemSetID)
        
        invSet = compMbo.getMboSet("$inventory", "INVENTORY", sqf.format())
        
        return not invSet.isEmpty()
        
    finally:
        closeMboSet(invSet)


def isDateOlderThan(dateToCheck, daysToAdd, compareDate):
    """
    Check if dateToCheck + daysToAdd is before compareDate.
    
    Args:
        dateToCheck: Date to check
        daysToAdd: Number of days to add
        compareDate: Date to compare against
        
    Returns:
        bool: True if dateToCheck + daysToAdd < compareDate
    """
    calendar = GregorianCalendar()
    calendar.setTime(dateToCheck)
    calendar.add(Calendar.DATE, daysToAdd)
    newDate = calendar.getTime()
    
    return newDate.before(compareDate)


def closeMboSet(mboSet):
    """
    Safely close an MboSet.
    
    Args:
        mboSet: MboSet to close
    """
    if mboSet is not None:
        try:
            mboSet.close()
        except:
            pass


# Execute main function
main()
