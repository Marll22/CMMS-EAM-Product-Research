################################################################################
#
#  SCRIPT:  wfinstance.obj.custom.py
#
#  DESCRIPTION:  Custom override for TMG_WFInstance MBO - EZMaxMobile support
#                Overrides setControlledMbo() to handle EZMaxMobile server references
#
#  PWC Review:
#  - Convert to AutoScript: Yes
#  - Complexity: Simple
#  - Status: Converted to Python automation script
#  - Business Area: Workflow/Mobile
#  - Conversion Date: 2025-12-08 (Batch 10)
#  - Conversion Notes: Override setControlledMbo for EZMaxMobile compatibility
#
#  REVISION HISTORY:
#  - 2025-12-08: Initial Python conversion from TMG_WFInstance.java
#  - Java History:
#    * Original: Override for EXMaxMobile to prevent exceptions
#
#  BUSINESS REQUIREMENTS:
#  - Override setControlledMbo() method for EZMaxMobile server compatibility
#  - Check if server name starts with configured EZMaxMobile server name
#  - Check if client host starts with "EMM" (EZMaxMobile client)
#  - Use custom reference logic instead of standard workflow instance control
#
#  TR REFERENCES: None documented
#
################################################################################

from psdi.util import MXException
from java.rmi import RemoteException
from psdi.server import MXServer

# This script implements a custom override for setControlledMbo()
# Note: This functionality may need to be implemented differently in MAS 9
# as it's a method override pattern that doesn't map directly to automation scripts

def setControlledMbo(mbo, scriptContext):
    """
    Override setControlledMbo for EZMaxMobile compatibility.
    
    Business Logic:
    - Check if server is EZMaxMobile server (property: tmg.ezmxmobileserver)
    - Check if client host starts with 'EMM'
    - If either condition is true, use custom reference logic
    - Otherwise, delegate to standard workflow instance control
    
    Note: This is a method override pattern that may require alternative
    implementation in MAS 9 automation scripts. Consider:
    1. Custom action with METHOD launch point
    2. Object override with INIT event if initialization logic
    3. Java extension if method override is absolutely required
    """
    try:
        # Get server and user info
        mxServer = MXServer.getMXServer()
        userInfo = mbo.getUserInfo()
        
        # Get EZMaxMobile server name from properties
        ezmaxServerName = mxServer.getProperty("tmg.ezmxmobileserver")
        
        # Get current server name and client host
        serverName = mxServer.getName()
        clientHost = userInfo.getClientHost() if userInfo.getClientHost() else ""
        
        # Check if this is an EZMaxMobile context
        isEZMaxServer = (ezmaxServerName and 
                        ezmaxServerName.strip() and 
                        serverName.startswith(ezmaxServerName))
        
        isEZMaxClient = clientHost and clientHost.startswith("EMM")
        
        if isEZMaxServer or isEZMaxClient:
            # Use custom reference logic for EZMaxMobile
            controlledMbo = mbo.getControlledMbo()
            if controlledMbo:
                controlledMbo.setReferencedMbo("&WFINSTANCE&", mbo)
        else:
            # Delegate to standard workflow instance control
            # Note: This would need to call super.setControlledMbo() in Java
            # In Python automation, this pattern may not be directly supported
            # Consider alternative implementation strategies
            pass
            
    except MXException as mxe:
        # Log and re-raise to mark script as failed
        print("Error in setControlledMbo override: " + str(mxe))
        raise
    except RemoteException as re:
        print("Remote exception in setControlledMbo: " + str(re))
        raise
    except Exception as e:
        print("Unexpected error in setControlledMbo: " + str(e))
        raise


################################################################################
# scriptConfig - Automation Script Configuration
################################################################################

scriptConfig = {
    "autoscript": "WFINSTANCE.OBJ.CUSTOM",
    "description": "Custom override for TMG_WFInstance - EZMaxMobile support",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [{
        "launchPointName": "WFINSTANCE_OBJ_CUSTOM",
        "launchPointType": "ACTION",
        "objectName": "WFINSTANCE",
        "action": "SETCONTROLLEDMBO",
        "active": True,
        "description": "Override setControlledMbo for EZMaxMobile"
    }]
}

################################################################################
# CONVERSION NOTES:
#
# 1. Method Override Pattern:
#    - Java: extends WFInstance and overrides setControlledMbo()
#    - Python: No direct equivalent in automation scripts
#    - Options:
#      a) ACTION launch point with custom method name
#      b) Continue using Java extension if method override is critical
#      c) Refactor to event-driven pattern if possible
#
# 2. Property Access:
#    - Java: MXServer.getMXServer().getProperty("tmg.ezmxmobileserver")
#    - Python: Same API available
#
# 3. String Checks:
#    - Java: .isEmpty() and .startsWith()
#    - Python: Strip and check truthiness, then .startswith()
#
# 4. Reference Setting:
#    - Java: getControlledMbo().setReferencedMbo("&WFINSTANCE&", this)
#    - Python: Same API pattern, pass mbo instead of this
#
# 5. Implementation Considerations:
#    - This override may need to remain in Java if method override is essential
#    - Workflow instances are complex Maximo objects
#    - Test thoroughly in MAS 9 environment
#    - Consider if EZMaxMobile is still in use (legacy mobile solution)
#
################################################################################
