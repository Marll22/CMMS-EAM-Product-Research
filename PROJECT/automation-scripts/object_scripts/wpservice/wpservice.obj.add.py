# ============================================================================
# Script: wpservice.obj.add.py
# Object: WPSERVICE
# Launch Point: Object (SAVE - add only)
# 
# Description:
# Add work plan service with user tracking
#
# Converted From:
# Java Class: tmg.app.workorder.TMG_WPService.java
# Method: add(), recordUser()
#
# PWC Review:
# - Convert to AutoScript: Completed
# - Complexity: Simple
# - Status: Converted to Python automation script
# - Business Area: Work Management
#
# Launch Point Configuration:
# ---------------------------
# Launch Point Name: WPSERVICE_OBJ_ADD
# Launch Point Type: OBJECT
# Active: Yes
# 
# Object Launch Point Settings:
#   Object: WPSERVICE
#   Save - Add: Yes
#   Save - Update: No
#   Save - Delete: No
#   After Save: Yes
#
# Script Settings:
#   Script Name: WPSERVICE.OBJ.ADD
#   Language: python
#   Log Level: ERROR
#
# TR/ALM References:
# - TR Reference: TR013105 - Record user who added the service
#
# ============================================================================

from psdi.mbo import MboConstants

# Get the current MBO (WPSERVICE record)
wpservice = mbo

# Get user information
user_info = wpservice.getUserInfo()
person_id = user_info.getPersonId()

# Set the TMG_ENTERBY field with the person ID
wpservice.setValue("TMG_ENTERBY", person_id, MboConstants.NOVALIDATION)


scriptConfig = {
    "autoscript": "WPSERVICE.OBJ.ADD",
    "description": "Record user who added the work plan service (TR013105)",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "WPSERVICE_OBJ_ADD",
            "launchPointType": "OBJECT",
            "active": True,
            "description": "Set TMG_ENTERBY to current user on add",
            "objectName": "WPSERVICE",
            "save": True,
            "add": True,
            "update": False,
            "delete": False,
            "afterSave": True
        }
    ]
}
