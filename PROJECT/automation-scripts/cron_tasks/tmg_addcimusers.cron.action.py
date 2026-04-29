# =============================================================================
# Script Information
# =============================================================================
# Script Name: TMG_ADDCIMUSERS.CRON.ACTION
# Launch Point Type: OBJECT
# Active: True
# Debug Mode: False
#
# =============================================================================
# Description:
# =============================================================================
# Add authorized users to cimproduser table and remove users without access.
#
# This cron task performs two operations:
# 1. **Add Users with Access**: Inserts authorized users into CIMPRODUSER table
#    - Users must be in ACTIVE status
#    - Users must have READ access to specific applications (VS, VC, VLC, VA, VP)
#    - Access is determined via APPLICATIONAUTH and GROUPUSER tables
#
# 2. **Remove Users without Access**: Deletes users from CIMPRODUSER table
#    - Removes users who no longer have READ access
#    - Removes users who are no longer in ACTIVE status
#
# Applications Managed: VS, VC, VLC, VA, VP
#
# =============================================================================
# Author: Converted from TMG_AddCimUsersCronTask.java
# Naming Convention: TMG_AddCimUsersCronTask.java
#
# =============================================================================
# Revision History:
# =============================================================================
# Date         Author     Description
# 20180417     Fawley     1.0 - PPM 34296 - Cron to add authorized users to cimproduser table
# 20180419     Fawley     1.1 - PPM 34296 - Active users only, remove unneeded includes
# 20180502     Fawley     1.2 - PPM 34296 - Remove VAC app
# 20180525     Fawley     1.2 - PPM 36549 - Remove cimproduser records for users without access
# =============================================================================

from psdi.mbo import SqlFormat, DBShortcut
from psdi.server import MXServer
from java.sql import SQLException

def main():
    """
    Main function to manage CIM production user access.
    """
    # Initialize logger
    logger = MXServer.getMXServer().lookup("LOGGING")
    logger.info("TMG_AddCimUsersCronTask: Starting execution")
    
    # Initialize DBShortcut for direct SQL execution
    dbShortcut = DBShortcut()
    
    try:
        # Get MXINTADM user info for database operations
        userInfo = MXServer.getMXServer().getUserInfo("MXINTADM")
        dbShortcut.connect(userInfo.getConnectionKey())
        
        # ===== PART 1: Add Users with Access =====
        logger.info("Part 1: Adding users with access to CIMPRODUSER table")
        
        insertStmt = "insert into cimproduser (userid, productcode, hasld, cimproduserid) "
        insertStmt += "select userid, app, 0, cimproduseridseq.nextval from ( "
        insertStmt += "select gu.userid, a.app "
        insertStmt += "  from applicationauth a join groupuser gu on gu.groupname = a.groupname "
        insertStmt += " where a.app in ('VS','VC','VLC','VA','VP') and a.optionname = 'READ' "
        insertStmt += "   and gu.userid in (select userid from maxuser where status = 'ACTIVE') "
        insertStmt += "minus "
        insertStmt += "select userid, productcode from cimproduser "
        insertStmt += " where productcode in ('VS','VC','VLC','VA','VP') "
        insertStmt += ") "
        
        sqlStmt = SqlFormat(userInfo, insertStmt)
        dbShortcut.execute(sqlStmt)
        
        try:
            dbShortcut.commit()
            logger.info("Part 1: Successfully added new users with access")
        except SQLException as e:
            logger.error("TMG_AddCimUsersCronTask Commit error (Part 1): ")
            logger.error("", e)
        
        # ===== PART 2: Remove Users without Access =====
        logger.info("Part 2: Removing users without access from CIMPRODUSER table")
        
        deleteStmt = "delete from cimproduser where (userid, productcode) in ( "
        deleteStmt += "select userid, productcode from cimproduser "
        deleteStmt += " where productcode in ('VS','VC','VLC','VA','VP') "
        deleteStmt += "minus "
        deleteStmt += "select gu.userid, a.app "
        deleteStmt += "  from applicationauth a join groupuser gu on gu.groupname = a.groupname "
        deleteStmt += " where a.app in ('VS','VC','VLC','VA','VP') and a.optionname = 'READ' "
        deleteStmt += "   and gu.userid in (select userid from maxuser where status = 'ACTIVE') "
        deleteStmt += ") "
        
        sqlStmt = SqlFormat(userInfo, deleteStmt)
        dbShortcut.execute(sqlStmt)
        
        try:
            dbShortcut.commit()
            logger.info("Part 2: Successfully removed users without access")
        except SQLException as e:
            logger.error("TMG_AddCimUsersCronTask Commit error (Part 2): ")
            logger.error("", e)
    
    except Exception as e:
        logger.error("TMG_AddCimUsersCronTask Build SQL error: ")
        logger.error("", e)
    
    finally:
        # Close database connection
        if dbShortcut is not None:
            dbShortcut.close()
        logger.info("TMG_AddCimUsersCronTask: Completed execution")


# Entry point - execute main function
main()
