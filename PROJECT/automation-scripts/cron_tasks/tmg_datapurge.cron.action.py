################
# Script:
# Cron Task Action Launch Point
#
# Launch Point: TMG_DATAPURGE.CRON.ACTION
# Object: N/A (Cron Task)
# Action: Cron Task Instance Execution
#
# Author: Converted from Java CronTask (TMG_DataPurgeCronTask.java)
#
# Naming Convention: tmg_datapurge.cron.action.py
#
# Original Java: TMG_DataPurgeCronTask.java (tmg.common package)
# Conversion Date: 2025-11-06
#
# Description:
#   Cron task to purge data from configurable database tables based on
#   TMG_DATAPURGECONFIG settings. Performs batch deletion with configurable
#   wait times to manage database load.
#
# Parameters (configured in Cron Task Instance):
#   - PURGE_CONFIG: Configuration name from TMG_DATAPURGECONFIG table
#   - BATCH_SIZE: Number of records to delete per batch
#   - BATCH_WAIT_SECONDS: Wait time between batches (seconds)
#
# Revision:
# Date        User                        Comment
# 2025-11-06  System                      Converted from Java CronTask to Python automation script
# 2017-01-25  X2CJCOUR                    Original Java creation
# 2017-06-12  X2CJCOUR                    PPM 32664 - Added wait time for batchWaitSeconds per loop
# 2018-07-11  X2CJCOUR                    PPM 33655 - Message Tracking/Reprocessing config support
################

from psdi.mbo import MboConstants
from psdi.server import MXServer
from psdi.util.logging import MXLogger
from java.util import Date
from java.lang import Thread
from java.sql import SQLException

# Initialize logger
logger = MXServer.getMXServer().lookup("LOGGING")
scriptName = "TMG_DATAPURGE.CRON.ACTION"

def main():
    """
    Main cron task execution function.
    Purges data from configured database tables in batches.
    """
    try:
        logger.info(scriptName + ": Starting data purge cron task")
        
        # Get cron task instance parameters
        purgeConfig = croninstance.getParamAsString("PURGE_CONFIG")
        batchSize = croninstance.getParamAsInt("BATCH_SIZE")
        batchWaitSeconds = croninstance.getParamAsInt("BATCH_WAIT_SECONDS")
        
        # Validate required parameters
        if not purgeConfig or purgeConfig.strip() == "":
            raise Exception("PURGE_CONFIG parameter is missing or empty")
        
        if batchSize is None or batchSize <= 0:
            raise Exception("BATCH_SIZE parameter is missing or invalid")
        
        if batchWaitSeconds is None or batchWaitSeconds < 0:
            raise Exception("BATCH_WAIT_SECONDS parameter is missing or invalid")
        
        logger.info(scriptName + ": Parameters validated - Config: " + purgeConfig + 
                   ", BatchSize: " + str(batchSize) + 
                   ", WaitSeconds: " + str(batchWaitSeconds))
        
        # Execute data purge
        purgeTableData(purgeConfig, batchSize, batchWaitSeconds)
        
        logger.info(scriptName + ": Data purge completed successfully")
        
    except Exception, e:
        errorMsg = scriptName + ": Cron task failed with exception: " + str(e)
        logger.error(errorMsg)
        logger.error(scriptName + ": Stack trace", e)
        # Re-raise to mark cron task as failed
        raise


def purgeTableData(purgeConfig, batchSize, batchWaitSeconds):
    """
    Purge data from specified table using configuration settings.
    
    Args:
        purgeConfig (str): Configuration name from TMG_DATAPURGECONFIG
        batchSize (int): Number of records to delete per batch
        batchWaitSeconds (int): Wait time between batches
    """
    logger.info(scriptName + ": Entering purgeTableData()")
    logger.debug(scriptName + ": ----------------------------------------------")
    logger.debug(scriptName + ":           MAXIMO Table Purge Program          ")
    logger.debug(scriptName + ": ----------------------------------------------")
    logger.debug(scriptName + ": PurgeConfig: " + purgeConfig)
    logger.debug(scriptName + ": BatchSize: " + str(batchSize))
    logger.debug(scriptName + ": BatchWaitSeconds: " + str(batchWaitSeconds))
    logger.debug(scriptName + ": --                                          --")
    
    startTime = Date()
    logger.debug(scriptName + ": Start Time: " + str(startTime))
    
    # Get MXServer and user info
    mxServer = MXServer.getMXServer()
    userInfo = mxServer.getSystemUserInfo()
    
    # Query purge configuration
    purgeConfigSet = None
    connection = None
    statement = None
    resultSet = None
    totalRecordsDeleted = 0
    
    try:
        # Get purge configuration from TMG_DATAPURGECONFIG table
        purgeConfigSet = mxServer.getMboSet("TMG_DATAPURGECONFIG", userInfo)
        purgeConfigSet.setWhere("tmg_configname = '" + purgeConfig + "'")
        purgeConfigSet.reset()
        
        if purgeConfigSet.isEmpty():
            raise Exception("Purge configuration '" + purgeConfig + "' not found in TMG_DATAPURGECONFIG")
        
        # Get table name and where clause
        configMbo = purgeConfigSet.getMbo(0)
        tableName = configMbo.getString("TMG_TABLE")
        baseWhereClause = configMbo.getString("TMG_WHERECLAUSE")
        
        if not tableName or tableName.strip() == "":
            raise Exception("TMG_TABLE is not configured for purge config: " + purgeConfig)
        
        if not baseWhereClause or baseWhereClause.strip() == "":
            raise Exception("TMG_WHERECLAUSE is not configured for purge config: " + purgeConfig)
        
        logger.debug(scriptName + ": Table Name: " + tableName)
        logger.debug(scriptName + ": Base Where Clause: " + baseWhereClause)
        
        # Get database connection
        connection = userInfo.getConnection()
        statement = connection.createStatement()
        
        # Build where clause with batch limit
        # Note: ROWNUM is Oracle-specific; adjust for other databases
        whereClause = baseWhereClause + " AND ROWNUM <= " + str(batchSize)
        
        # Initial count query
        countQuery = "SELECT COUNT(*) FROM " + tableName + " WHERE " + whereClause
        logger.debug(scriptName + ": Count Query: " + countQuery)
        
        resultSet = statement.executeQuery(countQuery)
        delRecordSize = 0
        if resultSet.next():
            delRecordSize = resultSet.getInt(1)
        resultSet.close()
        
        logger.debug(scriptName + ": Initial records to delete: " + str(delRecordSize))
        
        # Batch deletion loop
        batchNumber = 0
        while delRecordSize > 0:
            batchNumber += 1
            totalRecordsDeleted += delRecordSize
            
            deleteStartTime = Date()
            logger.debug(scriptName + ": Batch " + str(batchNumber) + 
                        " - Delete Start Time: " + str(deleteStartTime))
            
            # Execute delete
            deleteQuery = "DELETE FROM " + tableName + " WHERE " + whereClause
            logger.debug(scriptName + ": Delete Query: " + deleteQuery)
            
            recordsDeleted = statement.executeUpdate(deleteQuery)
            logger.debug(scriptName + ": Batch " + str(batchNumber) + 
                        " - Records deleted: " + str(recordsDeleted))
            
            # Commit transaction
            try:
                connection.commit()
                logger.debug(scriptName + ": Batch " + str(batchNumber) + " - Commit successful")
            except SQLException, sqlEx:
                logger.error(scriptName + ": SQL Commit Error for batch " + str(batchNumber), sqlEx)
                connection.rollback()
                raise
            
            deleteEndTime = Date()
            logger.debug(scriptName + ": Batch " + str(batchNumber) + 
                        " - Delete End Time: " + str(deleteEndTime))
            
            # Check remaining records
            resultSet = statement.executeQuery(countQuery)
            if resultSet.next():
                delRecordSize = resultSet.getInt(1)
            else:
                delRecordSize = 0
            resultSet.close()
            
            logger.debug(scriptName + ": Batch " + str(batchNumber) + 
                        " - Remaining records: " + str(delRecordSize))
            
            # Wait between batches if more records to delete
            if delRecordSize > 0:
                waitStartTime = Date()
                logger.debug(scriptName + ": Batch " + str(batchNumber) + 
                            " - Start Wait Time: " + str(waitStartTime) + 
                            " (waiting " + str(batchWaitSeconds) + " seconds)")
                
                # Sleep for specified seconds
                Thread.sleep(batchWaitSeconds * 1000)  # Convert to milliseconds
                
                waitEndTime = Date()
                logger.debug(scriptName + ": Batch " + str(batchNumber) + 
                            " - End Wait Time: " + str(waitEndTime))
        
        # Log final results
        endTime = Date()
        logger.debug(scriptName + ": ----------------------------------------------")
        logger.debug(scriptName + ": Total Batches Processed: " + str(batchNumber))
        logger.debug(scriptName + ": Total Records Deleted: " + str(totalRecordsDeleted))
        logger.debug(scriptName + ": End Time: " + str(endTime))
        logger.debug(scriptName + ": ----------------------------------------------")
        
        logger.info(scriptName + ": Successfully purged " + str(totalRecordsDeleted) + 
                   " records from " + tableName)
        
    except Exception, e:
        logger.error(scriptName + ": Error in purgeTableData()", e)
        raise
        
    finally:
        # Clean up resources
        if resultSet is not None:
            try:
                resultSet.close()
            except:
                pass
        
        if statement is not None:
            try:
                statement.close()
            except:
                pass
        
        if purgeConfigSet is not None:
            try:
                purgeConfigSet.close()
            except:
                pass
        
        logger.info(scriptName + ": Leaving purgeTableData()")


# Execute main function
main()
