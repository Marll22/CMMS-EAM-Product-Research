# =============================================================================
# Script Information
# =============================================================================
# Script Name: TMG_POCLOSE.CRON.ACTION
# Launch Point Type: OBJECT
# Active: True
# Debug Mode: False
#
# =============================================================================
# Description:
# =============================================================================
# Automatically close approved Purchase Orders based on expected close date
# and receipt/invoice matching criteria.
#
# Closure Criteria:
# 1. PO status must be APPR (Approved)
# 2. PO must be non-internal (internal=0)
# 3. Expected close date (tmg_expclosedate) must have passed by NoOfDays parameter
# 4. Special handling for PCARD Purchase Orders (closes regardless of receipts)
# 5. For regular POs:
#    - All receipts must be matched to invoices
#    - All invoices must be PAID or CANCELLED
#    - All receipt transactions must be >120 days old
#    - Consignment items are excluded from closure
#
# PCARD PO Logic:
# - Purchase Orders with vendor='PCARD' are closed on expected close date
# - Bypasses all receipt and invoice matching requirements
#
# =============================================================================
# Author: Converted from TMG_POCloseCronTask.java
# Naming Convention: TMG_POCloseCronTask.java
#
# =============================================================================
# Revision History:
# =============================================================================
# Date         Author     Description
# 20080905     SS         1.0 - RICE ID SC-3.85
# 20090923     AK         1.1 - TR10868 fix
# 20100128     AK         1.2 - TR15385 fix
# 20100826     AM         1.3 - CC 4463527-1 & 4463527-2
# 20101208     AM         1.4 - Fetch PO Set where status is APPR and 120 days passed
# 20101216     AM         1.5 - Use two parameters: sites and days difference
# 20101217     GP         1.6 - Call poSet.save() and commit() for each PO
# 20110316     AM         1.7 - CC 4603802-3 - Implemented missing auto-close functionality
# 20110318     AM         1.8 - CC 4603802-3 - Logic for poline type differentiation
# 20110323     AM         1.9 - CC 4603802-3 - Logic for poline type differentiation
# 20170711     KK         1.10 - PPM 33875 - Consider INVOICE type MATRECTRANS records
# =============================================================================

from java.util import Calendar, Date, StringTokenizer
from psdi.mbo import MboConstants
from psdi.server import MXServer
from psdi.util import MXApplicationException

# Constants
EMPTYSTRING = ""
TMG_SITES = "CronSites"
TMG_DIFFINDAYS = "NoOfDays"
TMG_POCLOSECRON = "tmg_poclosecron"

def main():
    """
    Main function to automatically close approved purchase orders.
    """
    # Initialize logger
    logger = MXServer.getMXServer().lookup("LOGGING")
    logger.info("TMG_POCloseCronTask: Starting execution")
    
    # Get userInfo
    userInfo = mbo.getUserInfo()
    
    # Divider for date calculations (milliseconds to days)
    divider = 24 * 60 * 60 * 1000
    
    try:
        # Get cron parameters
        TMG_DAYSTOSUBTRACT = croninstance.getParamAsInt("NoOfDays")
        logger.info("TMG_DAYSTOSUBTRACT = " + str(TMG_DAYSTOSUBTRACT))
        
        # Get site information from cron parameter
        cronSites = parseCronSites(croninstance.getParamAsString("CronSites"), logger)
        logger.info("CronSite Length is - " + str(len(cronSites)))
        
        # Process each site
        for curSite in cronSites:
            logger.info("Current Site is - " + str(curSite))
            
            # Get the list of all approved POs for this site
            poSet = MXServer.getMXServer().getMboSet("PO", userInfo)
            
            # Build where clause to fetch approved POs with expected close date passed
            whereClause = "status='APPR' and internal=0 and (tmg_expclosedate is not null and " + \
                         "(sysdate - tmg_expclosedate)>='" + str(TMG_DAYSTOSUBTRACT) + "' and siteid='" + curSite + "')"
            poSet.setWhere(whereClause)
            
            logger.info("where clause: " + poSet.getCompleteWhere())
            logger.info("Total count for site " + curSite + " is - " + str(poSet.count()))
            
            # Get current date
            currentdate = Date()
            
            # Loop through all POs
            for i in range(poSet.count()):
                poMbo = poSet.getMbo(i)
                if poMbo is None:
                    break
                
                poNum = poMbo.getString("ponum")
                logger.info("PO Fetched is - " + poNum + " at count - " + str(i))
                
                # Get expected close date
                if poMbo.getMboValueData("tmg_expclosedate").isNull():
                    expCloseDate = currentdate
                else:
                    expCloseDate = poMbo.getDate("tmg_expclosedate")
                
                # ===== PCARD PO Special Handling =====
                # CC 4463527-1 & 4463527-2: Automatically close PCARD POs
                if expCloseDate.before(currentdate) and "PCARD" == poMbo.getString("vendor"):
                    try:
                        poMbo.changeStatus("CLOSE", currentdate, "", MboConstants.NOACCESSCHECK)
                        logger.info("CLOSED PCARD PO: " + poNum)
                    except MXApplicationException as mxae:
                        logger.info("Exception In Closing PCARD PO: " + poNum)
                    continue
                
                # ===== Regular PO Processing =====
                receipts = poMbo.getString("RECEIPTS")
                
                # Check if PO expected close date has passed or receipts are complete
                if expCloseDate.before(currentdate) or receipts.upper() == "COMPLETE":
                    # CC4603802-3: Verify no unpaid invoices against PO
                    logger.info("Checking invoice against PO")
                    poInvoice = poMbo.getMboSet("TMG_POINVOICE")
                    poInvoice.setWhere("Status not in ('PAID','CAN','CANCEL')")
                    
                    invCount = 0
                    if not poInvoice.isEmpty():
                        invCount = poInvoice.count()
                    poInvoice.close()
                    
                    # Check if there are unpaid invoices
                    if invCount > 0:
                        logger.info("PO " + poNum + " has " + str(invCount) + " unpaid invoices, skipping")
                        continue
                    
                    # Get PO lines
                    poLine = poMbo.getMboSet("poline")
                    canClosePO = True
                    
                    # Loop through PO lines
                    for j in range(poLine.count()):
                        poline = poLine.getMbo(j)
                        if poline is None:
                            break
                        
                        # CC4603802-3: Check if item is consignment item
                        logger.info("Checking for consignment item")
                        invPOItem = poline.getMboSet("INVENTORY")
                        
                        if not invPOItem.isEmpty():
                            for cntr in range(invPOItem.count()):
                                invItem = invPOItem.getMbo(cntr)
                                if invItem is None:
                                    break
                                
                                consmntItem = invItem.getBoolean("TMG_CONSIGNED")
                                # If consignment item, skip PO closure
                                if consmntItem:
                                    logger.info("PO " + poNum + " has consignment item, skipping")
                                    invPOItem.close()
                                    poLine.close()
                                    canClosePO = False
                                    break
                            
                            if not canClosePO:
                                break
                        
                        invPOItem.close()
                        
                        # Get line type
                        lineType = poline.getString("LINETYPE")
                        
                        # ===== Process ITEM/MATERIAL/TOOL Line Types =====
                        if lineType.upper() in ["ITEM", "MATERIAL", "TOOL"]:
                            qtyReceived = 0.0
                            
                            # CC4603802-3: Check sum of quantity received in MATRECTRANS
                            # PPM 33875: Consider INVOICE type MATRECTRANS records
                            matrectrans = poline.getMboSet("matrectrans")
                            matrectrans.setWhere("issuetype in ('RECEIPT','RETURN','INVOICE')")
                            
                            if not matrectrans.isEmpty():
                                qtyReceived = matrectrans.sum("quantity")
                            
                            # Check if receipts match invoice quantities
                            matched = 0.0
                            invMatch = poline.getMboSet("tmg_invoicematch")
                            if not invMatch.isEmpty():
                                matched = invMatch.sum("quantity")
                            invMatch.close()
                            
                            # If received quantity doesn't match invoiced quantity, skip PO
                            if qtyReceived != matched:
                                logger.info("PO " + poNum + " line " + str(j) + " qty mismatch, skipping")
                                matrectrans.close()
                                poLine.close()
                                canClosePO = False
                                break
                            
                            matrectrans.close()
                        
                        # ===== Process SERVICE/STANDARD SERVICE Line Types =====
                        elif lineType.upper() in ["SERVICE", "STANDARD SERVICE"]:
                            qtyReceived = 0.0
                            receiptRqd = poline.getBoolean("receiptreqd")
                            
                            servrec = poline.getMboSet("servrectrans")
                            if receiptRqd:
                                servrec.setWhere("issuetype in ('RECEIPT','RETURN')")
                            else:
                                servrec.setWhere("issuetype in ('RECEIPT','RETURN','INVOICE')")
                            
                            if not servrec.isEmpty():
                                qtyReceived = servrec.sum("quantity")
                            servrec.close()
                            
                            # Check if receipts match invoice quantities
                            matched = 0.0
                            invMatch = poline.getMboSet("tmg_invoicematch")
                            if not invMatch.isEmpty():
                                matched = invMatch.sum("quantity")
                            invMatch.close()
                            
                            # If received quantity doesn't match invoiced quantity, skip PO
                            if qtyReceived != matched:
                                logger.info("PO " + poNum + " line " + str(j) + " service qty mismatch, skipping")
                                poLine.close()
                                canClosePO = False
                                break
                        
                        # ===== Check Material Receipt Transaction Age (>120 days) =====
                        matrec = poline.getMboSet("matrectrans")
                        for p in range(matrec.count()):
                            mbMat = matrec.getMbo(p)
                            if mbMat is None:
                                break
                            
                            trandate = mbMat.getDate("transdate")
                            diffDays = calculateDateDifference(trandate, currentdate, divider)
                            
                            # If any transaction is less than 120 days old, skip PO
                            if diffDays <= 120:
                                logger.info("PO " + poNum + " has receipt < 120 days old, skipping")
                                matrec.close()
                                poLine.close()
                                canClosePO = False
                                break
                        
                        if not canClosePO:
                            break
                        
                        matrec.close()
                        
                        # ===== Check Service Receipt Transaction Age (>120 days) =====
                        serrec = poline.getMboSet("servrectrans")
                        for q in range(serrec.count()):
                            mbSer = serrec.getMbo(q)
                            if mbSer is None:
                                break
                            
                            trandate = mbSer.getDate("transdate")
                            diffDays = calculateDateDifference(trandate, currentdate, divider)
                            
                            # If any transaction is less than 120 days old, skip PO
                            if diffDays <= 120:
                                logger.info("PO " + poNum + " has service receipt < 120 days old, skipping")
                                serrec.close()
                                poLine.close()
                                canClosePO = False
                                break
                        
                        if not canClosePO:
                            break
                        
                        serrec.close()
                        
                        # ===== Check Invoice Payment Age (>120 days) =====
                        scpmterms = poMbo.getMboSet("tmg_invoicepayment")
                        for p in range(scpmterms.count()):
                            mbInv = scpmterms.getMbo(p)
                            if mbInv is None:
                                break
                            
                            trandate = mbInv.getDate("tmg_actpaydate")
                            diffDays = calculateDateDifference(trandate, currentdate, divider)
                            
                            # If any payment is less than 120 days old, skip PO
                            if diffDays <= 120:
                                logger.info("PO " + poNum + " has invoice payment < 120 days old, skipping")
                                scpmterms.close()
                                poLine.close()
                                canClosePO = False
                                break
                        
                        if not canClosePO:
                            break
                        
                        scpmterms.close()
                    
                    # Close PO line set
                    poLine.close()
                    
                    # ===== Close PO if All Criteria Met =====
                    if canClosePO:
                        try:
                            poMbo.changeStatus("CLOSE", currentdate, "", MboConstants.NOACCESSCHECK)
                            logger.info("CLOSED PO: " + poNum)
                        except MXApplicationException as mae:
                            logger.info("Exception In Closing PO: " + poNum)
                            continue
                    else:
                        logger.info("NOT CLOSING PO: " + poNum)
                else:
                    logger.info("PO " + poNum + " expected close date not reached or receipts not complete")
                
                # Save and commit each PO
                try:
                    poSet.save()
                    poSet.commit()
                except Exception as e:
                    logger.info("Exception after the save while Closing PO: " + poNum)
                    logger.error("", e)
                    continue
            
            logger.info("Execution completed for site " + curSite)
            poSet.close()
        
        logger.info("Execution for cron TMG_POCloseCronTask completed")
    
    except Exception as e:
        logger.error("", e)


def parseCronSites(property, logger):
    """
    Parse semicolon-separated site IDs into list.
    
    Args:
        property: Semicolon-separated site IDs
        logger: MXLogger instance
    
    Returns:
        List of site IDs
    """
    tn = StringTokenizer(property, ";")
    ret = []
    
    while tn.hasMoreTokens():
        ret.append(tn.nextToken())
    
    return ret


def calculateDateDifference(date1, date2, divider):
    """
    Calculate difference in days between two dates.
    
    Args:
        date1: First date
        date2: Second date
        divider: Milliseconds to days conversion factor (24*60*60*1000)
    
    Returns:
        Difference in days
    """
    calendar1 = Calendar.getInstance()
    calendar2 = Calendar.getInstance()
    
    calendar1.set(date1.getYear(), date1.getMonth(), date1.getDate())
    calendar2.set(date2.getYear(), date2.getMonth(), date2.getDate())
    
    milliseconds1 = calendar1.getTimeInMillis()
    milliseconds2 = calendar2.getTimeInMillis()
    
    diff = milliseconds2 - milliseconds1
    diffDays = diff / divider
    
    return diffDays


# Entry point - execute main function
main()
