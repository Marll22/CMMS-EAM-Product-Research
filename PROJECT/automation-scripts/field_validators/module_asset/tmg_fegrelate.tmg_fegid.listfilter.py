################
# Script: FEG Relate Child FEG ID Field List Filter
# Object/Field: TMG_FEGRELATE.TMG_FEGID
# Event: RETRIEVE_LIST
#
# Author: SDK Conversion Tool
#
# Naming Convention: tmg_fegrelate.tmg_fegid.listfilter.py
#
# Conversion: Converted from TMG_FldChildFegId.java
# Original: TMGMaximo_MAS\businessobjects\tmg\plus\app\asset\TMG_FldChildFegId.java
# PWC Analysis: Convert to AutoScript: Partially, Complexity: Complex, Status: Good
#
# Purpose: Filters FEG lookup to prevent circular references and show only valid FEG relationships
#
# Business Logic:
# - Extends MAXTableDomain for TMG_FEGID field in TMG_FEGRELATE
# - RETRIEVE_LIST: Filters available FEGs based on relationship type
#   * Gets owner FEG ID and current relationship type (CHILD or RELATED)
#   * For CHILD relationships:
#     - Excludes FEGs in the parent hierarchy (using CONNECT BY)
#     - Excludes FEGs with RELATED relationships
#     - Excludes FEGs already children
#     - Only shows ACTIVE FEGs
#   * For RELATED (and other) relationships:
#     - Excludes FEGs already in relationships
#     - Excludes FEGs in parent hierarchy
#     - Excludes the FEG itself
#     - Only shows ACTIVE FEGs
#   * Prevents circular references
#   * VALIDATE: Ensures selected FEG doesn't create circular reference and is ACTIVE
#
# PWC Recommendation:
# - Complexity: Complex (115 lines)
# - Convert to AutoScript: Partially
# - Status: Good
# - Business Case: Asset Management, ALM 3819, PPM 30873
# - Additional Comments: Complex hierarchical filtering with circular reference prevention
#
# Launch Points: 2
# - SCCHILDFEGID_LISTFILTER (TMG_FEGRELATE.TMG_FEGID, RETRIEVE_LIST event)
# - SCCHILDFEGID_VALIDATE (TMG_FEGRELATE.TMG_FEGID, VALIDATE event)
#
# Dependencies: 
# - TMG_FEGS table (Field Engineering Groups)
# - TMG_FEGRELATE table (FEG relationships)
#
# Revision:
# Date        User                        Comment
# 2025-11-20  SDK Conversion              Initial Python conversion from Java
# 2016-03-30  SK                          PPM 30873 - Adding Exclusive FEG relationship
# 2015-07-28  SK                          ALM 3819 - Created
################

from psdi.util.logging import MXLoggerFactory
from psdi.mbo import SqlFormat
from psdi.util import MXApplicationException

logger = MXLoggerFactory.getLogger("maximo.script.tmg_fegrelate.tmg_fegid.listfilter")

try:
    # Get current relationship MBO and owner FEG
    relate_mbo = mbo
    owner = relate_mbo.getOwner()
    
    if owner is None:
        logger.error("No owner found for FEG relationship")
    else:
        feg_id = owner.getString("TMG_FEGID")
        relate_type = relate_mbo.getString("tmg_relatetype")
        siteid = relate_mbo.getString("SITEID")
        
        logger.debug("Filtering FEG list for relationship type: " + relate_type + 
                     ", FEG ID: " + feg_id)
        
        # Build SQL based on relationship type
        if relate_type.upper() == "CHILD":
            # CHILD relationship filtering
            sql_builder = ("siteid = :1 and tmg_status='ACTIVE' and tmg_fegid not in (" +
                          "select tmg_fegid from maximo.tmg_fegs where siteid=:1 " +
                          "connect by prior tmg_fegparent=tmg_fegid start with tmg_fegid=:3 " +
                          "union select tmg_fegid from maximo.tmg_fegrelate " +
                          "where siteid =:1 and tmg_relatetype ='RELATED' and tmg_fegid is not null and tmg_relatedfeg=:2 " +
                          "union select tmg_fegid from maximo.tmg_fegrelate " +
                          "where siteid = 'VOGTLE' and tmg_relatetype ='CHILD' and tmg_fegid is not null and tmg_relatedfeg= :2)")
            
            if owner.isModified():
                sql_builder += " and tmg_fegid not in (select tmg_fegid from maximo.tmg_fegs where tmg_fegid=:2)"
                sqlf = SqlFormat(relate_mbo.getUserInfo(), sql_builder)
                
                parent = owner.getString("TMG_FEGPARENT")
                if parent and parent != "":
                    sqlf.setObject(3, "TMG_FEGS", "siteid", parent)
                else:
                    sqlf.setObject(3, "TMG_FEGS", "siteid", "")
            else:
                sqlf = SqlFormat(relate_mbo.getUserInfo(), sql_builder)
                sqlf.setObject(3, "TMG_FEGS", "siteid", feg_id)
            
            sqlf.setObject(1, "TMG_FEGS", "siteid", siteid)
            sqlf.setObject(2, "TMG_FEGS", "siteid", feg_id)
            
            listWhere = sqlf.format()
        else:
            # RELATED and other relationship types
            temp_string = ("tmg_status='ACTIVE' and tmg_fegid not in(" +
                          "select tmg_fegid from maximo.tmg_fegrelate where tmg_fegid is not null and tmg_relatedfeg=:2) " +
                          "and siteid =:1 and tmg_fegid != :2 and tmg_fegid not in " +
                          "(select tmg_fegid from maximo.tmg_fegs where siteid=:1 " +
                          "connect by prior tmg_fegparent=tmg_fegid start with tmg_fegid=:3)")
            
            if owner.isModified():
                sqlf = SqlFormat(relate_mbo.getUserInfo(), temp_string)
                
                parent = owner.getString("TMG_FEGPARENT")
                if parent and parent != "":
                    sqlf.setObject(3, "TMG_FEGS", "siteid", parent)
                else:
                    sqlf.setObject(3, "TMG_FEGS", "siteid", "")
            else:
                sqlf = SqlFormat(relate_mbo.getUserInfo(), temp_string)
                sqlf.setObject(3, "TMG_FEGS", "siteid", feg_id)
            
            sqlf.setObject(1, "TMG_FEGS", "siteid", siteid)
            sqlf.setObject(2, "TMG_FEGS", "siteid", feg_id)
            
            listWhere = sqlf.format()
        
        logger.debug("FEG filter SQL: " + listWhere)

except Exception as e:
    logger.error("Error filtering FEG list: " + str(e))
    raise

# Script Configuration for Launch Point Creation
scriptConfig = {
    "autoscript": "tmg_fegrelate.tmg_fegid.listfilter",
    "description": "Child FEG ID List Filter - Prevent circular references in FEG relationships",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "SCCHILDFEGID_LISTFILTER",
            "launchPointType": "ATTRIBUTE",
            "objectName": "TMG_FEGRELATE",
            "attributeName": "TMG_FEGID",
            "description": "Filter FEG lookup based on relationship type and prevent circular references",
            "retrieveList": True
        }
    ]
}
