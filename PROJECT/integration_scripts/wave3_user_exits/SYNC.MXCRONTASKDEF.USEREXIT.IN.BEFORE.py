# ==============================================================================
# SCRIPT:          TMG_MOD_CRONTASKDEF_USEREXIT
# LP:              N/A (Name-based integration binding)
# OBJECT:          CRONTASKDEF (Enterprise Channel UserExit)
# DESCRIPTION:     Duplicates the CRONTASKDEF node in the xml and appends
#                  that as a sibling to the existing xml. Used for MOD
#                  (Maximo Object Deployer) cron task definition migration.
#
# CONVERTED FROM:  tmg.iface.app.crontaskdef.TMG_MOD_CronTaskDefUserExit
#
# ORIGINAL HISTORY:
# CHG DATE   DEV NTID   DESCRIPTION
# --------   --------   ---------------------------------------------------------
# 20240405   X2GPARAS   B-47697 - MOD: Exclude Cron Task Parameters when migrating
#
# CONVERSION HISTORY:
# CHG DATE   DEV NTID   DESCRIPTION
# --------   --------   ---------------------------------------------------------
# 20260226   SPIDERMAN  Converted from Java to Jython automation script for MAS 9
#
# PWC REVIEW: Pending
# ==============================================================================

# --- Imports ---
from psdi.iface.mic import MicUtil
from org.jdom import Element
from org.jdom import Namespace
from org.jdom.output import Format
from org.jdom.output import XMLOutputter

# --- Logger and Constants ---
logger = MicUtil.INTEGRATIONLOGGER
class_name = "TMG_MOD_CRONTASKDEF_USEREXIT"


# ==============================================================================
# MAIN SCRIPT EXECUTION
# ==============================================================================
# This is a UserExit inbound script (setUserValueIn equivalent).
# Implicit variables available in Enterprise Channel User Exit scripts:
#   irData    - StructureData for the inbound record
#   userInfo  - UserInfo object for the current user
#   extSystem - String name of the external system
# ==============================================================================

if logger.isDebugEnabled():
    logger.debug(class_name + ": Entering setUserValueIn (main execution)")

try:
    irData.breakData()
    if logger.isDebugEnabled():
        logger.debug(class_name + ": irData.breakData() completed")

    # Log XML before transformation
    if logger.isDebugEnabled():
        xml_outputter = XMLOutputter()
        xml_outputter.setFormat(Format.getPrettyFormat())
        logger.debug(class_name + ": ---------MOD XML before Transformation---------")
        # Note: In Jython we log the XML string rather than output to System.out
        from java.io import StringWriter
        sw_before = StringWriter()
        xml_outputter.output(irData.getData(), sw_before)
        logger.debug(class_name + ": XML Before:\n" + sw_before.toString())

    root = irData.getRootName()
    if logger.isDebugEnabled():
        logger.debug(class_name + ": Root name = '" + str(root) + "'")

    if root is not None:
        name_space = irData.getData().getRootElement().getNamespace()
        if logger.isDebugEnabled():
            logger.debug(class_name + ": Namespace = '" + str(name_space) + "'")

        set_element = irData.getData().getRootElement().getChild("TMG_MODCRONTASKDEFSet", name_space)
        if logger.isDebugEnabled():
            logger.debug(class_name + ": TMG_MODCRONTASKDEFSet element found = " + str(set_element is not None))

        if set_element is not None:
            cron_task_def_element = set_element.getChild("CRONTASKDEF", name_space)
            if logger.isDebugEnabled():
                logger.debug(class_name + ": CRONTASKDEF element found = " + str(cron_task_def_element is not None))

            if cron_task_def_element is not None:
                cron_task_def_element_clone = cron_task_def_element.clone()
                if logger.isDebugEnabled():
                    logger.debug(class_name + ": CRONTASKDEF element cloned successfully")

                # Add the new element as a sibling to the original element
                parent = cron_task_def_element.getParentElement()
                index = parent.indexOf(cron_task_def_element)
                parent.addContent(index + 1, cron_task_def_element_clone)
                if logger.isDebugEnabled():
                    logger.debug(class_name + ": Cloned CRONTASKDEF inserted at index " + str(index + 1))
            else:
                if logger.isDebugEnabled():
                    logger.debug(class_name + ": CRONTASKDEF child element not found in TMG_MODCRONTASKDEFSet")
        else:
            if logger.isDebugEnabled():
                logger.debug(class_name + ": TMG_MODCRONTASKDEFSet element not found under root")
    else:
        if logger.isDebugEnabled():
            logger.debug(class_name + ": Root name is null - skipping XML manipulation")

    # Log XML after transformation
    if logger.isDebugEnabled():
        xml_outputter_after = XMLOutputter()
        xml_outputter_after.setFormat(Format.getPrettyFormat())
        logger.debug(class_name + ": ---------MOD XML After Transformation---------")
        sw_after = StringWriter()
        xml_outputter_after.output(irData.getData(), sw_after)
        logger.debug(class_name + ": XML After:\n" + sw_after.toString())

except Exception, e:
    logger.error(class_name + ": Error in setUserValueIn: " + str(e))
    raise

if logger.isDebugEnabled():
    logger.debug(class_name + ": Leaving setUserValueIn (main execution)")


# ==============================================================================
# SCRIPT CONFIGURATION (Reference Only - Not Executed)
# ==============================================================================
scriptConfig = {
    "autoscript": "TMG_MOD_CRONTASKDEF_USEREXIT",
    "description": "Duplicates the CRONTASKDEF node in the XML and appends as sibling for MOD migration",
    "version": "1.0",
    "active": True,
    "logLevel": "DEBUG"
}
