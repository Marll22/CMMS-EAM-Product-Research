# =============================================================================
# Script Information
# =============================================================================
# Script Name: TMG_MEASUREPOINTWOGEN.CRON.ACTION
# Launch Point Type: OBJECT
# Active: True
# Debug Mode: False
#
# =============================================================================
# Description:
# =============================================================================
# Generate work orders from Measure Points based on measurement readings.
#
# Key Features:
# 1. Processes all active sites (or specific org/site from parameters)
# 2. Retrieves measurements based on SQL parameter filter
# 3. Generates work orders for measure points with criteria
# 4. Sends email notifications with generation results
# 5. Logs all generation activity to file
#
# SQL Parameter Filter:
# - Custom SQL WHERE clause to filter measurements
# - PPM37617: Restricts measurepoint set to sysdate -1
# - Example: "measurementdate >= sysdate - 1"
#
# =============================================================================
# Author: Converted from TMG_MeasurePointWoGenCronTask.java
# Naming Convention: TMG_MeasurePointWoGenCronTask.java
#
# =============================================================================
# Revision History:
# =============================================================================
# Date         Author     Description
# 20181030     VD         1.1 - PPM37617 - Modified code to restrict measurepoint 
#                         set to sysdate -1
# =============================================================================

from java.io import FileOutputStream, PrintStream
from java.util import Properties
from psdi.mbo import MboConstants, SqlFormat, CombineWhereClauses
from psdi.server import MXServer
from psdi.util import Resolver, MXFormat, Message
from psdi.util import MXException, MXApplicationException

# Constants
VAR_NAMES = ["AUTOMPWOGEN", "MPWOGENEMAIL", "MPWOGENUSECRITERIA"]
POS_AUTOMPWOGEN = 0
POS_MPWOGENEMAIL = 1
POS_MPWOGENUSECRITERIA = 2

def main():
    """
    Main function to generate work orders from measure points.
    """
    # Initialize variables
    logger = MXServer.getMXServer().lookup("LOGGING")
    mxserver = MXServer.getMXServer()
    configData = mxserver.getConfig()
    userInfo = mbo.getUserInfo()
    logWriter = None
    isSystem = True
    
    logger.info("TMG_MeasurePointWoGenCronTask: Starting execution")
    logger.debug("Cron Task TMG_MeasurePointWoGenCronTask Initialising...")
    
    try:
        # Get parameters
        logFilePath = croninstance.getParamAsString("logfile")
        if logFilePath is None or logFilePath == "":
            logFilePath = configData.getProperty("mxe.msgLogFile")
        if logFilePath is None or logFilePath == "":
            logFilePath = "c:\\temp\\MeasurePointWogenCron.log"
        logFilePath = logFilePath.strip()
        
        notifyEmail = croninstance.getParamAsString("emailto")
        adminEmail = configData.getProperty("mxe.adminEmail", None)
        organization = croninstance.getParamAsString("orgid")
        site = croninstance.getParamAsString("siteid")
        sqlString = croninstance.getParamAsString("sql")
        
        # Create log file
        try:
            if logFilePath.lower() == "stdout":
                logWriter = System.out
            elif logFilePath.lower() == "stderr":
                logWriter = System.err
            else:
                isSystem = False
                logWriter = PrintStream(FileOutputStream(logFilePath, True))
                logger.debug("preparelogfile: " + str(logWriter))
            
            # Write header to log
            headerMsg = translateMsg("header", "measurepointwogencron")
            logWriter.println(headerMsg + " " + str(MXServer.getMXServer().getDate()))
        except Exception as e1:
            logger.error(str(e1))
            if notifyEmail is None or adminEmail is None or notifyEmail == "" or adminEmail == "":
                logger.debug("abort - no email configuration")
                return
        
        # Get site set
        siteSet = mxserver.getMboSet("SITE", userInfo)
        
        # Build where clause for org/site filtering
        orgsitecronparamclause = CombineWhereClauses()
        orgsitecronparamclause.addWhere("active=1")
        
        bind = 1
        if organization is not None and organization != "":
            orgsitecronparamclause.addWhere("orgid = :" + str(bind))
            bind = 2
        
        if site is not None and site != "":
            orgsitecronparamclause.addWhere("siteid = :" + str(bind))
        
        cronspecificorgsite = orgsitecronparamclause.getWhereClause()
        
        if cronspecificorgsite is not None and cronspecificorgsite != "":
            siteorgsqf = SqlFormat(userInfo, cronspecificorgsite)
            
            if organization is not None and organization != "":
                siteorgsqf.setObject(1, "ORGANIZATION", "ORGID", organization)
                if site is not None and site != "":
                    siteorgsqf.setObject(2, "SITE", "SITEID", site)
            elif site is not None and site != "":
                siteorgsqf.setObject(1, "SITE", "SITEID", site)
            
            siteSet.setWhere(siteorgsqf.format())
        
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
            currentSite = siteMbo.getString("SITEID")
            
            paramsMsg = [currentSite]
            logger.info(translateMsg("WogenMessage", "measurepointwogencron", paramsMsg))
            
            # Get MAXVARS for this site
            maxVarSet = getMaxVar(siteMbo, VAR_NAMES, mxserver, userInfo)
            
            # Check if auto measure point work order generation is enabled
            genwo = maxVarSet.getMbo(POS_AUTOMPWOGEN).getString("VARVALUE")
            if genwo is not None and genwo != "" and MXFormat.stringToBoolean(genwo):
                # Get measure point set
                measurePointSet = mxserver.getMboSet("MEASUREPOINT", siteMbo.getUserInfo())
                cwc = CombineWhereClauses()
                cwc.addWhere("siteid = :siteid")
                sqf = SqlFormat(siteMbo, cwc.getWhereClause())
                measurePointSet.setWhere(sqf.format())
                
                if not measurePointSet.isEmpty():
                    # Get measurements based on SQL parameter filter
                    measurementSet = MXServer.getMXServer().getMboSet("MEASUREMENT", siteMbo.getUserInfo())
                    measurementSet.setWhere(sqlString)
                    measurementSet.reset()
                    
                    # Process each measurement
                    while True:
                        measurementMbo = measurementSet.getMbo(0)
                        if measurementMbo is None:
                            break
                        
                        pointnum = measurementMbo.getString("pointnum")
                        siteid = measurementMbo.getString("siteid")
                        
                        # Build where clause for individual measure point
                        sqf2 = SqlFormat("pointnum = :1 and siteid = :2")
                        sqf2.setObject(1, "MEASUREPOINT", "pointnum", pointnum)
                        sqf2.setObject(2, "MEASUREPOINT", "siteid", siteid)
                        
                        # Get individual measure point set
                        individualSet = MXServer.getMXServer().getMboSet("MEASUREPOINT", siteMbo.getUserInfo())
                        individualSet.setWhere(sqf2.format())
                        individualSet.reset()
                        
                        # Get use action criteria parameter
                        genwoWithCriteria = maxVarSet.getMbo(POS_MPWOGENUSECRITERIA).getString("VARVALUE")
                        useActionCrit = False
                        if genwoWithCriteria is not None and genwoWithCriteria != "":
                            useActionCrit = MXFormat.stringToBoolean(genwoWithCriteria)
                        
                        # Select all measure points and generate work orders
                        individualSet.select(0, individualSet.count())
                        individualSet.generateWorkOrdersForSet(MXServer.getMXServer().getDate(), None, useActionCrit, True)
                        
                        # Process warnings/messages
                        if individualSet.hasWarnings():
                            # Get notify email if not set
                            if notifyEmail is None or notifyEmail == "":
                                if maxVarSet.getMbo(POS_MPWOGENEMAIL).isNull("VARVALUE"):
                                    if adminEmail is not None and adminEmail != "":
                                        notifyEmail = adminEmail
                                else:
                                    notifyEmail = maxVarSet.getMbo(POS_MPWOGENEMAIL).getString("VARVALUE")
                            
                            # Compose message
                            message = composeMsg(individualSet, currentSite)
                            writeLog(message, logWriter)
                            
                            if notifyEmail is not None and notifyEmail != "":
                                emailMessage += "\n" + message
                        
                        # Remove processed measurement
                        measurementSet.remove(measurementMbo)
                    
                    # Write finish message to log
                    finishMessage = finishMsg("", currentSite, mxserver)
                    writeLog(finishMessage, logWriter)
                
                # Send email if there are messages
                if len(emailMessage) > 0:
                    writeEmail(emailMessage, currentSite, notifyEmail, adminEmail, mxserver)
                
                measurePointSet.reset()
            
            index += 1
    
    except Exception as e:
        logger.error("TMG_MeasurePointWoGenCronTask error: ", e)
    
    finally:
        # Close log file
        try:
            closeLogFile(logWriter, isSystem)
        except Exception as e:
            logger.error("", e)
    
    logger.info("TMG_MeasurePointWoGenCronTask: Completed execution")


def getMaxVar(siteMbo, varNames, mxserver, userInfo):
    """
    Get MAXVARS records for the specified variable names.
    
    Args:
        siteMbo: Site MBO
        varNames: Array of variable names
        mxserver: MXServer instance
        userInfo: UserInfo instance
    
    Returns:
        MboSet of MAXVARS records
    """
    # Build where clause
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
    
    # Create SQL format
    sf = SqlFormat(siteMbo, "siteid = :siteid and " + varwhere)
    vars = mxserver.getMboSet("MAXVARS", userInfo)
    vars.setWhere(sf.format())
    vars.setOrderBy("varname")
    
    return vars


def writeEmail(message, site, notifyEmail, adminEmail, mxserver):
    """
    Send email notification with measure point work order generation results.
    
    Args:
        message: Email message content
        site: Site ID
        notifyEmail: Recipient email address
        adminEmail: Admin email address
        mxserver: MXServer instance
    """
    try:
        param = [site]
        subject = translateMsg("subject", "measurepointwogencron", param)
        messageToSend = finishMsg(message, site, mxserver)
        MXServer.sendEMail(notifyEmail, adminEmail, subject, messageToSend)
    except Exception as e:
        print("Error sending email: " + str(e))


def composeMsg(set, site):
    """
    Compose message from measure point set warnings.
    
    Args:
        set: MeasurePoint MboSet with warnings
        site: Site ID
    
    Returns:
        Composed message string
    """
    msg = ""
    
    if set is not None and set.hasWarnings():
        exs = set.getWarnings()
        for i in range(len(exs)):
            msg += "\n" + exs[i].getMessage()
    
    return msg


def finishMsg(msg, site, mxserver):
    """
    Finish message with site and date information.
    
    Args:
        msg: Message to finish
        site: Site ID
        mxserver: MXServer instance
    
    Returns:
        Finished message string
    """
    param = [site, mxserver.getDate()]
    finishText = Resolver.getResolver().getMessage("measurepointwogencron", "CronCondMonGenWOResult").getMessage(param)
    msg += "\n\n" + finishText
    
    return msg


def translateMsg(key, groupName, param=None):
    """
    Translate message key to localized text.
    
    Args:
        key: Message key
        groupName: Message group name
        param: Optional parameters array
    
    Returns:
        Translated message string
    """
    msg = Resolver.getResolver().getMessage(groupName, key)
    if param is not None:
        return msg.getMessage(param)
    else:
        return msg.getMessage()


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
