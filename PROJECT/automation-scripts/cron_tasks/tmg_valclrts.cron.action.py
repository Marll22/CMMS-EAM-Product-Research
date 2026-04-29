# =============================================================================
# Script Information
# =============================================================================
# Script Name: TMG_VALCLRTS.CRON.ACTION
# Launch Point Type: OBJECT
# Active: True
# Debug Mode: False
#
# =============================================================================
# Description:
# =============================================================================
# Validate GL Account, Work Order Status, and Purchase Order Status for 
# contract labor timesheets.
#
# Validation Checks:
# 1. Timesheet Line GL Account - Verify GL account is active
# 2. Work Order GL Account - Verify work order GL account is active
# 3. Work Order Status - Verify work order is in chargeable status
# 4. PO Line GL Account - Verify PO line GL account is active
# 5. PO Status - Verify purchase order is in chargeable status
# 6. PO Line Existence - Verify PO line exists
# 7. Work Order Existence - Verify work order/task exists
# 8. Timesheet Cost vs PO Loaded Cost - Verify sufficient PO cost
# 9. DEBITO/DEBITE Values - Verify required for approved timesheets
#
# Timesheets are processed if in APPR or SUBMIT status. Failed validations
# result in timesheet status change to EDIT with error description.
#
# =============================================================================
# Author: Converted from TMG_ValClrTSCronTask.java
# Naming Convention: TMG_ValClrTSCronTask.java
#
# =============================================================================
# Revision History:
# =============================================================================
# Date         Author     Description
# 07/22/2011   RKG        1.0 - Created based on Governance Item 21180, Case 4778243-1
# 07/26/2011   RKG        1.1 - Implemented code review recommendations
# 08/02/2011   RKG        1.2 - Update date-time and validation status when TS passes
# 08/02/2011   RKG        1.3 - Fixed NullPointerException at line 702
# 11/21/2011   GP         1.4 - CC5044982-3 - Performance improvements
# 11/23/2011   GP         1.5 - CC5044982-3 - Added clearAllListsandMaps
# 04/05/2012   GP         2.1 - CC5044982-10 - Cron Task improvements
# 04/19/2012   GP         2.2 - CC5044982-10 - Added TMG_calledFromCron variable
# 04/26/2012   GP         2.3 - CC5044982-10 - MWO or Task Must Exist logic
# =============================================================================

from java.util import ArrayList, HashMap, StringTokenizer
from psdi.mbo import MboConstants
from psdi.server import MXServer

def main():
    """
    Main function to validate contract labor timesheets.
    """
    # Initialize logger
    logger = MXServer.getMXServer().lookup("LOGGING")
    logger.debug("TMG_ValClrTSCronTask::cronAction():begin")
    logger.debug("--------------------------------------------------")
    logger.debug("Cron Task TMG_ValClrTSCronTask Initialising...")
    
    # Get userInfo
    userInfo = mbo.getUserInfo()
    
    # Get parameters and build where clause
    whereCondition = custGetParameters(logger)
    
    # Get timesheet MboSet
    tsMboSet = MXServer.getMXServer().getMboSet("TMG_TS", userInfo)
    tsMboSet.setWhere(whereCondition)
    
    try:
        if tsMboSet is not None:
            logger.debug("--------------------------------------------------")
            logger.debug("Total Timesheets to be processed : " + str(tsMboSet.count()))
            logger.debug("--------------------------------------------------")
            
            try:
                validateTS(tsMboSet, logger)
            except Exception as e:
                logger.error("", e)
        else:
            logger.debug("There are NO approved or submitted timesheets to process")
            logger.debug("--------------------------------------------------")
    finally:
        if tsMboSet is not None:
            tsMboSet.close()
    
    logger.debug("Cron Task TMG_ValClrTSCronTask Ends")
    logger.debug("--------------------------------------------------")


def parseCronSites(property, logger):
    """
    Parse semicolon-separated site IDs into SQL IN clause format.
    
    Args:
        property: Semicolon-separated site IDs
        logger: MXLogger instance
    
    Returns:
        Formatted string for SQL IN clause (e.g., "'SITE1', 'SITE2'")
    """
    tn = StringTokenizer(property, ";")
    sites = []
    
    while tn.hasMoreTokens():
        sites.append("'" + tn.nextToken().strip() + "'")
    
    if len(sites) > 0:
        sitesWhere = ", ".join(sites)
        sitesWhere += ")"
        return sitesWhere
    
    return ""


def custGetParameters(logger):
    """
    Get cron task parameters and build WHERE clause.
    
    Args:
        logger: MXLogger instance
    
    Returns:
        WHERE clause string for timesheet query
    """
    finalWhere = "TMG_STATUS in ('APPR','SUBMIT')"
    
    try:
        orgId = croninstance.getParamAsString("OrgId")
        siteIds = croninstance.getParamAsString("SiteId")
        
        if orgId is None or orgId == "":
            if siteIds is not None and siteIds != "":
                sites = parseCronSites(siteIds, logger)
                finalWhere += " and siteid in (" + sites
        
        if orgId is not None and orgId != "":
            if siteIds is not None and siteIds != "":
                sites = parseCronSites(siteIds, logger)
                finalWhere += " and siteid in (" + sites
            else:
                finalWhere += " and orgid='" + orgId.strip() + "'"
        
        logger.debug("finalWhere condition - " + finalWhere)
    
    except Exception as e:
        logger.error("", e)
    
    return finalWhere


def validateTS(tsMboSet, logger):
    """
    Validate timesheets for GL accounts, work order status, and PO status.
    
    Args:
        tsMboSet: Timesheet MboSet to validate
        logger: MXLogger instance
    """
    # Initialize tracking lists and maps
    dstncttsLineAccntList = ArrayList()
    failedtsLineAccntList = ArrayList()
    dstnctwoAccntList = ArrayList()
    failedwoList = ArrayList()
    woList = ArrayList()
    polineList = ArrayList()
    dstnctpolineAccntList = ArrayList()
    failedpolineList = ArrayList()
    poList = ArrayList()
    failedpoList = ArrayList()
    failedwoStatusMap = HashMap()
    failedpoStatusMap = HashMap()
    failedpolineAcctList = ArrayList()
    failedwoAcctList = ArrayList()
    invalidPolineList = ArrayList()
    invalidWoList = ArrayList()
    insuffCostList = ArrayList()
    TMG_calledFromCron = True
    
    # Create utility instance
    from tmg.app.clr import TMG_ValClrUtility
    scValClrUtil = TMG_ValClrUtility()
    
    # Loop through all APPR and SUBMIT timesheets
    for i in range(tsMboSet.count()):
        ts = tsMboSet.getMbo(i)
        if ts is None:
            break
        
        ts.setSC_calledFromCron(TMG_calledFromCron)
        tslineMboSet = ts.getMboSet("TMG_TSNUM")
        
        # Initialize timesheet validation status
        ts.setValue("TMG_TSERR", "PASS")
        ts.setValue("TMG_TSERR_LONGDESCRIPTION", "")
        ts.setValue("TMG_TSERRDATE", MXServer.getMXServer().getDate(), 2)
        
        errFlag = 0
        tsErrLD = ""
        
        # Check for empty timesheet lines
        if tslineMboSet is not None:
            # Loop through all timesheet lines
            for f in range(tslineMboSet.count()):
                tslineMbo = tslineMboSet.getMbo(f)
                if tslineMbo is None:
                    break
                
                tsLineType = ""
                
                # ===== Validate Timesheet GL Account =====
                if not dstncttsLineAccntList.contains(tslineMbo.getString("TMG_GLDEBITACCT")):
                    dstncttsLineAccntList.add(tslineMbo.getString("TMG_GLDEBITACCT"))
                    orgID = tslineMbo.getString("ORGID")
                    result = scValClrUtil.validateGL(tslineMbo.getString("TMG_GLDEBITACCT"), orgID, tslineMbo)
                    if not result:
                        failedtsLineAccntList.add(tslineMbo.getString("TMG_GLDEBITACCT"))
                
                if failedtsLineAccntList.contains(tslineMbo.getString("TMG_GLDEBITACCT")):
                    labCode = tslineMbo.getString("TMG_LABORCODE")
                    # Determine if Labor or Extra line type
                    if labCode != "":
                        tsLineType = "Labor"
                    else:
                        tsLineType = "Extra"
                    tsErrLD += "Timesheet " + tsLineType + " Line " + tslineMbo.getString("tmg_tslinenum") + \
                              " contains an inactive GL Account. " + "\n"
                    errFlag += 1
                
                # ===== Validate Workorder GL Account and Status =====
                if not tslineMbo.isNull("tmg_refwo"):
                    if not woList.contains(tslineMbo.getString("TMG_REFWO")):
                        woList.add(tslineMbo.getString("TMG_REFWO"))
                        woSet = tslineMbo.getMboSet("TMG_TSLINE_WORKORDER")
                        
                        if woSet is not None:
                            woMbo = woSet.getMbo(0)
                            if woMbo is not None:
                                # Validate work order GL account
                                if not failedwoAcctList.contains(woMbo.getString("GLACCOUNT")):
                                    if not dstnctwoAccntList.contains(woMbo.getString("GLACCOUNT")):
                                        dstnctwoAccntList.add(woMbo.getString("GLACCOUNT"))
                                        orgID = tslineMbo.getString("ORGID")
                                        result = scValClrUtil.validateGL(woMbo.getString("GLACCOUNT"), orgID, woMbo)
                                        if not result:
                                            failedwoAcctList.add(woMbo.getString("GLACCOUNT"))
                                            failedwoList.add(woMbo.getString("WONUM"))
                                else:
                                    failedwoList.add(woMbo.getString("WONUM"))
                                
                                # Validate work order status
                                if not scValClrUtil.validateWOStatus(woMbo):
                                    failedwoStatusMap.put(woMbo.getString("WONUM"), woMbo.getString("STATUS"))
                            else:
                                invalidWoList.add(tslineMbo.getString("TMG_REFWO"))
                            
                            woSet.close()
                    
                    # Report work order GL account failures
                    if failedwoList.contains(tslineMbo.getString("TMG_REFWO")):
                        tsErrLD += "Workorder '" + tslineMbo.getString("TMG_REFWO") + \
                                  "' contains an inactive GL Account." + "\n"
                        errFlag += 1
                    
                    # Report work order status failures
                    if failedwoStatusMap.containsKey(tslineMbo.getString("TMG_REFWO")):
                        tsErrLD += "Work order: '" + tslineMbo.getString("TMG_REFWO") + \
                                  "' Status: '" + str(failedwoStatusMap.get(tslineMbo.getString("TMG_REFWO"))) + \
                                  "' is not in a chargeable status." + "\n"
                        errFlag += 1
                    
                    # Report invalid work order/task
                    if invalidWoList.contains(tslineMbo.getString("TMG_REFWO")):
                        tsErrLD += "Timesheet references a Work Order or Task " + tslineMbo.getString("TMG_REFWO") + \
                                  " which does not exist. Please provide a valid work order." + "\n"
                        errFlag += 1
                
                # ===== Validate PO Line GL Account =====
                polineKey = tslineMbo.getString("TMG_PONUM") + tslineMbo.getString("TMG_POLINENUM")
                if not polineList.contains(polineKey):
                    polineList.add(polineKey)
                    poLineSet = tslineMbo.getMboSet("TMG_TSLINE_POLINE")
                    
                    if poLineSet is not None:
                        poLineRemote = poLineSet.getMbo(0)
                        if poLineRemote is not None:
                            # Validate PO line GL account
                            if not failedpolineAcctList.contains(poLineRemote.getString("GLDEBITACCT")):
                                if not dstnctpolineAccntList.contains(poLineRemote.getString("GLDEBITACCT")):
                                    dstnctpolineAccntList.add(poLineRemote.getString("GLDEBITACCT"))
                                    orgID = tslineMbo.getString("ORGID")
                                    result = scValClrUtil.validateGL(poLineRemote.getString("GLDEBITACCT"), orgID, poLineRemote)
                                    if not result:
                                        failedpolineList.add(polineKey)
                                        failedpolineAcctList.add(poLineRemote.getString("GLDEBITACCT"))
                            else:
                                failedpolineList.add(polineKey)
                        else:
                            invalidPolineList.add(polineKey)
                        
                        # Validate timesheet cost vs PO line loaded cost
                        if poLineRemote is not None:
                            if scValClrUtil.isTsLineCostMore(tslineMbo, poLineRemote.getDouble("LOADEDCOST")):
                                insuffCostList.add(polineKey)
                        
                        poLineSet.close()
                
                # Report PO line GL account failures
                if failedpolineList.contains(polineKey):
                    tsErrLD += "Purchase Order '" + tslineMbo.getString("TMG_PONUM") + \
                              "' contains an inactive GL Account." + "\n"
                    errFlag += 1
                
                # Report PO line existence failures
                if invalidPolineList.contains(polineKey):
                    tsErrLD += "Timesheet Linenum " + tslineMbo.getString("TMG_TSLINENUM") + \
                              " references a PO " + tslineMbo.getString("TMG_PONUM") + \
                              " and linenum " + tslineMbo.getString("TMG_POLINENUM") + \
                              " which does not exist. Please provide a valid PO Line." + "\n"
                    errFlag += 1
                
                # Report insufficient PO cost
                if insuffCostList.contains(polineKey):
                    tsErrLD += "Unable to approve timesheet. The total amount remaining on PO Line " + \
                              tslineMbo.getString("TMG_POLINENUM") + " is insufficient." + "\n"
                    errFlag += 1
                
                # Validate DEBITO/DEBITE for approved timesheets
                if ts.getString("tmg_status").upper() == "APPR" and \
                   (tslineMbo.isNull("TMG_DEBITO") or tslineMbo.isNull("TMG_DEBITE")):
                    tsErrLD += "DEBITO and DEBITE values are not derived and should exist for Invoicing the timesheet" + "\n"
                    errFlag += 1
            
            # ===== Validate Purchase Order Status =====
            if not poList.contains(ts.getString("TMG_PONUM")):
                poList.add(ts.getString("TMG_PONUM"))
                poSet = ts.getMboSet("TMG_TS_PO")
                
                if poSet is not None:
                    poMbo = poSet.getMbo(0)
                    if poMbo is not None:
                        postatus = scValClrUtil.validatePOStatus(poMbo)
                        if not postatus:
                            failedpoList.add(ts.getString("TMG_PONUM"))
                            failedpoStatusMap.put(ts.getString("TMG_PONUM"), poMbo.getString("STATUS"))
                    poSet.close()
            
            # Report PO status failures
            postatusError = False
            if failedpoStatusMap.containsKey(ts.getString("TMG_PONUM")):
                tsErrLD += "Purchase order: '" + ts.getString("tmg_ponum") + \
                          "' Status: '" + str(failedpoStatusMap.get(ts.getString("TMG_PONUM"))) + \
                          "' is not in a chargeable status." + "\n"
                errFlag += 1
                postatusError = True
            
            # ===== Update Timesheet Status Based on Validation Results =====
            if errFlag > 0:
                if errFlag == 1:
                    # If only PO status error, don't update to EDIT
                    if not postatusError:
                        ts.setValue("TMG_STATUS", "EDIT")
                        ts.setValue("TMG_STATUSDATE", MXServer.getMXServer().getDate())
                elif errFlag > 1:
                    ts.setValue("TMG_STATUS", "EDIT")
                    ts.setValue("TMG_STATUSDATE", MXServer.getMXServer().getDate())
                
                ts.setFieldFlag("TMG_STATUS", MboConstants.READONLY, True)
                ts.setFieldFlag("TMG_STATUSDATE", MboConstants.READONLY, True)
                ts.setValue("TMG_TSERR", "FAIL")
                ts.setValue("TMG_TSERR_LONGDESCRIPTION", tsErrLD)
                ts.setValue("TMG_TSERRDATE", MXServer.getMXServer().getDate(), 2)
            
            # Close timesheet line set
            if tslineMboSet is not None:
                tslineMboSet.close()
    
    # Save all timesheets
    tsMboSet.save(MboConstants.NOACCESSCHECK)
    
    # Clear all tracking lists and maps
    clearAllListsandMaps(dstncttsLineAccntList, failedtsLineAccntList, dstnctwoAccntList, 
                         failedwoList, woList, polineList, dstnctpolineAccntList, 
                         failedpolineList, poList, failedpoList, failedwoStatusMap, 
                         failedpoStatusMap, failedpolineAcctList, failedwoAcctList, 
                         invalidPolineList, insuffCostList, invalidWoList, logger)


def clearAllListsandMaps(dstncttsLineAccntList, failedtsLineAccntList, dstnctwoAccntList,
                         failedwoList, woList, polineList, dstnctpolineAccntList,
                         failedpolineList, poList, failedpoList, failedwoStatusMap,
                         failedpoStatusMap, failedpolineAcctList, failedwoAcctList,
                         invalidPolineList, insuffCostList, invalidWoList, logger):
    """
    Clear all tracking lists and maps to free memory.
    
    Args:
        Various ArrayLists and HashMaps to clear
        logger: MXLogger instance
    """
    if dstncttsLineAccntList is not None:
        dstncttsLineAccntList.clear()
    if failedtsLineAccntList is not None:
        failedtsLineAccntList.clear()
    if dstnctwoAccntList is not None:
        dstnctwoAccntList.clear()
    if failedwoList is not None:
        failedwoList.clear()
    if woList is not None:
        woList.clear()
    if polineList is not None:
        polineList.clear()
    if dstnctpolineAccntList is not None:
        dstnctpolineAccntList.clear()
    if failedpolineList is not None:
        failedpolineList.clear()
    if poList is not None:
        poList.clear()
    if failedpoList is not None:
        failedpoList.clear()
    if failedwoStatusMap is not None:
        failedwoStatusMap.clear()
    if failedpoStatusMap is not None:
        failedpoStatusMap.clear()
    if failedpolineAcctList is not None:
        failedpolineAcctList.clear()
    if failedwoAcctList is not None:
        failedwoAcctList.clear()
    if invalidPolineList is not None:
        invalidPolineList.clear()
    if insuffCostList is not None:
        insuffCostList.clear()
    if invalidWoList is not None:
        invalidWoList.clear()


# Entry point - execute main function
main()
