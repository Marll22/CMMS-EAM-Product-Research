# =============================================================================
# Script Information
# =============================================================================
# Script Name: TMG_PMWOGEN.CRON.ACTION
# Launch Point Type: OBJECT
# Active: True
# Debug Mode: False
#
# =============================================================================
# Description:
# =============================================================================
# Extends the base PMWoGenCronTask to generate work orders from Preventive 
# Maintenance (PM) records with custom email notifications.
#
# Key Features:
# 1. Generates work orders for PMs that are due based on lead time
# 2. Sends email notifications with work order generation results
# 3. Filters email content to remove "not due yet" or "not in season" messages
# 4. Logs generation results to file
# 5. Processes all active sites in the system
#
# Email Content Filtering:
# - Only includes messages with "Error" or "created work" keywords
# - Excludes: "PMs not due yet" and "does not fall within active season"
# - Provides solution messages for errors encountered
#
# =============================================================================
# Author: Converted from TMG_PMWoGenCronTask.java
# Naming Convention: TMG_PMWoGenCronTask.java
#
# =============================================================================
# Revision History:
# =============================================================================
# Date         Author     Description
# 20110929     GP         NEW - Created
# 20111005     GP         1.1 - Override base class, filter email content to remove
#                         "not due yet" and "not in season" messages
# =============================================================================

from java.io import FileOutputStream, PrintStream
from java.util import Properties
from psdi.mbo import MboConstants, SqlFormat, CombineWhereClauses
from psdi.server import MXServer
from psdi.util import Resolver, MXFormat, Message
from psdi.util import MXException, MXApplicationException

# Constants
VAR_NAMES = ["AUTOPMWOGEN", "WOGENEMAIL", "WOGENERATIONDAYS", "WOGENUSEFREQCRITRA", "WOGENWHERECLAUSE"]
ERROR_KEYWORD = "Error"
CREATED_WORK_KEYWORD = "created work"

def main():
    """
    Main function to generate PM work orders for all active sites.
    """
    # Initialize variables
    logger = MXServer.getMXServer().lookup("LOGGING")
    mxserver = MXServer.getMXServer()
    configData = mxserver.getConfig()
    userInfo = mbo.getUserInfo()
    logWriter = None
    isSystem = True
    
    logger.info("TMG_PMWoGenCronTask: Starting execution")
    
    try:
        # Get configuration
        adminEmail = configData.getProperty("mxe.adminEmail", None)
        logFilePath = croninstance.getParamAsString("logfile")
        
        if logFilePath is None or logFilePath == "":
            logFilePath = configData.getProperty("mxe.msgLogFile")
        
        logFilePath = logFilePath.strip()
        
        # Create log file
        try:
            if logFilePath.lower() == "stdout":
                logWriter = System.out
            elif logFilePath.lower() == "stderr":
                logWriter = System.err
            else:
                isSystem = False
                logWriter = PrintStream(FileOutputStream(logFilePath, True))
        except Exception as e1:
            logger.error(str(e1))
        
        # Get all active sites
        siteSet = mxserver.getMboSet("SITE", userInfo)
        siteSet.setWhere("active=1")
        siteSet.reset()
        
        if siteSet.isEmpty():
            logger.info("No active sites found")
            closeLogFile(logWriter, isSystem)
            return
        
        # Process each site
        index = 0
        while True:
            siteMbo = siteSet.getMbo(index)
            if siteMbo is None:
                break
            
            emailMessage = ""
            site = siteMbo.getString("SITEID")
            
            paramsMsg = [site]
            msg = Resolver.getResolver().getMessage("pm", "WogenMessage")
            logger.info(msg.getMessage(paramsMsg))
            
            # Get MAXVARS for this site
            maxVarSet = getMaxVar(siteMbo, VAR_NAMES, mxserver, userInfo, logger)
            
            # Check if auto PM work order generation is enabled
            if MXFormat.stringToBoolean(maxVarSet.getMbo(0).getString("varvalue")):
                # Get PM set for this site
                pmSet = mxserver.getMboSet("PM", siteMbo.getUserInfo())
                cwc = CombineWhereClauses()
                
                # Add where clause from MAXVARS if specified
                whereClause = maxVarSet.getMbo(4).getString("VARVALUE")
                if whereClause != "NULL":
                    cwc.addWhere(whereClause)
                
                cwc.addWhere("siteid ='" + site + "'")
                cwc.addWhere("parent is null")
                
                sqf = SqlFormat(siteMbo, cwc.getWhereClause())
                pmSet.setWhere(sqf.format())
                
                if not pmSet.isEmpty():
                    # Get generation parameters
                    useFreqCrit = MXFormat.stringToBoolean(maxVarSet.getMbo(3).getString("VARVALUE"))
                    leadTime = MXFormat.stringToInt(maxVarSet.getMbo(2).getString("VARVALUE"))
                    
                    # Create individual PM set for processing
                    individualSet = MXServer.getMXServer().getMboSet("PM", siteMbo.getUserInfo())
                    individualSet.setWhere(sqf.format())
                    
                    # Process each PM
                    for i in range(pmSet.count()):
                        pmMbo = pmSet.getMbo(i)
                        if pmMbo is None:
                            break
                        
                        pmnum = pmMbo.getString("pmnum")
                        siteid = pmMbo.getString("siteid")
                        
                        # Build where clause for individual PM
                        sqf2 = SqlFormat("pmnum = :1 and siteid = :2")
                        sqf2.setObject(1, "PM", "pmnum", pmnum)
                        sqf2.setObject(2, "PM", "siteid", siteid)
                        individualSet.setWhere(sqf2.format())
                        
                        # Generate work orders for this PM
                        try:
                            individualSet.generateWork(useFreqCrit, leadTime)
                        except MXApplicationException as me3:
                            logger.error("", me3)
                        
                        # Process warnings/messages
                        if individualSet.hasWarnings():
                            # Get notify email
                            if maxVarSet.getMbo(1).isNull("VARVALUE"):
                                notifyEmail = adminEmail
                            else:
                                notifyEmail = maxVarSet.getMbo(1).getString("VARVALUE")
                            
                            # Compose message
                            message = composeMsg(individualSet, site, mxserver)
                            
                            # Filter message - only include Error or CreatedWork messages
                            if ERROR_KEYWORD in message:
                                emailMessage += "\n" + message
                            if CREATED_WORK_KEYWORD in message:
                                emailMessage += "\n" + message
                            
                            # Write to log
                            writeLog(message, logWriter)
                    
                    # Send email if there are messages to send
                    if len(emailMessage) == 0:
                        emailMessage = "No WO generated or no errors created while generating the wos for this " + site
                    
                    if len(emailMessage) > 0:
                        # Add error solution message if errors exist
                        if ERROR_KEYWORD in emailMessage:
                            errorsolutionmsg = MXServer.getMXServer().getMaxMessageCache().getTaggedMessage(
                                "pmwogen", "tmg_wogenerrsolution").getMessage().toString()
                            # Remove first 13 characters if needed
                            if len(errorsolutionmsg) > 13:
                                errorsolutionmsg = errorsolutionmsg[13:]
                            emailMessage = errorsolutionmsg + "\n" + emailMessage
                        
                        # Write email
                        writeEmail(emailMessage, site, notifyEmail, adminEmail)
                    
                    pmSet.reset()
            
            index += 1
    
    except Exception as e:
        logger.error("TMG_PMWoGenCronTask error: ", e)
    
    finally:
        # Close log file
        try:
            closeLogFile(logWriter, isSystem)
        except Exception as e:
            logger.error("", e)
    
    logger.info("TMG_PMWoGenCronTask: Completed execution")


def getMaxVar(siteMbo, varNames, mxserver, userInfo, logger):
    """
    Get MAXVARS records for the specified variable names.
    
    Args:
        siteMbo: Site MBO
        varNames: Array of variable names to retrieve
        mxserver: MXServer instance
        userInfo: UserInfo instance
        logger: MXLogger instance
    
    Returns:
        MboSet of MAXVARS records
    """
    # Build where clause for variable names
    varwhere = "varname in ("
    firstOne = True
    
    for i in range(len(varNames)):
        if not firstOne:
            varwhere += ",'"
        else:
            varwhere += "'"
        varwhere += varNames[i]
        varwhere += "'"
        firstOne = False
    
    varwhere += ")"
    
    # Create SQL format with site ID
    sf = SqlFormat(siteMbo, "siteid = :siteid and " + varwhere)
    vars = mxserver.getMboSet("MAXVARS", userInfo)
    vars.setWhere(sf.format())
    vars.setOrderBy("varname")
    
    return vars


def writeEmail(message, site, notifyEmail, adminEmail):
    """
    Send email notification with PM work order generation results.
    
    Args:
        message: Email message content
        site: Site ID
        notifyEmail: Recipient email address
        adminEmail: Admin email address (sender)
    """
    try:
        param = [site]
        subject = Resolver.getResolver().getMessage("pm", "GenWOEmailSubject").getMessage(param)
        MXServer.sendEMail(notifyEmail, adminEmail, subject, message)
    except Exception as e:
        print("Error sending email: " + str(e))


def composeMsg(set, site, mxserver):
    """
    Compose message from PM set warnings.
    
    Args:
        set: PM MboSet with warnings
        site: Site ID
        mxserver: MXServer instance
    
    Returns:
        Composed message string
    """
    param = [mxserver.getDate(), site]
    msg = Resolver.getResolver().getMessage("pm", "CronPMGenWOResult").getMessage(param)
    
    if set is not None and set.hasWarnings():
        exs = set.getWarnings()
        for i in range(len(exs)):
            msg += "\n" + exs[i].getMessage()
    
    return msg


def writeLog(msg, logWriter):
    """
    Write message to log file.
    
    Args:
        msg: Message to write
        logWriter: PrintStream writer
    """
    if logWriter is None:
        return
    
    try:
        logWriter.println(msg)
        logWriter.flush()
    except Exception as e:
        print("Error writing to log: " + str(e))


def closeLogFile(logWriter, isSystem):
    """
    Close log file.
    
    Args:
        logWriter: PrintStream writer
        isSystem: Boolean indicating if writer is System.out or System.err
    """
    if logWriter is None:
        return
    
    try:
        logWriter.println("")
        logWriter.flush()
        if not isSystem:
            logWriter.close()
    except Exception as e:
        print("Error closing log file: " + str(e))


# Entry point - execute main function
main()
