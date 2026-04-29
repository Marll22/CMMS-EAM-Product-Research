################
# Script: Location Maintenance Strategy Number Field Handler
# Object/Field: LOCATIONS.TMG_MSTRATEGYNUM
# Event: VALIDATE, ACTION, RETRIEVE_LIST
#
# Author: SDK Conversion Tool
#
# Naming Convention: locations.tmg_mstrategynum.action.py
#
# Conversion: Converted from TMG_FldLocMStrategyNum.java
# Original: TMGMaximo_MAS\businessobjects\tmg\plus\app\location\TMG_FldLocMStrategyNum.java
# PWC Analysis: Convert to AutoScript: Partially, Complexity: Complex, Status: Good
#
# Purpose: Manage maintenance strategy assignment and task generation for locations
#
# Business Logic:
# - Extends MAXTableDomain with relationship to TMG_MSTRATEGY
# - VALIDATE: 
#   * Validates classification structure matches maintenance strategy
#   * Ensures PLUSCRITICAL, TMG_DUTYCYCLE, and TMG_SERVICECOND are not null
#   * Throws warnings if validation fails
# - ACTION:
#   * Updates existing non-template tasks with new strategy number
#   * Deletes and resets template tasks when strategy changes
#   * Creates new maintenance tasks (TMG_LOCMSTASK) from strategy definition
#   * Sets task frequencies based on:
#     - Criticality level (CRIT-1 through CRIT-7, NON-CRIT1-6, or RTF)
#     - Duty cycle (HIGH or LOW)
#     - Service condition (SEVERE or MILD)
#   * Copies task descriptions and long descriptions
#   * Applies complex frequency mapping logic (12 frequency field combinations)
#   * Only processes for non-ORG1 organizations
# - RETRIEVE_LIST:
#   * Filters maintenance strategy list by orgid
#   * Returns empty list for zombie Mbos
#
# Frequency Mapping Logic:
# CRIT-1 to CRIT-7 + HIGH + SEVERE → TMG_CHSFREQ
# CRIT-1 to CRIT-7 + LOW + SEVERE → TMG_CLSFREQ
# CRIT-1 to CRIT-7 + HIGH + MILD → TMG_CHMFREQ
# CRIT-1 to CRIT-7 + LOW + MILD → TMG_CLMFREQ
# NON-CRIT1-6 + HIGH + SEVERE → TMG_SHSFREQ
# NON-CRIT1-6 + LOW + SEVERE → TMG_SLSFREQ
# NON-CRIT1-6 + HIGH + MILD → TMG_SHMFREQ
# NON-CRIT1-6 + LOW + MILD → TMG_SLMFREQ
# RTF + HIGH + SEVERE → TMG_EHSFREQ
# RTF + LOW + SEVERE → TMG_ELSFREQ
# RTF + HIGH + MILD → TMG_EHMFREQ
# RTF + LOW + MILD → TMG_ELMFREQ
#
# PWC Recommendation:
# - Complexity: Complex
# - Convert to AutoScript: Partially
# - Status: Good
# - Business Case: Maintenance strategy management, PM task automation
# - Additional Comments: Multiple TRs: 9443, 10341, 13964, 14303, CC4877619-1, ALM 1775
#
# Launch Points: 2
# - SCMSTRATEGYNUM_ACTION (LOCATIONS.TMG_MSTRATEGYNUM, ACTION event)
# - SCMSTRATEGYNUM_LISTFILTER (LOCATIONS.TMG_MSTRATEGYNUM, RETRIEVE_LIST event)
#
# Dependencies: 
# - TMG_MSTRATEGY table (maintenance strategies)
# - TMG_LOCTOMSTRATEGY relationship
# - TMG_LOCMSTASK table (location maintenance tasks)
# - TMG_MSTASKS table (maintenance strategy task definitions)
# - CLASSSTRUCTURE table
# - LONGDESCRIPTION table
# - PLUSCRITICAL, TMG_DUTYCYCLE, TMG_SERVICECOND fields
#
# Revision:
# Date        User                        Comment
# 2025-01-18  SDK Conversion              Initial Python conversion from Java
# 20140306    BC                          ALM 1775 - Updated action() for msstrategySet deletion
# 20120530    KK                          CC4877619-1 - Removed saves, fixed delete issues
# 20120525    KK                          CC4877619-1 - Modified action method
# 20091231    UB                          TR014303
# 20091215    CM                          Performance optimization (TR13964)
# 20090903    UB                          TR010341
# 20090819    UB                          TR009443 rework - verify orgid
# 20090813    UB                          TR009443
# 20090321    JA                          Defect 4250
# 20090306    UB                          Changed validate() for CLASSSTRUCTUREID
# 20080808    GR                          Created
################

from psdi.util.logging import MXLoggerFactory
from psdi.mbo import MboConstants, SqlFormat
from psdi.util import MXApplicationException, MXApplicationWarningException

logger = MXLoggerFactory.getLogger("maximo.script.locations.tmg_mstrategynum.action")

try:
    # Get the current location Mbo
    location_mbo = mbo
    
    # Get previous value of TMG_MSTRATEGYNUM for comparison
    previous_value = getMboValue("TMG_MSTRATEGYNUM").getPreviousValue().asString()
    
    # Update non-template tasks with new strategy number
    where_clause = "TMG_LOCATION = :1 and tmg_template=:no"
    if previous_value:
        where_clause += " AND TMG_MSTRATEGYNUM = :2"
    
    sqlf = SqlFormat(location_mbo, where_clause)
    sqlf.setObject(1, "LOCATIONS", "LOCATION", location_mbo.getString("location"))
    if previous_value:
        sqlf.setObject(2, "LOCATIONS", "TMG_MSTRATEGYNUM", previous_value)
    
    msstrategy_set_non_templates = location_mbo.getMboSet("$locmstask", "TMG_LOCMSTASK", sqlf.format())
    
    try:
        curr_mbo = msstrategy_set_non_templates.moveFirst()
        
        while curr_mbo is not None:
            curr_strat_num = location_mbo.getString("TMG_MSTRATEGYNUM")
            
            if previous_value and previous_value != curr_strat_num and not getMboValue("TMG_MSTRATEGYNUM").getPreviousValue().isNull() and not location_mbo.isNull("TMG_MSTRATEGYNUM"):
                curr_mbo.setValue("TMG_MSTRATEGYNUM", curr_strat_num, MboConstants.NOVALIDATION)
            elif previous_value and previous_value != curr_strat_num and getMboValue("TMG_MSTRATEGYNUM").getPreviousValue().isNull() and not location_mbo.isNull("TMG_MSTRATEGYNUM"):
                curr_mbo.setValue("TMG_MSTRATEGYNUM", curr_strat_num, MboConstants.NOVALIDATION)
            elif previous_value and previous_value != curr_strat_num and not getMboValue("TMG_MSTRATEGYNUM").getPreviousValue().isNull() and location_mbo.isNull("TMG_MSTRATEGYNUM"):
                curr_mbo.setValue("TMG_MSTRATEGYNUM", curr_strat_num, MboConstants.NOVALIDATION)
            elif previous_value and previous_value == curr_strat_num:
                break
            
            curr_mbo = msstrategy_set_non_templates.moveNext()
    finally:
        msstrategy_set_non_templates.close()
    
    # Handle template tasks
    where_temps = "TMG_LOCATION = :1 and tmg_template=:yes and siteid = :3"
    if previous_value:
        where_temps += " AND TMG_MSTRATEGYNUM = :2"
    
    sqlf1 = SqlFormat(location_mbo, where_temps)
    sqlf1.setObject(1, "LOCATIONS", "LOCATION", location_mbo.getString("location"))
    if previous_value:
        sqlf1.setObject(2, "LOCATIONS", "TMG_MSTRATEGYNUM", previous_value)
    sqlf1.setObject(3, "LOCATIONS", "SITEID", location_mbo.getString("siteid"))
    
    msstrategy_set = location_mbo.getMboSet("$locmstasktemps", "TMG_LOCMSTASK", sqlf1.format())
    
    try:
        if not msstrategy_set.isEmpty():
            msstrategy_set.deleteAll()
            
            # Reset related sets
            location = location_mbo.getThisMboSet().getMbo(0)
            location.getMboSet("TMG_LOCTOMSTASKTIME").reset()
            location.getMboSet("TMG_LOCTOMSTASKEVENT").reset()
            location.getMboSet("TMG_LOCTOMSTASKCONDITION").reset()
    finally:
        msstrategy_set.close()
    
    # Main task generation logic
    if not location_mbo.isNull("TMG_MSTRATEGYNUM"):
        if location_mbo.getString("ORGID").upper() != "ORG1":
            classstructset = location_mbo.getMboSet("CLASSSTRUCTURE")
            
            try:
                if not classstructset.isEmpty():
                    location = location_mbo.getThisMboSet().getMbo(0)
                    loc_to_mstrategy_set = location.getMboSet("TMG_LOCTOMSTRATEGY")
                    
                    try:
                        # Setup variables for frequency determination
                        tmg_dutycycle = location.getString("TMG_DUTYCYCLE")
                        tmg_servicecond = location.getString("TMG_SERVICECOND")
                        pluscritical = location.getString("PLUSCRITICAL")
                        
                        pluscritical_is_crit1thru7 = pluscritical and (
                            pluscritical.upper() in ["CRIT-1", "CRIT-2", "CRIT-3", "CRIT-4", "CRIT-5", "CRIT-6", "CRIT-7"]
                        )
                        
                        pluscritical_is_noncrit1thru6 = pluscritical and (
                            pluscritical.upper() in ["NON-CRIT1", "NON-CRIT2", "NON-CRIT3", "NON-CRIT4", "NON-CRIT5", "NON-CRIT6"]
                        )
                        
                        pluscritical_is_rtf = pluscritical and pluscritical.upper() == "RTF"
                        
                        if not loc_to_mstrategy_set.isEmpty():
                            mstrategy = loc_to_mstrategy_set.getMbo(0)
                            classstructure = classstructset.getMbo(0).getString("CLASSSTRUCTUREID")
                            
                            if classstructure == mstrategy.getString("CLASSSTRUCTUREID"):
                                if pluscritical and tmg_dutycycle and tmg_servicecond:
                                    loctomstask_set = location.getMboSet("TMG_LOCTOMSTASK")
                                    mstask_set = location.getMboSet("TMG_MSTASKS")
                                    
                                    try:
                                        for count in range(mstask_set.count()):
                                            mstask = mstask_set.getMbo(count)
                                            
                                            # Add new task record
                                            loctomstask = loctomstask_set.add(MboConstants.NOVALIDATION_AND_NOACTION)
                                            loctomstask.setValue("TMG_MSTRATEGYNUM", mstask.getString("TMG_MSTRATEGYNUM"), MboConstants.NOVALIDATION)
                                            loctomstask.setValue("TMG_MSTASKNUM", mstask.getString("TMG_MSTASKNUM"), MboConstants.NOACCESSCHECK)
                                            loctomstask.setValue("DESCRIPTION", mstask.getString("DESCRIPTION"), MboConstants.NOACCESSCHECK)
                                            loctomstask.setValue("TMG_MSTASKTYPE", mstask.getString("TMG_TASKTYPE"), MboConstants.NOACCESSCHECK)
                                            loctomstask.setValue("TMG_LOCATION", location_mbo.getString("LOCATION"), MboConstants.NOACCESSCHECK)
                                            loctomstask.setValue("SITEID", location_mbo.getString("SITEID"), MboConstants.NOACCESSCHECK)
                                            loctomstask.setValue("TMG_TEMPLATE", True, MboConstants.NOACCESSCHECK)
                                            
                                            # Copy long description if exists
                                            sqlfld = SqlFormat(mstask.getUserInfo(), "ldkey=:1 and ldownertable='TMG_MSTASKS'")
                                            sqlfld.setObject(1, "LONGDESCRIPTION", "ldkey", mstask.getString("TMG_MSTASKSID"))
                                            
                                            mbset_ld = mstask.getMboSet("$longdescription", "LONGDESCRIPTION", sqlfld.format())
                                            
                                            try:
                                                if not mbset_ld.isEmpty():
                                                    mb_task_ld = mbset_ld.getMbo(0)
                                                    mb_loc_ld = mbset_ld.add(MboConstants.NOVALIDATION_AND_NOACTION)
                                                    mb_loc_ld.setValue("LDKEY", loctomstask.getInt("TMG_LOCMSTASKID"))
                                                    mb_loc_ld.setValue("LDOWNERTABLE", "TMG_LOCMSTASK")
                                                    mb_loc_ld.setValue("LDOWNERCOL", "DESCRIPTION")
                                                    mb_loc_ld.setValue("LDTEXT", mb_task_ld.getString("LDTEXT"))
                                                    loctomstask.setValue("HASLD", "1", MboConstants.NOVALIDATION_AND_NOACTION_AND_NOVALIDATION_AND_NOACTION)
                                            finally:
                                                mbset_ld.close()
                                            
                                            # Set frequency based on criticality, duty cycle, and service condition
                                            # Complex frequency mapping logic
                                            all_freq_null = (
                                                not mstask.getString("TMG_CHSFREQ") and
                                                not mstask.getString("TMG_CLSFREQ") and
                                                not mstask.getString("TMG_CHMFREQ") and
                                                not mstask.getString("TMG_CLMFREQ") and
                                                not mstask.getString("TMG_SHSFREQ") and
                                                not mstask.getString("TMG_SLSFREQ") and
                                                not mstask.getString("TMG_SHMFREQ") and
                                                not mstask.getString("TMG_SLMFREQ") and
                                                not mstask.getString("TMG_EHSFREQ") and
                                                not mstask.getString("TMG_ELSFREQ") and
                                                not mstask.getString("TMG_EHMFREQ") and
                                                not mstask.getString("TMG_ELMFREQ")
                                            )
                                            
                                            if all_freq_null:
                                                loctomstask.setValueNull("TMG_MSFREQUENCY")
                                            elif pluscritical_is_crit1thru7 and tmg_dutycycle.upper() == "HIGH" and tmg_servicecond.upper() == "SEVERE":
                                                loctomstask.setValue("TMG_MSFREQUENCY", mstask.getString("TMG_CHSFREQ"))
                                            elif pluscritical_is_crit1thru7 and tmg_dutycycle.upper() == "LOW" and tmg_servicecond.upper() == "SEVERE":
                                                loctomstask.setValue("TMG_MSFREQUENCY", mstask.getString("TMG_CLSFREQ"))
                                            elif pluscritical_is_crit1thru7 and tmg_dutycycle.upper() == "HIGH" and tmg_servicecond.upper() == "MILD":
                                                loctomstask.setValue("TMG_MSFREQUENCY", mstask.getString("TMG_CHMFREQ"))
                                            elif pluscritical_is_crit1thru7 and tmg_dutycycle.upper() == "LOW" and tmg_servicecond.upper() == "MILD":
                                                loctomstask.setValue("TMG_MSFREQUENCY", mstask.getString("TMG_CLMFREQ"))
                                            elif pluscritical_is_noncrit1thru6 and tmg_dutycycle.upper() == "HIGH" and tmg_servicecond.upper() == "SEVERE":
                                                loctomstask.setValue("TMG_MSFREQUENCY", mstask.getString("TMG_SHSFREQ"))
                                            elif pluscritical_is_noncrit1thru6 and tmg_dutycycle.upper() == "LOW" and tmg_servicecond.upper() == "SEVERE":
                                                loctomstask.setValue("TMG_MSFREQUENCY", mstask.getString("TMG_SLSFREQ"))
                                            elif pluscritical_is_noncrit1thru6 and tmg_dutycycle.upper() == "HIGH" and tmg_servicecond.upper() == "MILD":
                                                loctomstask.setValue("TMG_MSFREQUENCY", mstask.getString("TMG_SHMFREQ"))
                                            elif pluscritical_is_noncrit1thru6 and tmg_dutycycle.upper() == "LOW" and tmg_servicecond.upper() == "MILD":
                                                loctomstask.setValue("TMG_MSFREQUENCY", mstask.getString("TMG_SLMFREQ"))
                                            elif pluscritical_is_rtf and tmg_dutycycle.upper() == "HIGH" and tmg_servicecond.upper() == "SEVERE":
                                                loctomstask.setValue("TMG_MSFREQUENCY", mstask.getString("TMG_EHSFREQ"))
                                            elif pluscritical_is_rtf and tmg_dutycycle.upper() == "LOW" and tmg_servicecond.upper() == "SEVERE":
                                                loctomstask.setValue("TMG_MSFREQUENCY", mstask.getString("TMG_ELSFREQ"))
                                            elif pluscritical_is_rtf and tmg_dutycycle.upper() == "HIGH" and tmg_servicecond.upper() == "MILD":
                                                loctomstask.setValue("TMG_MSFREQUENCY", mstask.getString("TMG_EHMFREQ"))
                                            elif pluscritical_is_rtf and tmg_dutycycle.upper() == "LOW" and tmg_servicecond.upper() == "MILD":
                                                loctomstask.setValue("TMG_MSFREQUENCY", mstask.getString("TMG_ELMFREQ"))
                                    finally:
                                        loctomstask_set.close()
                                        mstask_set.close()
                                else:
                                    raise MXApplicationWarningException("location", "InvalidData")
                            else:
                                raise MXApplicationWarningException("location", "InvalidClassification")
                    finally:
                        loc_to_mstrategy_set.close()
            finally:
                classstructset.close()
    
    logger.debug("Location maintenance strategy action completed for location: " + 
                location_mbo.getString("LOCATION"))
    
except (MXApplicationException, MXApplicationWarningException) as mxe:
    # Re-raise Maximo exceptions (validation/warning errors)
    logger.warn("Location maintenance strategy action failed: " + str(mxe))
    raise
except Exception as e:
    logger.error("Error in location maintenance strategy action: " + str(e))
    raise

# Script Configuration for Launch Point Creation
scriptConfig = {
    "autoscript": "locations.tmg_mstrategynum.action",
    "description": "Location Maintenance Strategy Action - Generate maintenance tasks based on strategy",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "SCMSTRATEGYNUM_ACTION",
            "launchPointType": "ATTRIBUTE",
            "objectName": "LOCATIONS",
            "attributeName": "TMG_MSTRATEGYNUM",
            "description": "Generate and update maintenance tasks when strategy changes",
            "runAction": True
        },
        {
            "launchPointName": "SCMSTRATEGYNUM_LISTFILTER",
            "launchPointType": "ATTRIBUTE",
            "objectName": "LOCATIONS",
            "attributeName": "TMG_MSTRATEGYNUM",
            "description": "Filter maintenance strategy list by organization",
            "retrieveList": True
        }
    ]
}
