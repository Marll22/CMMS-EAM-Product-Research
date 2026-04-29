################################################################################
# Script:
# Object Launch Point - CAN DELETE
#
# Launch Point: FEGS.OBJ.CANDELETE
# Object: TMG_FEGS
#
# Author: Converted from Java MBO TMG_Fegs
#
# Revision:
# Date        User                        Comment
# ----------  --------------------------  ---------------------------------------
# 2025-12-09  Automation                  Converted from TMG_Fegs.java canDelete() method
#                                         ALM 3819: FEG Management functionality
#
# PWC Review:
# - Convert to AutoScript: Completed
# - Complexity: Medium
# - Status: Converted to Python automation script
# - Business Area: FEG Management
#
################################################################################
#
# DESCRIPTION:
#   Cascades delete operations to all child relationships when a FEG record
#   is deleted, ensuring referential integrity across the FEG data model.
#
# BUSINESS REQUIREMENTS (ALM 3819):
#   - Cascade deletes to all related child records:
#     * Child FEGs (TMG_CHILDFEGS)
#     * FEG locations (TMG_FEGLOCSTOFEG)
#     * Related FEGs (TMG_RELATEDFEGS)
#     * Work logs (TMG_FEGS_WORKLOG)
#     * Revision logs (TMG_FEGS_REVISIONLOG)
#   - Maintain referential integrity across FEG relationships
#
# CONVERTED FROM: tmg.plus.app.asset.TMG_Fegs.canDelete()
#   Original: Java MBO canDelete() method
#   TR: ALM 3819
#
################################################################################

from psdi.util.logging import MXLoggerFactory
from psdi.mbo import MboConstants

# Initialize logger
logger = MXLoggerFactory.getLogger("maximo.application.TMG_FEGS")
className = "fegs.obj.candelete"


def cascade_delete_children():
    # Cascade delete operations to all child relationships.
    #
    # Deletes all related records from:
    # - TMG_CHILDFEGS: Child FEG relationships
    # - TMG_FEGLOCSTOFEG: FEG-to-location associations
    # - TMG_RELATEDFEGS: Related FEG relationships
    # - TMG_FEGS_WORKLOG: Work log entries
    # - TMG_FEGS_REVISIONLOG: Revision history logs
    logger.debug(className + ": Cascading delete to child relationships")
    
    # Delete all child FEG relationships
    child_fegs = mbo.getMboSet("TMG_CHILDFEGS")
    if child_fegs is not None and not child_fegs.isEmpty():
        logger.debug(className + ": Deleting child FEG relationships")
        child_fegs.deleteAll()
    
    # Delete all FEG location associations
    feg_locations = mbo.getMboSet("TMG_FEGLOCSTOFEG")
    if feg_locations is not None and not feg_locations.isEmpty():
        logger.debug(className + ": Deleting FEG location associations")
        feg_locations.deleteAll()
    
    # Delete all related FEG relationships
    related_fegs = mbo.getMboSet("TMG_RELATEDFEGS")
    if related_fegs is not None and not related_fegs.isEmpty():
        logger.debug(className + ": Deleting related FEG relationships")
        related_fegs.deleteAll()
    
    # Delete all work log entries
    work_logs = mbo.getMboSet("TMG_FEGS_WORKLOG")
    if work_logs is not None and not work_logs.isEmpty():
        logger.debug(className + ": Deleting work log entries")
        work_logs.deleteAll()
    
    # Delete all revision log entries
    revision_logs = mbo.getMboSet("TMG_FEGS_REVISIONLOG")
    if revision_logs is not None and not revision_logs.isEmpty():
        logger.debug(className + ": Deleting revision log entries")
        revision_logs.deleteAll()


# ==========================================================================================
# MAIN EXECUTION
# ==========================================================================================

try:
    logger.debug(className + ": Validating FEG deletion")
    
    # Cascade delete to all child relationships
    cascade_delete_children()
    
    logger.debug(className + ": FEG deletion validation completed")

except Exception as e:
    logger.error(className + ": Error during FEG deletion validation", e)
    raise


# ==========================================================================================
# SCRIPT CONFIGURATION
# ==========================================================================================
scriptConfig = {
    "autoscript": "FEGS.OBJ.CANDELETE",
    "description": "TMG_FEGS canDelete event - Cascade delete to child relationships (ALM 3819)",
    "version": "1.0.0",
    "active": True,
    "logLevel": "DEBUG",
    "scriptLaunchPoints": [
        {
            "launchPointName": "FEGS_OBJ_CANDELETE",
            "launchPointType": "OBJECT",
            "active": True,
            "description": "Delete all related child records when FEG is deleted",
            "objectName": "TMG_FEGS",
            "save": True,
            "add": False,
            "update": False,
            "delete": True,
            "beforeSave": True
        }
    ]
}
