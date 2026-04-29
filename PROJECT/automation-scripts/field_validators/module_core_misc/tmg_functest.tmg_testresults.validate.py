# TMG_FUNCTEST.TMG_TESTRESULTS VALIDATE Launch Point
# Auto-populates test report date and reported by user when test results are entered
# Converted from TMG_FldTestResults.java

from psdi.mbo import MboConstants
from psdi.server import MXServer
from java.util import Date

# Script: TMG_FldTestResults - action() method
# Purpose: Set test report date and reported by when test results are entered

# Get the current TMG_FUNCTEST MBO
functest = mbo

# Check if test results field is null
if functest.isNull("TMG_TESTRESULTS"):
    # Clear the test report date and reported by fields
    functest.setValueNull("TMG_TESTREPORTDATE", 
                          MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION)
    functest.setValueNull("TMG_TESTREPORTEDBY", 
                          MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION)
else:
    # Test results have been entered - set the report date and person
    # Get current server date
    currentDate = MXServer.getMXServer().getDate()
    
    # Get current user's person ID
    userId = functest.getUserInfo().getPersonId()
    
    # Set the test report date to current date
    functest.setValue("TMG_TESTREPORTDATE", currentDate, 
                      MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION)
    
    # Set the test reported by to current user
    functest.setValue("TMG_TESTREPORTEDBY", userId, 
                      MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION_AND_NOACTION)

scriptConfig="""{
    "autoscript": "TMG.TESTRESULTS.ACTION",
    "description": "Auto-populates test report date and user when test results are entered",
    "version": "1.0",
    "active": true,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "TMG_TESTRESULTS_ACTION",
            "launchPointType": "ATTRIBUTE",
            "active": true,
            "description": "Functional Test Results Action",
            "objectName": "TMG_FUNCTEST",
            "attributeName": "TMG_TESTRESULTS",
            "runAction": true
        }
    ]
}"""
