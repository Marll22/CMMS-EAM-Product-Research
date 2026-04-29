# ==============================================================================
# SCRIPT:          TMG_MXOBJECTDEPLOYER_ATTRIBUTE_USEREXIT
# LP:              N/A (Name-based integration binding)
# OBJECT:          MAXATTRIBUTECFG (Enterprise Channel UserExit)
# DESCRIPTION:     Transforms XML for object deployer attribute publish channel:
#                  1) Changes Publish to Sync in root element name
#                  2) Adds MAXOBJECTCFG parent node with OBJECTNAME and CHANGED=A
#                  3) Moves MAXATTRIBUTECFG as child of MAXOBJECTCFG
#                  4) Renames set element
#                  5) Sets action=AddChange
#
# CONVERTED FROM:  tmg.iface.util.TMG_MXObjectDeployer_AttributeUserExit
#
# ORIGINAL HISTORY:
# CHG DATE   DEV NTID   DESCRIPTION
# --------   --------   ---------------------------------------------------------
# 20221101   x2schoud   Created
# 20230111   x2cjcour   Updates to remove logic related to TMG_MODMAXOBJECTCFG.
# 20240319   x2cjcour   B-57627 - MOD: Blank object name for non-persistent
#                        attribute in exported xml.
#
# CONVERSION HISTORY:
# CHG DATE   DEV NTID   DESCRIPTION
# --------   --------   ---------------------------------------------------------
# 20260226   SPIDERMAN  Converted from Java to Jython automation script for MAS 9
#
# PWC REVIEW: Pending
# ==============================================================================

# --- Imports ---
from org.jdom import Element
from org.jdom import Namespace
from org.jdom.output import Format
from org.jdom.output import XMLOutputter

from psdi.iface.mic import MicUtil

# --- Logger and Constants ---
logger = MicUtil.INTEGRATIONLOGGER
class_name = "TMG_MXOBJECTDEPLOYER_ATTRIBUTE_USEREXIT"


# ==============================================================================
# MAIN SCRIPT EXECUTION
# ==============================================================================
# This is a UserExit outbound script (setUserValueOut equivalent).
# Implicit variables available:
#   irData    - StructureData for the outbound record (named 'data' in Java)
#   userInfo  - UserInfo object for the current user
#   extSystem - String name of the external system
# ==============================================================================

if logger.isDebugEnabled():
    logger.debug(class_name + ": Entering setUserValueOut (main execution)")

irData.breakData()

xml_outputter = XMLOutputter()
xml_outputter.setFormat(Format.getPrettyFormat())

if logger.isDebugEnabled():
    logger.debug(class_name + ": ---------MOD XML before Transformation---------")
    # Note: System.out replaced with logger output
    logger.debug(class_name + ": XML Root = " + str(irData.getRootName()))

root = irData.getRootName()
obj_attr_obj_str_name = "TMG_MODMAXOBJATTRCFG"
new_sync_node = "Sync" + obj_attr_obj_str_name
new_set_node = obj_attr_obj_str_name + "Set"
set_element = None
name_space = irData.getData().getRootElement().getNamespace()

if logger.isDebugEnabled():
    logger.debug(class_name + ": root = " + str(root))
    logger.debug(class_name + ": new_sync_node = " + new_sync_node)
    logger.debug(class_name + ": new_set_node = " + new_set_node)

if root is not None and root.equalsIgnoreCase("PublishSC_MODMAXATTRCFG"):
    object_name = irData.getCurrentData("OBJECTNAME")

    if logger.isDebugEnabled():
        logger.debug(class_name + ": OBJECTNAME = " + str(object_name))

    # Create MAXOBJECTCFG parent element
    maxobjcfg_element = Element("MAXOBJECTCFG", name_space)
    maxobjcfg_element.addContent(Element("OBJECTNAME", name_space).setText(object_name))
    maxobjcfg_element.addContent(Element("CHANGED", name_space).setText("A"))

    if logger.isDebugEnabled():
        logger.debug(class_name + ": Created MAXOBJECTCFG element with OBJECTNAME and CHANGED=A")

    # Get the set element and MAXATTRIBUTECFG child
    set_element = irData.getData().getRootElement().getChild(
        "TMG_MODMAXATTRCFGSet", irData.getData().getRootElement().getNamespace())

    if logger.isDebugEnabled():
        logger.debug(class_name + ": setElement name = " + str(set_element.getName()))

    maxattrcfg_element = set_element.getChild(
        "MAXATTRIBUTECFG", irData.getData().getRootElement().getNamespace())

    if logger.isDebugEnabled():
        logger.debug(class_name + ": maxattrcfgElement name = " + str(maxattrcfg_element.getName()))

    # Clone, remove action, reparent under MAXOBJECTCFG
    maxattrcfg_element_clone = maxattrcfg_element.clone()
    maxattrcfg_element_clone.removeAttribute("action")
    set_element.removeContent(maxattrcfg_element)
    maxobjcfg_element.addContent(maxattrcfg_element_clone)
    set_element.setContent(maxobjcfg_element)

    if logger.isDebugEnabled():
        logger.debug(class_name + ": Moved MAXATTRIBUTECFG as child of MAXOBJECTCFG")

# Rename elements and set action
set_element.setName(new_set_node)
irData.getData().getRootElement().setName(new_sync_node)
irData.breakData()
irData.setCurrentAction("AddChange")

if logger.isDebugEnabled():
    logger.debug(class_name + ": Set element renamed to " + new_set_node)
    logger.debug(class_name + ": Root element renamed to " + new_sync_node)
    logger.debug(class_name + ": Action set to AddChange")
    logger.debug(class_name + ": ---------MOD XML After Transformation---------")
    logger.debug(class_name + ": Leaving setUserValueOut (main execution)")


# ==============================================================================
# SCRIPT CONFIGURATION (Reference Only - Not Executed)
# ==============================================================================
scriptConfig = {
    "autoscript": "TMG_MXOBJECTDEPLOYER_ATTRIBUTE_USEREXIT",
    "description": "Transform XML for object deployer attribute - Publish to Sync, add MAXOBJECTCFG parent, AddChange action",
    "version": "1.0",
    "active": True,
    "logLevel": "DEBUG"
}
