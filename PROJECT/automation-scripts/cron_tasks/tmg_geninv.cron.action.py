# =============================================================================
# Script Information
# =============================================================================
# Script Name: TMG_GENINV.CRON.ACTION
# Launch Point Type: OBJECT
# Active: True
# Debug Mode: False
#
# =============================================================================
# Description:
# =============================================================================
# Create Invoice, invoice line and auto-approve invoice for contract labor 
# timesheet. Processes timesheets in APPR status with tmg_tserr = 'PASS', 
# creates invoices, and moves timesheets to PNDINVOICED status upon approval.
#
# Timesheet Processing Flow:
# 1. Retrieve unique combinations of SITEID/PO/CONTRACTOR_INVOICE from 
#    approved timesheets
# 2. For each combination, change TS status to PROCESSING
# 3. Create invoice and invoice lines from timesheet lines
# 4. Auto-approve invoice if validation passes
# 5. Move TS to PNDINVOICED status on success, EDIT status on failure
#
# =============================================================================
# Author: Converted from TMG_GenInvCronTask.java
# Naming Convention: TMG_GenInvCronTask.java
#
# =============================================================================
# Revision History:
# =============================================================================
# Date         Author     Description
# 04/21/2010   SS         TR 17935 - Match invoice line description to PO line
# 05/28/2010   AK         TR16881 fix
# 03/10/2011   SS         TR 21072 - Group TS lines by refwo, gldebitacct, linetype, polinenum
# 06/27/2011   RKG        CC4778243-1 - Include negative timesheet line costs
# 07/22/2011   RKG        CC4778243-1 - Governance Item 21180 amendments
# 07/26/2011   RKG        Code review recommendations
# 07/26/2011   RKG        Update tmg_statusdate and tmg_tserrdate at invoice creation/cancellation
# 07/26/2011   RKG        Invoice line not created when cost equals 0
# 11/30/2011   SC         CC5044982-2 - Removed unused TMG_TSADDR MBOSET code
# 04/02/2012   SS         Complete rewrite for performance improvement
# 04/03/2012   SS         Debug statement fix for createInvoiceAndInvoiceLines
# 04/05/2012   SS         Closed open mbos
# 04/18/2012   SS         Added siteid, contractor invoice as cron parameters
# 04/20/2012   SS         Set timesheet status to PROCESSING when picked up
# 04/24/2012   SS         Committed processing state once timesheet is picked up
# 04/27/2012   SS         Delete invoice with only one zero-cost invoice line
# 05/07/2012   SS         Added order by clause on retrieving unique combinations
# 06/25/2012   SS         CC5044982-20 - Separate labtrans creation; set to PNDINVOICED on approval
# 08/18/2014   SS         Modify createInvoiceLine to set details directly
# 04/11/2016   -          PPM 30825 - Move TS to Invoice if approved even with interface failure
# =============================================================================

from java.util import HashMap, ArrayList
from psdi.mbo import MboConstants
from psdi.server import MXServer
from psdi.util import MXApplicationException
from psdi.app.common import TaxUtility
from java.sql import SQLException
from java.lang import Thread

def main():
    """
    Main function to process contract labor timesheets and create invoices.
    """
    # Initialize logger
    logger = MXServer.getMXServer().lookup("LOGGING")
    logger.debug("TMG_GenInvCronTask.cronAction enter")
    
    # Get userInfo and parameters
    userInfo = mbo.getUserInfo()
    orgParameter = croninstance.getParamAsString("ORGID")
    siteIdParameter = croninstance.getParamAsString("SITEID")
    contrInvoiceParameter = croninstance.getParamAsString("CONTRACTOR_INVOICE")
    
    try:
        # Validate required parameters
        if orgParameter is None or orgParameter == "":
            raise MXApplicationException("clrinvoice", "orgnotfound")
        
        # Format optional parameters
        siteWhereClause = None
        contractInvoiceWhereClause = None
        
        if siteIdParameter is not None:
            siteWhereClause = formatCronParameter(siteIdParameter, logger)
        
        if contrInvoiceParameter is not None:
            contractInvoiceWhereClause = formatCronParameter(contrInvoiceParameter, logger)
        
        # Get list of organizations to process
        orgList = getOrgList(orgParameter, logger)
        
        # Process each organization
        for orgid in orgList:
            logger.debug("Processing organization: " + str(orgid))
            
            # Get organization MBO
            orgRemote = getOrgInfo(orgid, userInfo, logger)
            
            # Get unique combinations of SITEID/PO/CONTRACTOR_INVOICE from timesheets
            uniqueCombinationFromTS = getUniquePOVendorContInvoiceFromTS(
                orgid, siteWhereClause, contractInvoiceWhereClause, userInfo, logger)
            
            # Process each unique combination
            for uniqueCombHashMap in uniqueCombinationFromTS:
                TSSet = None
                TSLineSet = None
                tsNumList = None
                invoiceMbo = None
                
                try:
                    # Change timesheet status to PROCESSING
                    changeTSStatusToProcessing(uniqueCombHashMap, orgid, orgRemote, userInfo, logger)
                    
                    # Get timesheet set in PROCESSING status
                    TSSet = getTSSet(uniqueCombHashMap, "PROCESSING", orgid, orgRemote, userInfo, logger)
                    
                    # Build list of timesheet numbers
                    tsNumList = buildTSNumList(TSSet, logger)
                    
                    # Get timesheet line set
                    TSLineSet = getTSLineSet(tsNumList, orgid, orgRemote, userInfo, logger)
                    
                    # Create invoice and invoice lines
                    invoiceMbo = createInvoiceAndInvoiceLines(
                        TSSet, TSLineSet, uniqueCombHashMap, orgid, orgRemote, userInfo, logger)
                    
                    # Approve invoice if validation passes
                    if invoiceMbo is not None:
                        if canApproveInvoice(invoiceMbo, TSSet, logger):
                            changeInvoiceStatus(invoiceMbo, "APPR", logger)
                            changeTSStatus(TSSet, "PNDINVOICED", "PASS", "", invoiceMbo, logger)
                    
                    # Save and close MBOs
                    saveAndCloseMbos(invoiceMbo, TSSet, TSLineSet, logger)
                
                except Exception as e:
                    logger.error("Full StackTrace", e)
                    
                    try:
                        # PPM 30825: Move TS to Invoice if invoice is approved even with interface failure
                        if invoiceMbo is not None and invoiceMbo.getString("status") == "APPR":
                            changeTSStatus(TSSet, "PNDINVOICED", "PASS", "", invoiceMbo, logger)
                        else:
                            changeTSStatus(TSSet, "EDIT", "FAIL", str(e), invoiceMbo, logger)
                        
                        saveAndCloseMbos(invoiceMbo, TSSet, TSLineSet, logger)
                    
                    except Exception as t:
                        logger.error("Timesheets " + str(tsNumList) + " failed to change status to EDIT due to " + str(t))
                        logger.error("Below is the stacktrace", t)
                        closeMbos(invoiceMbo, TSSet, TSLineSet, logger)
    
    except Exception as e:
        logger.error("Full StackTrace", e)
    
    logger.debug("TMG_GenInvCronTask.cronAction exit")


def getOrgList(orgParameter, logger):
    """
    Retrieve the list of organizations from the comma-delimited parameter.
    
    Args:
        orgParameter: Comma-separated list of organization IDs
        logger: MXLogger instance
    
    Returns:
        ArrayList of organization IDs
    """
    logger.debug("TMG_GenInvCronTask.getOrgList enter with orgParameter: " + str(orgParameter))
    
    orgList = ArrayList()
    tokens = orgParameter.split(",")
    
    for token in tokens:
        orgList.add(token.strip())
    
    logger.debug("TMG_GenInvCronTask.getOrgList exit")
    return orgList


def formatCronParameter(cronParameter, logger):
    """
    Format comma-delimited cron parameter into SQL IN clause format.
    
    Args:
        cronParameter: Comma-separated parameter values
        logger: MXLogger instance
    
    Returns:
        Formatted string for SQL IN clause (e.g., "'VAL1','VAL2','VAL3'")
    """
    logger.debug("TMG_GenInvCronTask.formatCronParameter enter with cronParameter: " + str(cronParameter))
    
    tokens = cronParameter.split(",")
    sqlBuffer = []
    
    for i, token in enumerate(tokens):
        sqlBuffer.append("'" + token.strip() + "'")
    
    result = ",".join(sqlBuffer)
    
    logger.debug("TMG_GenInvCronTask.formatCronParameter exit")
    return result


def getOrgInfo(orgid, userInfo, logger):
    """
    Retrieve the organization MBO for the processing orgid.
    
    Args:
        orgid: Organization ID
        userInfo: UserInfo instance
        logger: MXLogger instance
    
    Returns:
        Organization MBO
    """
    from psdi.mbo import SqlFormat
    
    logger.debug("TMG_GenInvCronTask.getOrgInfo: enter with orgid: " + str(orgid))
    
    sqf1 = SqlFormat(userInfo, "orgid = :1")
    sqf1.setObject(1, "ORGANIZATION", "orgid", orgid)
    
    getOrgSet = MXServer.getMXServer().getMboSet("ORGANIZATION", userInfo)
    getOrgSet.setWhere(sqf1.format())
    getOrgSet.reset()
    
    orgMbo = getOrgSet.getMbo(0)
    getOrgSet.close()
    
    logger.debug("TMG_GenInvCronTask.getOrgInfo: exit")
    return orgMbo


def getUniquePOVendorContInvoiceFromTS(orgid, siteWhereClause, contractInvoiceWhereClause, userInfo, logger):
    """
    Retrieve unique combination of PO, contractor invoice, and site ID from
    approved and validated timesheets for the processing organization.
    
    Args:
        orgid: Organization ID
        siteWhereClause: Optional site filter for SQL WHERE clause
        contractInvoiceWhereClause: Optional contractor invoice filter
        userInfo: UserInfo instance
        logger: MXLogger instance
    
    Returns:
        ArrayList of HashMaps containing unique combinations
    """
    from psdi.mbo import SqlFormat
    
    logger.debug("TMG_GenInvCronTask.getUniquePOVendorContInvoiceFromTS: enter with orgid: " + str(orgid))
    
    uniqueTSList = ArrayList()
    connection = None
    statement = None
    resultSet = None
    
    try:
        connection = userInfo.getConnection()
        statement = connection.createStatement()
        
        # Build SQL query
        sqlQuery = "select distinct siteid, tmg_ponum, tmg_contrinvoicenum "
        sqlQuery += " from tmg_ts where tmg_status = 'APPR' and tmg_tserr = 'PASS' and orgid = '" + orgid + "'"
        
        if siteWhereClause is not None and siteWhereClause != "":
            sqlQuery += " and siteid in (" + siteWhereClause + ")"
        
        if contractInvoiceWhereClause is not None and contractInvoiceWhereClause != "":
            sqlQuery += " and tmg_contrinvoicenum in (" + contractInvoiceWhereClause + ")"
        
        sqlQuery += " order by siteid, tmg_ponum, tmg_contrinvoicenum"
        
        sqf = SqlFormat(userInfo, sqlQuery)
        resultSet = statement.executeQuery(sqf.format())
        
        # Process results
        while resultSet.next():
            uniqueTSMap = HashMap()
            uniqueTSMap.put("siteId", resultSet.getString("siteid"))
            uniqueTSMap.put("ponum", resultSet.getString("tmg_ponum"))
            uniqueTSMap.put("contractinvoice", resultSet.getString("tmg_contrinvoicenum"))
            uniqueTSList.add(uniqueTSMap)
    
    except SQLException as se:
        msg = [str(se)]
        raise MXApplicationException("clrinvoice", "erroroccured", msg)
    
    finally:
        closeAll(statement, resultSet, logger)
    
    logger.debug("TMG_GenInvCronTask.getUniquePOVendorContInvoiceFromTS exit with uniqueList count: " + str(uniqueTSList.size()))
    return uniqueTSList


def getTSSet(uniqueTSHashMap, tsStatus, orgid, orgRemote, userInfo, logger):
    """
    Get the timesheet set for the given PO, contractor invoice, site ID, and orgid.
    
    Args:
        uniqueTSHashMap: HashMap containing siteid, ponum, contractinvoice
        tsStatus: Timesheet status to filter by
        orgid: Organization ID
        orgRemote: Organization MBO
        userInfo: UserInfo instance
        logger: MXLogger instance
    
    Returns:
        Timesheet MboSet
    """
    from psdi.mbo import SqlFormat
    
    contractinvoice = uniqueTSHashMap.get("contractinvoice")
    siteid = uniqueTSHashMap.get("siteId")
    ponum = uniqueTSHashMap.get("ponum")
    
    logger.debug("TMG_GenInvCronTask.getTSSet enter with siteid/po/vendor invoice: " + 
                 str(siteid) + "/" + str(ponum) + "/" + str(contractinvoice))
    
    # Build SQL where clause
    if contractinvoice is None or contractinvoice == "":
        sqlTS = " orgid = :1 and siteid = :2 and tmg_ponum = :3 and tmg_contrinvoicenum is null "
        sqlTS += " and tmg_status = '" + tsStatus + "' and tmg_tserr = 'PASS' "
    else:
        sqlTS = " orgid = :1 and siteid = :2 and tmg_ponum = :3 and tmg_contrinvoicenum = '" + contractinvoice + "'"
        sqlTS += " and tmg_status = '" + tsStatus + "' and tmg_tserr = 'PASS' "
    
    sqfTS = SqlFormat(userInfo, sqlTS)
    sqfTS.setObject(1, "TMG_TS", "orgid", orgid)
    sqfTS.setObject(2, "TMG_TS", "siteid", siteid)
    sqfTS.setObject(3, "TMG_TS", "tmg_ponum", ponum)
    
    TSSet = orgRemote.getMboSet("$TMG_TS", "TMG_TS", sqfTS.format())
    
    logger.debug("TMG_GenInvCronTask.getTSSet exit")
    return TSSet


def changeTSStatusToProcessing(uniqueCombHashMap, orgid, orgRemote, userInfo, logger):
    """
    Change timesheet status to PROCESSING before invoice creation.
    
    Args:
        uniqueCombHashMap: HashMap containing siteid, ponum, contractinvoice
        orgid: Organization ID
        orgRemote: Organization MBO
        userInfo: UserInfo instance
        logger: MXLogger instance
    """
    TSSet = getTSSet(uniqueCombHashMap, "APPR", orgid, orgRemote, userInfo, logger)
    changeTSStatus(TSSet, "PROCESSING", "PASS", None, None, logger)
    TSSet.save()
    TSSet.commit()
    TSSet.close()


def buildTSNumList(TSSet, logger):
    """
    Build comma-separated list of timesheet numbers.
    
    Args:
        TSSet: Timesheet MboSet
        logger: MXLogger instance
    
    Returns:
        Comma-separated string of timesheet numbers in SQL format
    """
    logger.debug("TMG_GenInvCronTask.buildTSNumList enter")
    
    TSNumList = []
    
    for i in range(TSSet.count()):
        tsMbo = TSSet.getMbo(i)
        if tsMbo is not None:
            TSNumList.append("'" + tsMbo.getString("tmg_tsnum") + "'")
    
    result = ",".join(TSNumList)
    
    logger.debug("TMG_GenInvCronTask.buildTSNumList exit with TSNumList: " + result)
    return result


def getTSLineSet(TSNumList, orgid, orgRemote, userInfo, logger):
    """
    Get timesheet line set for the given timesheet numbers.
    
    Args:
        TSNumList: Comma-separated list of timesheet numbers
        orgid: Organization ID
        orgRemote: Organization MBO
        userInfo: UserInfo instance
        logger: MXLogger instance
    
    Returns:
        Timesheet line MboSet
    """
    from psdi.mbo import SqlFormat
    
    logger.debug("TMG_GenInvCronTask.getTSLineSet enter with TSNumList: " + str(TSNumList))
    
    sqlTSLine = " orgid = :1 and Sc_linecost != 0 and tmg_tsnum in (" + TSNumList + ")"
    
    sqfTSLine = SqlFormat(userInfo, sqlTSLine)
    sqfTSLine.setObject(1, "TMG_TSLINE", "orgid", orgid)
    
    TSLineSet = orgRemote.getMboSet("$TMG_TSLINE", "TMG_TSLINE", sqfTSLine.format())
    
    logger.debug("TMG_GenInvCronTask.getTSLineSet exit")
    return TSLineSet


def createInvoiceAndInvoiceLines(TSSet, TSLineSet, uniqueCombHashMap, orgid, orgRemote, userInfo, logger):
    """
    Create invoice and invoice lines for the processing timesheets.
    
    Args:
        TSSet: Timesheet MboSet
        TSLineSet: Timesheet line MboSet
        uniqueCombHashMap: HashMap containing siteid, ponum, contractinvoice
        orgid: Organization ID
        orgRemote: Organization MBO
        userInfo: UserInfo instance
        logger: MXLogger instance
    
    Returns:
        Invoice MBO or None
    """
    logger.debug("TMG_GenInvCronTask.createInvoiceAndInvoiceLines enter with siteid/po/vendor invoice: " + 
                 str(uniqueCombHashMap.get("siteId")) + "/" + 
                 str(uniqueCombHashMap.get("ponum")) + "/" + 
                 str(uniqueCombHashMap.get("contractinvoice")))
    
    invoiceMbo = None
    paySiteCompany = None
    errDescription = None
    
    # Check if timesheet lines exist and have non-zero cost
    if TSLineSet is not None and not TSLineSet.isEmpty():
        # Get pay site company
        paySiteCompany = getPaySiteCompany(TSSet, logger)
        
        if paySiteCompany is None:
            errDescription = "Unable to create invoice. No Pay Site Vendor available for this Vendor on the PO"
            logger.error(errDescription)
            changeTSStatus(TSSet, "EDIT", "FAIL", errDescription, None, logger)
        else:
            # Create invoice
            invoiceMbo = createInvoice(TSSet, uniqueCombHashMap, orgid, userInfo, logger)
            
            # Create invoice lines
            createInvoiceLine(invoiceMbo, TSSet, TSLineSet, uniqueCombHashMap, orgid, logger)
            
            # Update pay site vendor on invoice
            updatePaySiteVendorOnInvoice(invoiceMbo, paySiteCompany, logger)
            
            # Update invoice number on timesheets
            updateInvoiceOnTS(invoiceMbo, TSSet, logger)
    else:
        errDescription = "Unable to create invoice. No timesheet lines present in the timesheet"
        logger.error(errDescription)
        changeTSStatus(TSSet, "EDIT", "FAIL", errDescription, None, logger)
    
    logger.debug("TMG_GenInvCronTask.createInvoiceAndInvoiceLines exit with invoice")
    return invoiceMbo


def getPaySiteCompany(timesheetMbo, logger):
    """
    Get pay site company from timesheet PO.
    
    Args:
        timesheetMbo: Timesheet MboSet
        logger: MXLogger instance
    
    Returns:
        Pay site company MBO or None
    """
    paySiteCompany = None
    
    poSet = timesheetMbo.getMbo(0).getMboSet("TMG_TS_PO")
    if not poSet.isEmpty():
        poCompanySetRemote = poSet.getMbo(0).getMboSet("VENDOR")
        paySiteCompanySet = poSet.getMbo(0).getMboSet("TMG_PO_PAYSITEVENDOR")
        
        if not paySiteCompanySet.isEmpty():
            paySiteCompany = paySiteCompanySet.getMbo(0)
            paySiteCompanySet.close()
        else:
            paySiteCompany = poCompanySetRemote.getMbo(0)
    
    return paySiteCompany


def updatePaySiteVendorOnInvoice(invoiceMbo, paySiteCompany, logger):
    """
    Update pay site vendor on invoice if different.
    
    Args:
        invoiceMbo: Invoice MBO
        paySiteCompany: Pay site company MBO
        logger: MXLogger instance
    """
    if invoiceMbo.getString("vendor") != paySiteCompany.getString("company"):
        invoiceMbo.setValue("vendor", paySiteCompany.getString("company"), 
                           MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION)


def createInvoice(TSSet, uniqueCombHashMap, orgid, userInfo, logger):
    """
    Create invoice for the timesheet.
    
    Args:
        TSSet: Timesheet MboSet
        uniqueCombHashMap: HashMap containing siteid, ponum, contractinvoice
        orgid: Organization ID
        userInfo: UserInfo instance
        logger: MXLogger instance
    
    Returns:
        Invoice MBO
    """
    logger.debug("TMG_GenInvCronTask.createInvoice enter")
    
    invDesc = "Invoice : " + str(uniqueCombHashMap.get("contractinvoice")) + \
              "  PO : " + TSSet.getMbo(0).getString("TMG_PODESC")
    
    invoiceSetRemote = MXServer.getMXServer().getMboSet("INVOICE", userInfo)
    invoiceSetRemote.setMXTransaction(TSSet.getMXTransaction())
    
    invoiceSetRemote.setInsertOrg(orgid)
    invoiceSetRemote.setInsertSite(uniqueCombHashMap.get("siteId"))
    
    invMbo = invoiceSetRemote.add()
    invMbo.setValue("STATUS", "WAPPR", MboConstants.NOACCESSCHECK)
    invMbo.setValue("DESCRIPTION", invDesc, MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION)
    
    # Set PO information
    poSet = TSSet.getMbo(0).getMboSet("TMG_TS_PO")
    if not poSet.isEmpty():
        po = poSet.getMbo(0)
        contact = po.getString("CONTACT")
        invMbo.setValue("CONTACT", contact)
        invMbo.setValue("POSITEID", po.getString("siteid"), MboConstants.NOACCESSCHECK)
        poSet.close()
    
    invMbo.setValue("PONUM", uniqueCombHashMap.get("ponum"))
    invMbo.setValue("VENDORINVOICENUM", uniqueCombHashMap.get("contractinvoice"))
    invMbo.setValue("OWNERSYSID", "CLR")
    invMbo.setValue("tmg_invoicetype", "LABOR", MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION)
    
    logger.debug("TMG_GenInvCronTask.createInvoice exit with invoice: " + invMbo.getString("invoicenum"))
    return invMbo


def createInvoiceLine(invoiceMbo, TSSet, TSLineSet, uniqueCombHashMap, orgid, logger):
    """
    Create invoice lines from timesheet lines. Group timesheet lines by 
    polinenum, gldebitacct, refwo, linetype, with/without labor code.
    
    Args:
        invoiceMbo: Invoice MBO
        TSSet: Timesheet MboSet
        TSLineSet: Timesheet line MboSet
        uniqueCombHashMap: HashMap containing siteid, ponum, contractinvoice
        orgid: Organization ID
        logger: MXLogger instance
    """
    logger.debug("TMG_GenInvCronTask.createInvoiceLine enter for invoice " + invoiceMbo.getString("invoicenum"))
    
    invoiceLineSet = invoiceMbo.getMboSet("INVOICELINE")
    invLineHashMap = HashMap()
    
    # Process each timesheet line
    for i in range(TSLineSet.count()):
        TSLineMbo = TSLineSet.getMbo(i)
        if TSLineMbo is None:
            break
        
        # Build unique key for grouping invoice lines
        invlineKey = TSLineMbo.getString("TMG_POLINENUM") + \
                     TSLineMbo.getString("TMG_GLDEBITACCT") + \
                     TSLineMbo.getString("TMG_REFWO") + \
                     TSLineMbo.getString("TMG_LINETYPE") + \
                     TSLineMbo.getString("TMG_DEBITO") + \
                     TSLineMbo.getString("TMG_DEBITE")
        
        if not TSLineMbo.isNull("TMG_LABORCODE"):
            invlineKey += "LABOR"
        
        # Check if invoice line already exists for this key
        if invLineHashMap.containsKey(invlineKey):
            # Add to existing invoice line quantity
            invoiceLineMbo = invLineHashMap.get(invlineKey)
            invqty = invoiceLineMbo.getDouble("invoiceqty") + TSLineMbo.getDouble("tmg_linecost")
            invoiceLineMbo.setValue("invoiceqty", invqty)
        else:
            # Create new invoice line
            invoiceLineMbo = invoiceLineSet.add()
            
            # Get PO line information
            poLine = TSLineMbo.getMboSet("TMG_TSLINE_POLINE").getMbo(0)
            poLine.getThisMboSet().setFlag(MboConstants.DISCARDABLE, True)
            
            # Set basic invoice line fields
            invoiceLineMbo.setValue("siteid", TSLineMbo.getString("siteid"))
            invoiceLineMbo.setValue("orgid", orgid)
            
            invoicelineDesc = TSLineMbo.getString("tmg_polinedescr")
            invoiceLineMbo.setValue("description", invoicelineDesc)
            invoiceLineMbo.setValue("ponum", TSLineMbo.getString("tmg_ponum"), MboConstants.NOACCESSCHECK)
            invoiceLineMbo.setValue("polinenum", TSLineMbo.getString("tmg_polinenum"), 
                                   MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION)
            invoiceLineMbo.setValue("linetype", poLine.getString("linetype"), MboConstants.NOACCESSCHECK)
            invoiceLineMbo.setValue("invoiceqty", TSLineMbo.getDouble("tmg_linecost"), MboConstants.NOACCESSCHECK)
            invoiceLineMbo.setValue("unitcost", 1.0)
            
            if not TSLineMbo.isNull("TMG_LABORCODE"):
                invoiceLineMbo.setValue("invoicelin1", "LABOR", MboConstants.NOACCESSCHECK)
            
            # Set contract reference if applicable
            if invoiceMbo is not None and invoiceMbo.getString("contractrefnum") != "":
                invoiceLineMbo.setValue("contractrefnum", invoiceMbo.getString("contractrefnum"), MboConstants.NOACCESSCHECK)
                invoiceLineMbo.setValue("contractrefid", invoiceMbo.getString("contractrefid"), MboConstants.NOACCESSCHECK)
                invoiceLineMbo.setValue("contractrefrev", invoiceMbo.getString("contractrefrev"), MboConstants.NOACCESSCHECK)
            
            # Copy PO line details to invoice line
            invoiceLineMbo.setValue("itemnum", poLine.getString("itemnum"), MboConstants.NOACCESSCHECK)
            invoiceLineMbo.setValue("itemsetid", poLine.getString("itemsetid"), MboConstants.NOACCESSCHECK)
            invoiceLineMbo.setValue("description_longdescription", poLine.getString("description_longdescription"), MboConstants.NOACCESSCHECK)
            invoiceLineMbo.setValue("conversion", poLine.getString("conversion"), MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION)
            invoiceLineMbo.setValue("invoiceunit", poLine.getString("orderunit"), MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION)
            
            try:
                invoiceLineMbo.setValue("classstructureid", poLine.getString("classstructureid"), MboConstants.NOACCESSCHECK)
            except:
                pass
            
            invoiceLineMbo.setValue("unitcost", poLine.getDouble("unitcost"), MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION)
            invoiceLineMbo.setValue("receiptreqd", poLine.getString("receiptreqd"), MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION)
            invoiceLineMbo.setValue("taxexempt", poLine.getString("taxexempt"), MboConstants.NOACCESSCHECK)
            TaxUtility.getTaxUtility().setTaxattrValue(invoiceLineMbo, "TAXCODE", poLine, MboConstants.NOACCESSCHECK)
            invoiceLineMbo.setValue("prorateservice", poLine.getString("prorateservice"), MboConstants.NOACCESSCHECK)
            invoiceLineMbo.setValue("contreflineid", poLine.getString("contreflineid"), MboConstants.NOACCESSCHECK)
            invoiceLineMbo.setValue("commoditygroup", poLine.getString("commoditygroup"), MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION)
            invoiceLineMbo.setValue("commodity", poLine.getString("commodity"), MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION)
            invoiceLineMbo.setValue("conditioncode", poLine.getString("conditioncode"), MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION)
            invoiceLineMbo.setValue("isdistributed", poLine.getString("isdistributed"), MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION)
            invoiceLineMbo.setValue("invoicelin2", poLine.getString("plin2"), MboConstants.NOACCESSCHECK)
            invoiceLineMbo.setValue("invoicelin3", poLine.getString("plin3"), MboConstants.NOACCESSCHECK)
            invoiceLineMbo.setValue("invoicelin6", poLine.getString("plin6"), MboConstants.NOACCESSCHECK)
            invoiceLineMbo.setValue("invoicelin7", poLine.getString("plin7"), MboConstants.NOACCESSCHECK)
            invoiceLineMbo.setValue("invoicelin8", poLine.getString("plin8"), MboConstants.NOACCESSCHECK)
            invoiceLineMbo.setValue("invoicelin9", poLine.getString("plin9"), MboConstants.NOACCESSCHECK)
            
            if poLine.getThisMboSet() is not None:
                poLine.getThisMboSet().close()
            
            # Set invoice cost information
            invcostMboSet = invoiceLineMbo.getMboSet("INVOICECOST")
            invcostMbo = invcostMboSet.getMbo(0)
            invcostMbo.setValue("REFWO", TSLineMbo.getString("tmg_refwo"), MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION)
            invcostMbo.setValue("GLDEBITACCT", TSLineMbo.getString("TMG_GLDEBITACCT"), MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION)
            invcostMbo.setValue("TMG_DEBITO", TSLineMbo.getString("TMG_DEBITO"), MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION)
            invcostMbo.setValue("TMG_DEBITODESC", TSLineMbo.getString("TMG_DEBITODESC"), MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION)
            invcostMbo.setValue("TMG_DEBITE", TSLineMbo.getString("TMG_DEBITE"), MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION)
            
            # Set work order information if available
            woSetRemote = TSLineMbo.getMboSet("TMG_TSLINE_WORKORDER")
            if woSetRemote is not None and not woSetRemote.isEmpty():
                woMbo = woSetRemote.getMbo(0)
                invcostMbo.setValue("LOCATIONNONPER", woMbo.getString("LOCATION"), MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION)
                invcostMbo.setValue("LOCATION", woMbo.getString("LOCATION"), MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION)
                invcostMbo.setValue("ASSETNUMNONPER", woMbo.getString("ASSETNUM"), MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION)
                invcostMbo.setValue("ASSETNUM", woMbo.getString("ASSETNUM"), MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION)
                woSetRemote.close()
            
            # Store invoice line in hashmap for potential updates
            invLineHashMap.put(invlineKey, invoiceLineMbo)
    
    # Delete invoice lines with zero cost
    for i in range(invoiceLineSet.count()):
        invLine = invoiceLineSet.getMbo(i)
        if invLine is not None and invLine.getDouble("linecost") == 0:
            invLine.delete()
    
    # Create tax lines
    createTaxLines(TSSet, TSLineSet, invoiceMbo, logger)
    
    # Update invoice totals
    totalInvoicelinecost = invoiceLineSet.sum("LINECOST")
    invoiceMbo.setValue("PRETAXTOTAL", totalInvoicelinecost)
    invoiceMbo.setValue("PRETAXTOTALFORUI", totalInvoicelinecost)
    invoiceMbo.setValue("TOTALCOST", totalInvoicelinecost)
    invoiceMbo.setValue("TOTALCOSTFORUI", totalInvoicelinecost)
    
    logger.debug("TMG_GenInvCronTask.createInvoiceLine exit")


def createTaxLines(TSSet, TSLineSet, invoiceMbo, logger):
    """
    Create tax lines for vendor-assessed tax.
    
    Args:
        TSSet: Timesheet MboSet
        TSLineSet: Timesheet line MboSet
        invoiceMbo: Invoice MBO
        logger: MXLogger instance
    """
    # Calculate total vendor-assessed tax
    taxamount = 0.0
    for i in range(TSSet.count()):
        TSMbo = TSSet.getMbo(i)
        if TSMbo is not None:
            taxamount += TSMbo.getDouble("TMG_VENDOR_ASSESSED_TAX")
    
    # Create tax line if tax amount is non-zero
    if taxamount != 0:
        invoiceLineSet = invoiceMbo.getMboSet("INVOICELINE")
        firstInvoiceLineMbo = invoiceLineSet.getMbo(0)
        invoiceLineMbo = invoiceLineSet.add()
        
        invoiceLineMbo.setValue("siteid", invoiceMbo.getString("siteid"))
        invoiceLineMbo.setValue("orgid", invoiceMbo.getString("orgid"))
        invoiceLineMbo.setValue("linetype", "SERVICE", MboConstants.NOACCESSCHECK)
        invoiceLineMbo.setValue("description", "VENDOR-ASSESSED TAX")
        invoiceLineMbo.setValue("invoiceqty", 1, MboConstants.NOACCESSCHECK)
        invoiceLineMbo.setValue("unitcost", taxamount, MboConstants.NOACCESSCHECK)
        
        # Set invoice cost from first timesheet line
        invcostMboSet = invoiceLineMbo.getMboSet("INVOICECOST")
        invcostMbo = invcostMboSet.getMbo(0)
        TSLineMbo = TSLineSet.getMbo(0)
        invcostMbo.setValue("REFWO", TSLineMbo.getString("tmg_refwo"), MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION)
        invcostMbo.setValue("GLDEBITACCT", TSLineMbo.getString("TMG_GLDEBITACCT"), MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION)
        invcostMbo.setValue("TMG_DEBITO", TSLineMbo.getString("TMG_DEBITO"), MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION)
        invcostMbo.setValue("TMG_DEBITODESC", TSLineMbo.getString("TMG_DEBITODESC"), MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION)
        invcostMbo.setValue("TMG_DEBITE", TSLineMbo.getString("TMG_DEBITE"), MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION)


def updateInvoiceOnTS(invoiceMbo, TSSet, logger):
    """
    Update invoice number on timesheets.
    
    Args:
        invoiceMbo: Invoice MBO
        TSSet: Timesheet MboSet
        logger: MXLogger instance
    """
    logger.debug("TMG_GenInvCronTask.updateInvoiceOnTS enter for invoice: " + invoiceMbo.getString("invoicenum"))
    
    invoicenum = invoiceMbo.getString("invoicenum")
    
    for i in range(TSSet.count()):
        TSMbo = TSSet.getMbo(i)
        if TSMbo is not None:
            TSMbo.setValue("tmg_invoicenum", invoicenum, MboConstants.NOACCESSCHECK)
    
    logger.debug("TMG_GenInvCronTask.updateInvoiceOnTS exit")


def changeTSStatus(TSSet, status, errStatus, errStatusDescription, invoiceMbo, logger):
    """
    Change timesheet status.
    
    Args:
        TSSet: Timesheet MboSet
        status: New timesheet status
        errStatus: Error status (PASS/FAIL)
        errStatusDescription: Error description
        invoiceMbo: Invoice MBO or None
        logger: MXLogger instance
    """
    logger.debug("TMG_GenInvCronTask.changeTSStatus enter to " + status)
    
    fromCron = True
    
    for i in range(TSSet.count()):
        TSRemote = TSSet.getMbo(i)
        if TSRemote is None:
            break
        
        # Set cron flag to bypass certain validations
        if not TSRemote.isSC_calledFromCron():
            TSRemote.setSC_calledFromCron(fromCron)
        
        # Update timesheet status and dates
        TSRemote.setValue("TMG_STATUS", status)
        TSRemote.setValue("TMG_STATUSDATE", MXServer.getMXServer().getDate())
        TSRemote.setValue("TMG_TSERR", "")
        TSRemote.setValue("TMG_TSERR_LONGDESCRIPTION", "")
        TSRemote.setValue("TMG_TSERR", errStatus)
        TSRemote.setValue("TMG_TSERR_LONGDESCRIPTION", errStatusDescription)
        TSRemote.setValue("TMG_TSERRDATE", MXServer.getMXServer().getDate())
        
        # Set invoice number if appropriate
        if TSRemote.isNull("tmg_invoicenum") and invoiceMbo is not None and status.upper() == "INVOICED":
            TSRemote.setValue("TMG_INVOICENUM", invoiceMbo.getString("invoicenum"))
        else:
            if invoiceMbo is not None and invoiceMbo.toBeDeleted():
                TSRemote.setValueNull("tmg_invoicenum")
    
    logger.debug("TMG_GenInvCronTask.changeTSStatus exit")


def canApproveInvoice(invoiceMbo, TSSet, logger):
    """
    Check if invoice can be approved by validating cost matching.
    
    Args:
        invoiceMbo: Invoice MBO
        TSSet: Timesheet MboSet
        logger: MXLogger instance
    
    Returns:
        True if invoice can be approved, False otherwise
    """
    logger.debug("TMG_GenInvCronTask.canApproveInvoice enter for invoice " + invoiceMbo.getString("invoicenum"))
    
    totalInvoiceCost = invoiceMbo.getDouble("TOTALCOST")
    totalTSLineCost = TSSet.sum("TMG_TOTALCOST")
    errDescription = None
    
    # Check if invoice has zero cost
    if invoiceMbo.getMboSet("INVOICELINE").sum("linecost") == 0:
        invoiceMbo.delete()
        errDescription = "Unable to create invoice. Invoice processing resulted in an invoice with invoice total cost = $0.00."
        changeTSStatus(TSSet, "EDIT", "FAIL", errDescription, invoiceMbo, logger)
        return False
    
    # Check if invoice total matches timesheet total
    elif totalInvoiceCost != totalTSLineCost:
        errDescription = "Invoice '" + invoiceMbo.getString("invoicenum") + \
                        "' could not be approved. The invoice total cost of '" + str(totalInvoiceCost) + \
                        "' does not match the total cost of the associated timesheets '" + str(totalTSLineCost) + \
                        "'. Contact ESS Maximo Support."
        changeTSStatus(TSSet, "EDIT", "FAIL", errDescription, invoiceMbo, logger)
        return False
    else:
        return True


def changeInvoiceStatus(invoiceMbo, status, logger):
    """
    Change invoice status.
    
    Args:
        invoiceMbo: Invoice MBO
        status: New invoice status
        logger: MXLogger instance
    """
    logger.debug("TMG_GenInvCronTask.changeInvoiceStatus enter for invoice: " + 
                 invoiceMbo.getString("invoicenum") + " new status " + status)
    
    invoiceMbo.changeStatus(status, MXServer.getMXServer().getDate(), "")
    
    logger.debug("TMG_GenInvCronTask.changeInvoiceStatus exit")


def saveAndCloseMbos(invoiceMbo, TSSet, TSLineSet, logger):
    """
    Save and close MBOs.
    
    Args:
        invoiceMbo: Invoice MBO
        TSSet: Timesheet MboSet
        TSLineSet: Timesheet line MboSet
        logger: MXLogger instance
    """
    if TSSet is not None:
        TSSet.save()
        TSSet.commit()
    
    closeMbos(invoiceMbo, TSSet, TSLineSet, logger)


def closeMbos(invoiceMbo, TSSet, TSLineSet, logger):
    """
    Close MBOs and their child sets.
    
    Args:
        invoiceMbo: Invoice MBO
        TSSet: Timesheet MboSet
        TSLineSet: Timesheet line MboSet
        logger: MXLogger instance
    """
    if invoiceMbo is not None:
        if invoiceMbo.getMboSet("INVOICECOST") is not None:
            invoiceMbo.getMboSet("INVOICECOST").close()
        if invoiceMbo.getMboSet("INVOICELINE") is not None:
            invoiceMbo.getMboSet("INVOICELINE").close()
        if invoiceMbo.getMboSet("INVOICESTATUS") is not None:
            invoiceMbo.getMboSet("INVOICESTATUS").close()
        invoiceMbo.getThisMboSet().close()
    
    if TSLineSet is not None:
        TSLineSet.close()
    
    if TSSet is not None:
        TSSet.close()


def closeAll(statement, resultSet, logger):
    """
    Close SQL resources.
    
    Args:
        statement: SQL Statement
        resultSet: SQL ResultSet
        logger: MXLogger instance
    """
    try:
        if resultSet is not None:
            resultSet.close()
        if statement is not None:
            statement.close()
    except SQLException as se:
        logger.error(str(se))


# Entry point - execute main function
main()
