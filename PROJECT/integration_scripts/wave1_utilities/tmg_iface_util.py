# ==============================================================================
# SCRIPT:          TMG_IFACE_UTIL
# LP:              N/A (Utility module - imported by other scripts)
# OBJECT:          N/A (Utility module)
# DESCRIPTION:     Custom integration utility module for all common methods
#                  used by other integration scripts:
#                  1) Build Maximo deep links to business records
#                  2) Validate email addresses via regex
#                  3) Create comma-delimited value lists from MboSets
#                  4) Create trust-all SSL socket factory (dev only)
#                  5) Evaluate and trim attribute values based on byte length
#                     using TMG_LIPTRIMATTR integration list control
#                  6) Export data via Publish Channels with non-persistent
#                     attribute support (single and batch modes)
#                  7) Retrieve Maximo system property values
#                  8) Get and validate email addresses for person IDs
#                  9) Trigger export to primary publish channel using
#                     TMG_LIPTRGPUBCHWHERE and TMG_VIPPRIMPUBCH controls
#
# CONVERTED FROM:  TMG_IfaceUtil.java
#                  Package: tmg.iface.util
#
# ORIGINAL HISTORY:
# CHG DATE   DEV NTID   DESCRIPTION
# --------   --------   ---------------------------------------------------------
# 20120606   X2CJCOUR   Created
# 20120629   X2CJCOUR   Updated to correct revision number
# 20150728   X2GPARAS   ALM-4224 - Interface Requirements for INC974154 Permits
#                        Scaffolding and Insulation. Added a common method for
#                        comma delimiting
# 20151016   X2SCHOUD   ALM4177: Renamed the truncToByteSize() method to
#                        evaluateTrimmingOfAttrValues(). Also changed the class
#                        type from static class to instance class to ensure
#                        thread safety.
# 20151211   X2SCHOUD   ALM4631: Redesigned createCommaDelimited() method.
# 20151216   X2SCHOUD   ALM4631: Modified the logic in createCommaDelimited()
#                        method. Added comments. Added the old truncToByteSize()
#                        method to avoid migration issues.
# 20151216   X2SCHOUD   ALM4631: Removed the old truncToByteSize() method.
# 20160418   X2SCHOUD   PPM31258: Redesigned the code for trimming the
#                        attribute values.
# 20160418   X2SCHOUD   PPM31258: Removed the old method.
# 20160418   X2SCHOUD   PPM31258: Fixed an issue in the trimming logic.
# 20160418   X2SCHOUD   PPM31258: Removed the old method.
# 20160419   X2SCHOUD   PPM31258: Changed some error statements.
# 20160419   X2SCHOUD   PPM31258: Removed the old method.
# 20160913   X2SCHOUD   PPM32117: Changed some logging statements from ERROR
#                        to DEBUG.
# 20170316   X2SCHOUD   PPM32793: Added two new common methods.
# 20170418   X2SCHOUD   PPM32793: Added a null check.
# 20170803   X2CJCOUR   PPM34131: Change iface field trimming log message
#                        from ERROR to INFO.
# 20171110   X2SCHOUD   PPM34560: Added a new method.
# 20190506   X2GPARAS   ALM 5781: Common (MIF): Modified the integration
#                        control name.
# 20200805   X2SCHOUD   PPM41226: Added a new method for validating the
#                        CoolSecurity token in an inbound HTTP request.
# 20201123   X2GPARAS   PPM41226: Added a new method for validating the
#                        CoolSecurity token in an inbound HTTP request.
# 20210209   X2GPARAS   PPM43086: Enterprise Foundations: Rework CoolSecurity
#                        to support BuyerQuest
# 20230509   X2SCHOUD   B-37516: Moved the getToken() method to
#                        TMG_CoolSecurityUtil class.
# 20230613   x2schoud   B-25862: Add a method for system property.
# 20230620   x2akatuk   B-43746: Removed SecUtilProxy reference and method
#                        which uses to validate coolsecurity with old way.
# 20230707   x2akatuk   B-43746: Added back removed logic.
# 20230714   x2schoud   B-25862: Added a method to suppress the SSL
#                        certificate.
# 20231022   x2akatuk   B-47011: Remove references to SOAP CoolSecurity
#                        services.
# 20240417   x2schoud   B-25862: Added 2 methods to get and check valid email
#                        addresses.
#
# CONVERSION HISTORY:
# CHG DATE   DEV NTID   DESCRIPTION
# --------   --------   ---------------------------------------------------------
# 20260226   SPIDERMAN  Converted from Java to Jython automation script for MAS 9
#
# PWC REVIEW: Pending
# ==============================================================================

import re
from java.math import BigInteger
from java.security import SecureRandom
from javax.net.ssl import SSLContext
from javax.net.ssl import TrustManager
from javax.net.ssl import X509TrustManager

from psdi.iface.mic import ExtSystemCache
from psdi.iface.mic import MaxExtIfaceOut
from psdi.iface.mic import MicUtil
from psdi.iface.mic import PublishChannelCache
from psdi.iface.mos import ObjectStructureCache
from psdi.iface.proc import ControlsCache
from psdi.mbo import MboConstants
from psdi.server import MXServer
from psdi.util import MXApplicationException
from psdi.util import MXSystemException
from psdi.util import MXUnknownObjectException

# Logger: use the standard Maximo integration logger (iL in Java)
logger = MicUtil.INTEGRATIONLOGGER
class_name = "tmg_iface_util"


# ==============================================================================
# build_deep_link
# Construct a Maximo URL that links directly to a business record.
#
# Parameters:
#   app_name  - Maximo application name (e.g. "WOTRACK")
#   record_id - unique ID of the record (long)
#
# Returns:
#   deep link URL string, or None if hostname not configured
# ==============================================================================
def build_deep_link(app_name, record_id):
    method_name = "build_deep_link"
    if logger.isDebugEnabled():
        logger.debug("Entering " + class_name + "." + method_name + "()")

    deep_link = None
    host = MXServer.getMXServer().getProperty("mxe.hostname")

    if host is not None and len(host) > 0:
        deep_link = ("https://" + str(host)
                     + "/maximo/ui/maximo.jsp?event=loadapp&value=" + str(app_name)
                     + "&uniqueid=" + str(record_id))

    if logger.isDebugEnabled():
        logger.debug("Leaving " + class_name + "." + method_name
                     + "() deep_link=" + str(deep_link))
    return deep_link


# ==============================================================================
# check_valid_email
# Validate whether an email address is well-formed using regex.
#
# Parameters:
#   email - email address string to validate
#
# Raises:
#   MXApplicationException if email is null/blank or does not match pattern
# ==============================================================================
def check_valid_email(email):
    method_name = "check_valid_email"
    if logger.isDebugEnabled():
        logger.debug("Entering " + class_name + "." + method_name + "()")
        logger.debug("Email: " + str(email))

    # If email is null or has blank spaces, then email is invalid
    if email is None or str(email).strip() == "":
        param = ["Email can't be null"]
        raise MXApplicationException("iface", "tmg_genericmsg", param)

    # Regular expression for a valid email address
    email_regex = r"^[A-Za-z0-9._%+\-]+@[A-Za-z0-9.\-]+\.[A-Za-z]{2,}$"
    if not re.match(email_regex, str(email)):
        param = ["Email '" + str(email) + "' is invalid"]
        raise MXApplicationException("iface", "tmg_genericmsg", param)

    if logger.isDebugEnabled():
        logger.debug("Leaving " + class_name + "." + method_name + "()")


# ==============================================================================
# create_comma_delimited
# Create a comma-delimited value list from an MboSet field. If the resulting
# string exceeds max_length, it is trimmed at the last comma boundary and
# "..." is appended.
#
# Parameters:
#   comma_mbo_set - MboSetRemote to iterate
#   field_name    - attribute name to extract from each Mbo
#   max_length    - maximum allowed character length
#
# Returns:
#   comma-delimited string (may be None if set is empty)
# ==============================================================================
def create_comma_delimited(comma_mbo_set, field_name, max_length):
    method_name = "create_comma_delimited"
    if logger.isDebugEnabled():
        logger.debug("Entering " + class_name + "." + method_name + "()")

    comma_delim_string = None

    try:
        # Go ahead only if the commaMboSet has at least one MBO
        if not comma_mbo_set.isEmpty():
            comma_mbo = comma_mbo_set.moveFirst()

            if comma_mbo is not None:
                if logger.isDebugEnabled():
                    logger.debug("Building the comma delimited value list for '"
                                 + str(comma_mbo_set.getName()) + "."
                                 + str(field_name) + "'")
                buf = ","

                # Loop through all the MBOs in the MBOSet and build the value list
                while comma_mbo is not None:
                    field_value = comma_mbo.getString(field_name)
                    if field_value is not None and len(field_value) > 0:
                        buf = buf + str(field_value) + ","
                    comma_mbo = comma_mbo_set.moveNext()

            comma_mbo_set.close()

            # Change the buffer to a String
            comma_delim_string = buf
            if logger.isDebugEnabled():
                logger.debug("Comma delimited value list for '"
                             + str(comma_mbo_set.getName()) + "."
                             + str(field_name) + "': " + str(comma_delim_string))

            # Go ahead only if the length of comma separated value list is
            # greater than the max length
            if comma_delim_string is not None and len(comma_delim_string) > 0:
                if len(comma_delim_string) > max_length:
                    if logger.isDebugEnabled():
                        logger.debug("Max length:" + str(max_length))
                        logger.debug("The length of comma delimited value list "
                                     + "is greater than max length")
                    # Calculate newMaxLength by deducting 3 characters from
                    # maxLength. newMaxLength is used in the logic below
                    # instead of maxLength to make way for 3 characters '...'.
                    new_max_length = max_length - 3
                    # Trim the value list up to newMaxLength
                    max_length_string = comma_delim_string[0:new_max_length]
                    # In the trimmed value list, calculate the position of the
                    # last comma
                    max_length_last_comma_index = max_length_string.rfind(",")

                    while True:
                        # Trim the original value list up to the last comma
                        comma_delim_string = comma_delim_string[0:max_length_last_comma_index + 1]
                        if len(comma_delim_string) <= new_max_length:
                            break

                    # Add 3 characters '...' to the value list
                    comma_delim_string = comma_delim_string + "..."
                    if logger.isDebugEnabled():
                        logger.debug("Comma delimited value list after trimming: "
                                     + str(comma_delim_string))
    finally:
        pass

    if logger.isDebugEnabled():
        logger.debug("Leaving " + class_name + "." + method_name + "()")
    return comma_delim_string


# ==============================================================================
# create_trust_all_ssl_socket_factory
# Create an SSL Socket Factory that trusts all SSL certificates. This allows
# self-signed SSL certificates to be used for HTTPS traffic. This
# functionality should only be used on developer workstations.
#
# Returns:
#   SSLSocketFactory that trusts all certs, or None on error
# ==============================================================================
def create_trust_all_ssl_socket_factory():
    method_name = "create_trust_all_ssl_socket_factory"
    if logger.isDebugEnabled():
        logger.debug("Entering " + class_name + "." + method_name + "()")

    try:
        # Create a trust manager that trusts all certificates
        # In Jython, we implement the X509TrustManager interface via a proxy
        from java.lang.reflect import Proxy, InvocationHandler
        from javax.net.ssl import X509TrustManager as X509TM

        class TrustAllHandler(InvocationHandler):
            def invoke(self, proxy, method, args):
                method_nm = method.getName()
                if method_nm == "getAcceptedIssuers":
                    return None
                # checkClientTrusted and checkServerTrusted: do nothing (trust all)
                return None

        handler = TrustAllHandler()
        trust_all_certs = [Proxy.newProxyInstance(
            X509TM.getClassLoader(),
            [X509TM],
            handler
        )]

        # Create an SSL context and initialize it with the trust manager
        ssl_context = SSLContext.getInstance("TLS")
        ssl_context.init(None, trust_all_certs, SecureRandom())

        if logger.isDebugEnabled():
            logger.debug("Leaving " + class_name + "." + method_name + "()")
        return ssl_context.getSocketFactory()

    except Exception, e:
        logger.error(class_name + "." + method_name
                     + "(): Exception creating trust-all SSL factory: " + str(e))
        return None


# ==============================================================================
# evaluate_trimming_of_attr_values
# Determine whether any fields in the message should be trimmed. Fields to
# evaluate for trimming are defined in the TMG_LIPTRIMATTR integration list
# control on the External System. The decision of whether a field should be
# trimmed is based on comparing the byte length of the field in the message
# to the LENGTH of the MAXATTRIBUTE in Maximo. If the field length in bytes
# is greater than MAXATTRIBUTE.LENGTH, then trim the field to a byte length
# of MAXATTRIBUTE.LENGTH.
#
# List control value format:
#   PO/POTERM~DESCRIPTION:3,DESCRIPTION_LONGDESCRIPTION:10
#   - PO/POTERM = object hierarchy (up to 3 levels deep)
#   - After '~' = comma-separated attribute:maxLength pairs
#   - If maxLength omitted, retrieved from attribute config cache
#
# Parameters:
#   ext_sys_name     - external system name
#   str_data         - StructureData object
#   user_info        - Maximo UserInfo object
#   loop_through_data - boolean, whether to traverse the structure data
#
# Raises:
#   MXSystemException if UnsupportedEncodingException encountered
# ==============================================================================
def evaluate_trimming_of_attr_values(ext_sys_name, str_data, user_info, loop_through_data):
    method_name = "evaluate_trimming_of_attr_values"
    if logger.isDebugEnabled():
        logger.debug("Entering " + class_name + "." + method_name + "()")

    primary_object = str_data.getPrimaryObjectName()
    str_data.getCurrentPosition()
    obj_name_from_str_data = None
    list_control_name = "TMG_LIPTRIMATTR"
    control_val = None
    control_val_array = None
    obj_name_string_from_list_ctrl = None
    obj_name_array_from_list_ctrl = None
    obj_name_from_list_ctrl = None
    obj_mbo_set = None

    try:
        if ControlsCache.getInstance().isControlExists(ext_sys_name, list_control_name):
            tmg_lchgattr_list_control = ControlsCache.getInstance().getListControl(
                ext_sys_name, list_control_name)

            # Check whether the list control cache has any values
            if tmg_lchgattr_list_control is not None and not tmg_lchgattr_list_control.isEmpty():
                # Loop through all the list control values
                for i in range(tmg_lchgattr_list_control.size()):
                    control_val = None
                    control_val_array = [None, None]
                    obj_name_string_from_list_ctrl = None
                    obj_name_array_from_list_ctrl = None
                    control_val = tmg_lchgattr_list_control.get(i)
                    obj_name_from_list_ctrl = None
                    obj_mbo_set = None
                    obj_name_from_str_data = None

                    # A list control value in MAXEXTLISTVAL table looks like:
                    # PO/POTERM~DESCRIPTION:3,DESCRIPTION_LONGDESCRIPTION:10
                    if control_val is not None and len(str(control_val)) > 0:
                        control_val_array = str(control_val).split("~")

                        # Check whether the list control String has correct config data
                        if len(control_val_array) >= 2:
                            if logger.isDebugEnabled():
                                logger.debug(class_name + "." + method_name
                                             + "(): Evaluating the trimming for "
                                             + "the list control value : "
                                             + str(control_val))
                            # Find the object whose attributes will be trimmed
                            obj_name_string_from_list_ctrl = control_val_array[0].strip()
                            obj_name_array_from_list_ctrl = obj_name_string_from_list_ctrl.split("/")

                            if logger.isDebugEnabled():
                                logger.debug(class_name + "." + method_name
                                             + "(): Length of object hierarchy "
                                             + "in the list control: "
                                             + str(len(obj_name_array_from_list_ctrl)))
                            obj_name_array_length = len(obj_name_array_from_list_ctrl)

                            if obj_name_array_length > 4:
                                logger.error(class_name + "." + method_name
                                             + "(): The trimming utility cannot "
                                             + "evaluate trimming for an object "
                                             + "structure having more than 3 "
                                             + "level deep child hierarchy")
                                continue

                            obj_name_from_list_ctrl = obj_name_array_from_list_ctrl[obj_name_array_length - 1]

                            # If object is not valid, skip to the next list control value
                            if (obj_name_from_list_ctrl is not None
                                    and len(str(obj_name_from_list_ctrl)) > 0):

                                # Check whether it is required to loop through
                                # the Structure Data
                                if loop_through_data:
                                    # If primary object is null, skip
                                    if (primary_object is None
                                            or len(str(primary_object)) == 0):
                                        logger.error(class_name + "." + method_name
                                                     + "(): Primary Object "
                                                     + "cannot be null")
                                        continue

                                    # Try to set the pointer to primary object
                                    try:
                                        obj_name_from_str_data = str_data.getName()
                                        while not str(obj_name_from_str_data).upper() == str(primary_object).upper():
                                            str_data.setParentAsCurrent()
                                            obj_name_from_str_data = str_data.getName()
                                    except:
                                        logger.error(class_name + "." + method_name
                                                     + "(): Could not find the "
                                                     + "location of primary object "
                                                     + "in the XML")
                                        continue

                                    hierarchy_level = 1

                                    # Go to appropriate Object node in the
                                    # Object Structure and do trimming
                                    if hierarchy_level < obj_name_array_length:

                                        # Validate whether the list control
                                        # Object exists in Maximo
                                        obj_mbo_set = _validate_object_from_list_ctrl(
                                            obj_name_from_list_ctrl, user_info)

                                        if obj_mbo_set is None:
                                            continue

                                        first_hierarchy = str_data.getChildrenData(
                                            obj_name_array_from_list_ctrl[hierarchy_level])

                                        # Go to first child hierarchy
                                        if first_hierarchy.size() > 0:
                                            hierarchy_level += 1

                                            for a in range(first_hierarchy.size()):
                                                str_data.setAsCurrent(first_hierarchy, a)
                                                if logger.isDebugEnabled():
                                                    logger.debug(class_name + "." + method_name
                                                                 + "(): First Hierarchy, node "
                                                                 + str(a))

                                                if hierarchy_level < obj_name_array_length:
                                                    second_hierarchy = str_data.getChildrenData(
                                                        obj_name_array_from_list_ctrl[hierarchy_level])

                                                    # Go to second child hierarchy
                                                    if second_hierarchy.size() > 0:
                                                        hierarchy_level += 1

                                                        for b in range(second_hierarchy.size()):
                                                            str_data.setAsCurrent(second_hierarchy, b)
                                                            if logger.isDebugEnabled():
                                                                logger.debug(class_name + "."
                                                                             + method_name
                                                                             + "(): Second "
                                                                             + "Hierarchy, node "
                                                                             + str(b))

                                                            if hierarchy_level < obj_name_array_length:
                                                                third_hierarchy = str_data.getChildrenData(
                                                                    obj_name_array_from_list_ctrl[hierarchy_level])

                                                                # Go to third child hierarchy
                                                                if third_hierarchy.size() > 0:
                                                                    hierarchy_level += 1

                                                                    # NOTE: Original Java uses
                                                                    # secondHierarchy.size() here
                                                                    # which appears to be a bug in
                                                                    # the original code - preserving
                                                                    # as-is for exact behavior match
                                                                    for c in range(second_hierarchy.size()):
                                                                        str_data.setAsCurrent(third_hierarchy, c)
                                                                        if logger.isDebugEnabled():
                                                                            logger.debug(class_name + "."
                                                                                         + method_name
                                                                                         + "(): Third "
                                                                                         + "Hierarchy, node "
                                                                                         + str(c))
                                                                        _validate_attributes_values(
                                                                            obj_mbo_set,
                                                                            control_val,
                                                                            control_val_array,
                                                                            str_data,
                                                                            obj_name_from_list_ctrl,
                                                                            list_control_name)

                                                                    hierarchy_level -= 1
                                                                    str_data.setParentAsCurrent()
                                                                else:
                                                                    if logger.isDebugEnabled():
                                                                        logger.debug(class_name + "."
                                                                                     + method_name
                                                                                     + "(): The Object Name '"
                                                                                     + str(obj_name_array_from_list_ctrl[hierarchy_level])
                                                                                     + "' from the List Control "
                                                                                     + "is not in XML or is not "
                                                                                     + "at the appropriate "
                                                                                     + "hierarchy level. Skipping "
                                                                                     + "to next evaluation.")
                                                                    continue
                                                            else:
                                                                _validate_attributes_values(
                                                                    obj_mbo_set,
                                                                    control_val,
                                                                    control_val_array,
                                                                    str_data,
                                                                    obj_name_from_list_ctrl,
                                                                    list_control_name)

                                                        str_data.setParentAsCurrent()
                                                        hierarchy_level -= 1
                                                    else:
                                                        if logger.isDebugEnabled():
                                                            logger.debug(class_name + "." + method_name
                                                                         + "(): The Object Name '"
                                                                         + str(obj_name_array_from_list_ctrl[hierarchy_level])
                                                                         + "' from the List Control "
                                                                         + "is not in XML or is not "
                                                                         + "at the appropriate "
                                                                         + "hierarchy level. Skipping "
                                                                         + "to next evaluation.")
                                                        continue
                                                else:
                                                    _validate_attributes_values(
                                                        obj_mbo_set,
                                                        control_val,
                                                        control_val_array,
                                                        str_data,
                                                        obj_name_from_list_ctrl,
                                                        list_control_name)

                                            str_data.setParentAsCurrent()
                                            hierarchy_level -= 1

                                        else:
                                            if logger.isDebugEnabled():
                                                logger.debug(class_name + "." + method_name
                                                             + "(): The Object Name '"
                                                             + str(obj_name_array_from_list_ctrl[hierarchy_level])
                                                             + "' from the List Control "
                                                             + "is not in XML or is not "
                                                             + "at the appropriate hierarchy "
                                                             + "level. Skipping to next "
                                                             + "evaluation.")
                                            continue
                                    else:
                                        # hierarchyLevel >= objNameArrayLength means
                                        # the object IS the primary object
                                        obj_name_from_str_data = str_data.getName()
                                        if (obj_name_from_str_data is not None
                                                and len(str(obj_name_from_str_data)) > 0):
                                            if str(obj_name_from_str_data).upper() == str(obj_name_from_list_ctrl).upper():

                                                obj_mbo_set = _validate_object_from_list_ctrl(
                                                    obj_name_from_list_ctrl, user_info)

                                                if obj_mbo_set is None:
                                                    continue

                                                _validate_attributes_values(
                                                    obj_mbo_set, control_val,
                                                    control_val_array, str_data,
                                                    obj_name_from_list_ctrl,
                                                    list_control_name)
                                            else:
                                                if logger.isDebugEnabled():
                                                    logger.debug(class_name + "." + method_name
                                                                 + "(): The Object Name '"
                                                                 + str(obj_name_from_list_ctrl)
                                                                 + "' from the List Control "
                                                                 + "is not in XML or is not "
                                                                 + "at the appropriate hierarchy "
                                                                 + "level. Skipping to next "
                                                                 + "evaluation.")
                                                continue
                                        else:
                                            logger.error(class_name + "." + method_name
                                                         + "(): Can't identify the Object "
                                                         + "Name from XML. The Object Name "
                                                         + "is returned as null")
                                            continue
                                else:
                                    # loopThroughData is False - caller already
                                    # has pointer at correct position
                                    obj_name_from_str_data = str_data.getName()
                                    if (obj_name_from_str_data is not None
                                            and len(str(obj_name_from_str_data)) > 0):
                                        if str(obj_name_from_str_data).upper() == str(obj_name_from_list_ctrl).upper():

                                            obj_mbo_set = _validate_object_from_list_ctrl(
                                                obj_name_from_list_ctrl, user_info)

                                            if obj_mbo_set is None:
                                                continue

                                            _validate_attributes_values(
                                                obj_mbo_set, control_val,
                                                control_val_array, str_data,
                                                obj_name_from_list_ctrl,
                                                list_control_name)
                                        else:
                                            if logger.isDebugEnabled():
                                                logger.debug(class_name + "." + method_name
                                                             + "(): The Object Name '"
                                                             + str(obj_name_from_list_ctrl)
                                                             + "' from the List Control "
                                                             + "is not in XML or is not "
                                                             + "at the appropriate hierarchy "
                                                             + "level. Skipping to next "
                                                             + "evaluation.")
                                            continue
                                    else:
                                        logger.error(class_name + "." + method_name
                                                     + "(): Can't identify the Object "
                                                     + "Name from XML. The Object Name "
                                                     + "is returned as null")
                                        continue
                            else:
                                logger.error(class_name + "." + method_name
                                             + "(): The list control '"
                                             + str(list_control_name)
                                             + "' has null/invalid Object Name. "
                                             + "The list control String is '"
                                             + str(control_val) + "'")
                                continue
                        else:
                            logger.error(class_name + "." + method_name
                                         + "(): The list control '"
                                         + str(list_control_name)
                                         + "' does not have correct config data. "
                                         + "The list control string is '"
                                         + str(control_val) + "'")
                            continue
                    else:
                        continue
            else:
                if logger.isDebugEnabled():
                    logger.debug(class_name + "." + method_name
                                 + "(): The List Control '"
                                 + str(list_control_name)
                                 + "' is null or empty for the external system '"
                                 + str(ext_sys_name) + "'")
        else:
            logger.error(class_name + "." + method_name
                         + "(): The List Control '"
                         + str(list_control_name)
                         + "' is not defined for the external system '"
                         + str(ext_sys_name) + "'")

    except Exception, e:
        error_msg = str(e)
        if "UnsupportedEncoding" in error_msg:
            param = ["java.io.UnsupportedEncodingException encountered"]
            raise MXSystemException("system", "mboset10", param)
        raise
    finally:
        if obj_mbo_set is not None:
            obj_mbo_set.cleanup()

    if logger.isDebugEnabled():
        logger.debug("Leaving " + class_name + "." + method_name + "()")


# ==============================================================================
# export_data
# Modified version of base exportData() method. Gives flexibility to update
# non-persistent values in the Export MboSet. Also returns a status for each
# method call.
#
# Parameters:
#   iface_name          - publish channel interface name
#   ext_sys_name        - external system name
#   where               - SQL where clause for selecting records to export
#   user_info           - Maximo UserInfo object
#   attr_name_value_map - dict of {attrName: value} for non-persistent attrs
#   batched_txns        - boolean, True to export as single batch transaction
#   max_count           - max number of records to export (0 = all)
#
# Returns:
#   True if export succeeded, False otherwise
#
# Raises:
#   MXApplicationException on validation failures
# ==============================================================================
def export_data(iface_name, ext_sys_name, where, user_info,
                attr_name_value_map, batched_txns, max_count):
    method_name = "export_data"
    if logger.isDebugEnabled():
        logger.debug("Entering " + class_name + "." + method_name + "()")

    successful_export = False
    integration_dd = ObjectStructureCache.getInstance()
    main_export_mbo_set = None
    os_app = None

    try:
        # Check whether the External System is enabled
        if not ExtSystemCache.getInstance().isExtSystemEnabled(ext_sys_name):
            params = [str(ext_sys_name)]
            raise MXApplicationException("iface", "disable_ext_system", params)

        # Check whether the Publish Channel is enabled
        max_ext_iface_out = MaxExtIfaceOut.getMaxExtIfaceOut()

        if not max_ext_iface_out.isInterfaceOutEnabled(ext_sys_name, iface_name):
            params = [str(iface_name), str(ext_sys_name)]
            raise MXApplicationException("iface", "disable_ext_iface", params)

        mos_name = PublishChannelCache.getInstance().getPublishInfo(
            iface_name).getMosName()

        object_name = integration_dd.getMosInfo(
            mos_name).getPrimaryMosDetailInfo().getObjectName()

        msi = MXServer.getMXServer().getMaximoDD().getMboSetInfo(object_name)

        # Check whether the export is being performed on a non-persistent object
        if not msi.isPersistent():
            params = [str(object_name)]
            raise MXApplicationException(
                "iface", "merge_object_not_allowed_in_export", params)

        main_export_mbo_set = MXServer.getMXServer().getMboSet(
            object_name, user_info)

        # Get the owner application
        if (main_export_mbo_set.getApp() is None
                or str(main_export_mbo_set.getApp()) == ""):
            os_app = integration_dd.getMosInfo(mos_name).getAuthApp()

        if where is not None and str(where) != "":
            main_export_mbo_set.setWhere(where)
        else:
            logger.error(class_name + "." + method_name
                         + "(): The where clause cannot be null.")
            raise MXApplicationException("iface", "UNKNOWN_IFACE_EXCEPTION")

        # Check whether the MboSet has any data to export
        if main_export_mbo_set.isEmpty():
            logger.error(class_name + "." + method_name
                         + "(): There is no data available to export in the "
                         + "Object Structure '" + str(mos_name)
                         + "'. MboSet is '" + str(main_export_mbo_set)
                         + "' and where clause is '" + str(where) + "'")
            raise MXApplicationException("iface", "UNKNOWN_IFACE_EXCEPTION")

        # If the transaction should be exported in batch, call
        # _export_data_in_batch() and return the status
        if batched_txns:
            successful_export = _export_data_in_batch(
                iface_name, ext_sys_name, attr_name_value_map,
                main_export_mbo_set, msi, object_name, os_app, max_count)
            if logger.isDebugEnabled():
                logger.debug("Leaving " + class_name + "." + method_name + "()")
            return successful_export

        # The logic below debatches all the records in the MboSet and
        # exports each record as a single transaction. It also sets the
        # attribute values in each exportMbo. Only non-persistent
        # attributes can be set.
        i = 0
        main_export_mbo = main_export_mbo_set.getMbo(i)

        while main_export_mbo is not None:
            export_mbo = None
            export_mbo_set = None
            unique_id_name = main_export_mbo.getUniqueIDName()
            unique_id_value = main_export_mbo.getUniqueIDValue()
            export_mbo_set = MXServer.getMXServer().getMboSet(
                object_name, user_info)

            try:
                # Set the owner application on the export MboSet
                if os_app is not None and str(os_app) != "":
                    export_mbo_set.setApp(os_app)

                export_mbo_set.setWhere(
                    str(unique_id_name) + " = '" + str(unique_id_value) + "'")

                if not export_mbo_set.isEmpty():
                    export_mbo = export_mbo_set.getMbo(0)
                    if (attr_name_value_map is not None
                            and len(attr_name_value_map) > 0):
                        for key in attr_name_value_map.keys():
                            if msi.getMboValueInfo(key) is not None:
                                if not msi.getMboValueInfo(key).isPersistent():
                                    export_mbo.setValue(
                                        key, attr_name_value_map[key])
                                else:
                                    logger.error(class_name + "." + method_name
                                                 + "(): The attributeName '"
                                                 + str(key)
                                                 + "' is persistent in the object '"
                                                 + str(object_name)
                                                 + "'. Only non-persistent "
                                                 + "attributes can be set.")
                                    raise MXApplicationException(
                                        "iface", "UNKNOWN_IFACE_EXCEPTION")
                            else:
                                logger.error(class_name + "." + method_name
                                             + "(): The attributeName '"
                                             + str(key)
                                             + "' does not exist in the object '"
                                             + str(object_name) + "'.")
                                raise MXApplicationException(
                                    "iface", "UNKNOWN_IFACE_EXCEPTION")
                else:
                    logger.error(class_name + "." + method_name
                                 + "(): Could not find the record in '"
                                 + str(object_name)
                                 + "' object. Unable to export the record. "
                                 + "The record identifier is: '"
                                 + str(unique_id_name) + " = "
                                 + str(unique_id_value) + "'.")

                PublishChannelCache.getInstance().getPublishChannel(
                    iface_name).publishTo(export_mbo_set, 0, max_count, ext_sys_name)
                trans = export_mbo_set.getMXTransaction()
                trans.save()
                trans.commit()
            finally:
                if export_mbo_set is not None:
                    export_mbo_set.cleanup()

            i += 1
            main_export_mbo = main_export_mbo_set.getMbo(i)

        successful_export = True
    finally:
        if main_export_mbo_set is not None:
            main_export_mbo_set.cleanup()

    if logger.isDebugEnabled():
        logger.debug("Leaving " + class_name + "." + method_name + "()")
    return successful_export


# ==============================================================================
# get_mx_system_property_value
# Retrieve a system property value from Maximo System Properties.
#
# Parameters:
#   mx_sys_prop - name of the system property
#
# Returns:
#   string value of the system property
#
# Raises:
#   MXSystemException if property does not exist or has no value
# ==============================================================================
def get_mx_system_property_value(mx_sys_prop):
    method_name = "get_mx_system_property_value"
    if logger.isDebugEnabled():
        logger.debug("Entering " + class_name + "." + method_name
                     + "() mx_sys_prop=" + str(mx_sys_prop))

    mx_sys_prop_value = MXServer.getMXServer().getProperty(mx_sys_prop)

    if mx_sys_prop_value is None or str(mx_sys_prop_value).strip() == "":
        raise MXSystemException(
            "system",
            "The System Property '" + str(mx_sys_prop)
            + "' does not exist or does not have any value.")

    if logger.isDebugEnabled():
        logger.debug("Leaving " + class_name + "." + method_name + "()")
    return mx_sys_prop_value


# ==============================================================================
# get_email_address
# Retrieve the email address for a person ID. Optionally validates the email
# for bad characters using check_valid_email().
#
# Parameters:
#   person_id      - Maximo PERSONID
#   validate_email - boolean, True to validate email format
#
# Returns:
#   email address string
#
# Raises:
#   MXApplicationException if person has no email or email is invalid
# ==============================================================================
def get_email_address(person_id, validate_email):
    method_name = "get_email_address"
    if logger.isDebugEnabled():
        logger.debug("Entering " + class_name + "." + method_name + "()")

    email_mbo_set = None
    email = None

    try:
        if person_id is not None and str(person_id).strip() != "":
            email_mbo_set = MXServer.getMXServer().getMboSet(
                "EMAIL", MXServer.getMXServer().getSystemUserInfo())
            email_mbo_set.setWhere("PERSONID='" + str(person_id) + "'")
            email_mbo_set.reset()

            if not email_mbo_set.isEmpty():
                email = email_mbo_set.getMbo(0).getString("EMAILADDRESS")
                if validate_email:
                    check_valid_email(email)
            else:
                param = ["User '" + str(person_id)
                         + "' does not have an email address in Maximo"]
                raise MXApplicationException("iface", "tmg_genericmsg", param)
        else:
            param = ["User can't be null"]
            raise MXApplicationException("iface", "tmg_genericmsg", param)
    finally:
        if email_mbo_set is not None:
            email_mbo_set.close()

    if logger.isDebugEnabled():
        logger.debug("Leaving " + class_name + "." + method_name + "()")
    return email


# ==============================================================================
# trigger_export_to_primary_pub_ch
# Trigger the export from the parent publish channel. Builds a where clause
# from the TMG_LIPTRGPUBCHWHERE list control and calls export_data() with the
# destination publish channel from TMG_VIPPRIMPUBCH value control.
#
# List control TMG_LIPTRGPUBCHWHERE format:
#   TriggerPubCh~TriggerPubCh_Key1:DestPubCh_Key1,TriggerPubCh_Key2:DestPubCh_Key2
#
# Example: TMG_PC_MXSUPPORTTRG~TMG_WONUM:WONUM,SITEID:SITEID
#   Builds: "WONUM = '<TMG_WONUM value>' and SITEID = '<SITEID value>'"
#
# Use NONE as the trigger key to pass a literal where clause fragment:
#   NONE:SITEID = 'ABC'  -->  SITEID = 'ABC' (literal)
#
# Parameters:
#   ext_sys_name  - external system name
#   source_pub_ch - the publish channel that triggered this export
#   s_data        - StructureData object with current transaction data
#   u_info        - Maximo UserInfo object
#
# Returns:
#   True if export succeeded, False otherwise
#
# Raises:
#   MXApplicationException on validation/configuration errors
# ==============================================================================
def trigger_export_to_primary_pub_ch(ext_sys_name, source_pub_ch, s_data, u_info):
    method_name = "trigger_export_to_primary_pub_ch"
    if logger.isDebugEnabled():
        logger.debug("Entering " + class_name + "." + method_name + "()")

    successful_export = False
    list_control_name = "TMG_LIPTRGPUBCHWHERE"
    value_control_name = "TMG_VIPPRIMPUBCH"
    destination_pub_ch = None
    control_val = None
    control_val_array = None
    current_pub_ch = None
    where_clause = None
    attr_name_value_map = {}

    if ControlsCache.getInstance().isControlExists(ext_sys_name, value_control_name):
        destination_pub_ch = ControlsCache.getInstance().getValueControl(
            ext_sys_name, value_control_name)

        if destination_pub_ch is not None and str(destination_pub_ch).strip() != "":
            if ControlsCache.getInstance().isControlExists(ext_sys_name, list_control_name):
                list_control = ControlsCache.getInstance().getListControl(
                    ext_sys_name, list_control_name)

                if list_control is not None and not list_control.isEmpty():
                    # Set the values in TMG_TRIGGERMBO and TMG_TRIGGERACTION
                    attr_name_value_map["TMG_TRIGGERMBO"] = s_data.getCurrentMbo().getName()
                    attr_name_value_map["TMG_TRIGGERACTION"] = s_data.getAction()

                    # Loop through all the values in the list iface control
                    # and choose the value where the Trigger Publish Channel
                    # matches with the current Publish Channel
                    for i in range(list_control.size()):
                        control_val = None
                        control_val_array = [None, None]
                        control_val = list_control.get(i)

                        if control_val is not None and str(control_val).strip() != "":
                            control_val_array = str(control_val).split("~")

                            if len(control_val_array) == 2:
                                current_pub_ch = control_val_array[0].strip()

                                if (current_pub_ch is not None
                                        and str(current_pub_ch).strip() != ""):
                                    if str(current_pub_ch) == str(source_pub_ch):
                                        where_clause = None
                                        key_pairs = control_val_array[1].strip()

                                        # Find the keys from key mappings and
                                        # do data validation
                                        if (key_pairs is not None
                                                and str(key_pairs).strip() != ""):
                                            key_pairs_list = str(key_pairs).split(",")
                                            if len(key_pairs_list) > 0:
                                                for element in key_pairs_list:
                                                    key_pair = str(element).strip()

                                                    if key_pair is not None:
                                                        keys = key_pair.split(":")
                                                        if len(keys) == 2:
                                                            if (keys[0] != "NONE"
                                                                    and not s_data.isInCurrentData(keys[0])):
                                                                logger.error(class_name + "." + method_name
                                                                             + "(): The key '"
                                                                             + str(keys[0])
                                                                             + "' does not exist "
                                                                             + "in the transaction.")
                                                                raise MXApplicationException(
                                                                    "iface", "UNKNOWN_IFACE_EXCEPTION")

                                                            # Build the where clause
                                                            if where_clause is None:
                                                                if keys[0] == "NONE":
                                                                    where_clause = keys[1]
                                                                else:
                                                                    where_clause = (
                                                                        str(keys[1]) + " = '"
                                                                        + str(s_data.getCurrentData(keys[0]))
                                                                        + "'")
                                                            else:
                                                                if keys[0] == "NONE":
                                                                    where_clause = (
                                                                        str(where_clause)
                                                                        + " and " + str(keys[1]))
                                                                else:
                                                                    where_clause = (
                                                                        str(where_clause)
                                                                        + " and " + str(keys[1])
                                                                        + " = '"
                                                                        + str(s_data.getCurrentData(keys[0]))
                                                                        + "'")
                                                        else:
                                                            logger.error(class_name + "." + method_name
                                                                         + "(): The key pair in the "
                                                                         + "iface control value '"
                                                                         + str(control_val)
                                                                         + "' should have only 2 values.")
                                                            raise MXApplicationException(
                                                                "iface", "UNKNOWN_IFACE_EXCEPTION")
                                                    else:
                                                        logger.error(class_name + "." + method_name
                                                                     + "(): The key pair in the "
                                                                     + "iface control value '"
                                                                     + str(control_val) + "' is missing.")
                                                        raise MXApplicationException(
                                                            "iface", "UNKNOWN_IFACE_EXCEPTION")
                                            else:
                                                logger.error(class_name + "." + method_name
                                                             + "(): There is no comma separated "
                                                             + "where clause in the iface control "
                                                             + "value '" + str(control_val) + "'.")
                                                raise MXApplicationException(
                                                    "iface", "UNKNOWN_IFACE_EXCEPTION")
                                        else:
                                            logger.error(class_name + "." + method_name
                                                         + "(): The where clause in the iface "
                                                         + "control value '"
                                                         + str(control_val) + "' is null.")
                                            raise MXApplicationException(
                                                "iface", "UNKNOWN_IFACE_EXCEPTION")
                                    else:
                                        if logger.isDebugEnabled():
                                            logger.debug(class_name + "." + method_name
                                                         + "(): Skipping the evaluation "
                                                         + "for the iface control value '"
                                                         + str(control_val) + "'.")
                                        continue
                                else:
                                    logger.error(class_name + "." + method_name
                                                 + "(): Current Publish Channel value "
                                                 + "in the iface control value '"
                                                 + str(control_val) + "' is null.")
                                    raise MXApplicationException(
                                        "iface", "UNKNOWN_IFACE_EXCEPTION")
                            else:
                                logger.error(class_name + "." + method_name
                                             + "(): There should be 2 values "
                                             + "(separated by '~') in the iface "
                                             + "control value '"
                                             + str(control_val) + "'.")
                                raise MXApplicationException(
                                    "iface", "UNKNOWN_IFACE_EXCEPTION")
                        else:
                            logger.error(class_name + "." + method_name
                                         + "(): The row '" + str(i)
                                         + "' of the list control '"
                                         + str(list_control_name)
                                         + "' does not have any value.")
                            raise MXApplicationException(
                                "iface", "UNKNOWN_IFACE_EXCEPTION")

                        if where_clause is not None and str(where_clause).strip() != "":
                            break
                else:
                    logger.error(class_name + "." + method_name
                                 + "(): The list control '"
                                 + str(list_control_name)
                                 + "' does not have any value.")
                    raise MXApplicationException(
                        "iface", "UNKNOWN_IFACE_EXCEPTION")
            else:
                logger.error(class_name + "." + method_name
                             + "(): The list control '="
                             + str(list_control_name)
                             + "' does not exist or is not associated "
                             + "to the External System '"
                             + str(ext_sys_name) + "'.")
                raise MXApplicationException(
                    "iface", "UNKNOWN_IFACE_EXCEPTION")
        else:
            logger.error(class_name + "." + method_name
                         + "(): The value control '"
                         + str(value_control_name)
                         + "' does not have any value.")
            raise MXApplicationException(
                "iface", "UNKNOWN_IFACE_EXCEPTION")
    else:
        logger.error(class_name + "." + method_name
                     + "(): The value control '="
                     + str(value_control_name)
                     + "' does not exist or is not associated "
                     + "to the External System '"
                     + str(ext_sys_name) + "'.")
        raise MXApplicationException(
            "iface", "UNKNOWN_IFACE_EXCEPTION")

    # If where clause is successfully built, call export_data().
    # Otherwise, create an exception.
    if where_clause is not None and str(where_clause).strip() != "":
        successful_export = export_data(
            destination_pub_ch, ext_sys_name, where_clause, u_info,
            attr_name_value_map, False, 0)
    else:
        logger.error(class_name + "." + method_name
                     + "(): The where clause is null.")
        raise MXApplicationException("iface", "UNKNOWN_IFACE_EXCEPTION")

    if logger.isDebugEnabled():
        logger.debug("Leaving " + class_name + "." + method_name + "()")
    return successful_export


# ==============================================================================
# PRIVATE HELPER: _validate_object_from_list_ctrl
# Validate whether the list control object exists in Maximo.
#
# Parameters:
#   obj_name_from_list_ctrl - object name from the list control config
#   user_info               - Maximo UserInfo object
#
# Returns:
#   MboSetRemote if object is valid, None otherwise
# ==============================================================================
def _validate_object_from_list_ctrl(obj_name_from_list_ctrl, user_info):
    method_name = "_validate_object_from_list_ctrl"
    if logger.isDebugEnabled():
        logger.debug("Entering " + class_name + "." + method_name + "()")

    mbo_set = None
    try:
        mbo_set = MXServer.getMXServer().getMboSet(
            obj_name_from_list_ctrl, user_info)
    except MXUnknownObjectException:
        logger.error(class_name + "." + method_name
                     + "(): Unable to find the Object '"
                     + str(obj_name_from_list_ctrl) + "' in Maximo")
        mbo_set = None

    if logger.isDebugEnabled():
        logger.debug("Leaving " + class_name + "." + method_name + "()")
    return mbo_set


# ==============================================================================
# PRIVATE HELPER: _validate_attributes_values
# Compare the byte-length of a field value to the defined character-length
# of the field in Maximo to determine whether the data should be trimmed.
#
# Parameters:
#   obj_mbo_set              - MboSetRemote for the target object
#   control_val              - raw list control value string
#   control_val_array        - control value split on '~'
#   str_data                 - StructureData object
#   obj_name_from_list_ctrl  - object name from list control
#   list_control_name        - name of the list control (TMG_LIPTRIMATTR)
# ==============================================================================
def _validate_attributes_values(obj_mbo_set, control_val,
                                control_val_array, str_data,
                                obj_name_from_list_ctrl, list_control_name):
    method_name = "_validate_attributes_values"
    if logger.isDebugEnabled():
        logger.debug("Entering " + class_name + "." + method_name + "()")

    attr_names_string = None
    attr_names_array = None
    attr_name_config = None
    attr_name_config_array = None
    attr_name = None
    attr_value = None
    attr_config = None
    max_length = 0
    max_length_as_string = None

    # Loop through all the object attributes which need to be trimmed
    if obj_mbo_set is not None:
        attr_names_string = control_val_array[1].strip()

        if attr_names_string is not None and len(attr_names_string) > 0:
            attr_names_array = attr_names_string.split(",")

            for element in attr_names_array:
                attr_name_config = None
                attr_name_config_array = None
                attr_name = None
                attr_value = None
                attr_config = None
                max_length = 0
                max_length_as_string = None

                attr_name_config = str(element).strip()

                if attr_name_config is not None and len(attr_name_config) > 0:
                    attr_name_config_array = attr_name_config.split(":")
                    attr_name = attr_name_config_array[0]

                    if logger.isDebugEnabled():
                        logger.debug(class_name + "." + method_name
                                     + "(): Evaluating the trimming for '"
                                     + str(obj_name_from_list_ctrl) + "."
                                     + str(attr_name) + "'")

                    if str_data.isInCurrentData(attr_name):
                        attr_value = str_data.getCurrentDataAsString(attr_name)
                        if attr_value is not None and len(str(attr_value)) > 0:
                            if len(attr_name_config_array) == 1:
                                # Find maximum length from the attribute cache
                                attr_config = obj_mbo_set.getMboSetInfo().getMboValueInfo(attr_name)

                                if attr_config is not None:
                                    max_length = attr_config.getLength()
                                    # Call the method to trim the attribute value
                                    _trim_attr_value(str_data,
                                                     obj_name_from_list_ctrl,
                                                     attr_name, attr_value,
                                                     max_length)
                                else:
                                    logger.error(class_name + "." + method_name
                                                 + "(): Unable to find the "
                                                 + "maximum length of the "
                                                 + "attribute '"
                                                 + str(attr_name)
                                                 + "' from MAXATTRIBUTECFG table")
                                    continue
                            elif len(attr_name_config_array) > 1:
                                # Check whether the max length is provided
                                # in the list control
                                max_length_as_string = attr_name_config_array[1].strip()
                                if (max_length_as_string is not None
                                        and len(max_length_as_string) > 0):
                                    try:
                                        max_length = int(max_length_as_string)

                                        if max_length == 0:
                                            logger.error(class_name + "." + method_name
                                                         + "(): Maximum length "
                                                         + "cannot be 0. The list "
                                                         + "control string is '"
                                                         + str(control_val_array)
                                                         + "'")
                                            continue
                                        # Call the method to trim the attribute value
                                        _trim_attr_value(str_data,
                                                         obj_name_from_list_ctrl,
                                                         attr_name, attr_value,
                                                         max_length)
                                    except ValueError:
                                        logger.error(class_name + "." + method_name
                                                     + "(): NumberFormatException "
                                                     + "encountered. Can't read "
                                                     + "the maximum length value "
                                                     + "from the list control '"
                                                     + str(list_control_name)
                                                     + "'. The list control "
                                                     + "string is '"
                                                     + str(control_val) + "'")
                                        continue
                                else:
                                    logger.error(class_name + "." + method_name
                                                 + "(): The list control '"
                                                 + str(list_control_name)
                                                 + "' has null max length. "
                                                 + "The list control string is '"
                                                 + str(control_val) + "'")
                                    continue
                        else:
                            if logger.isDebugEnabled():
                                logger.debug(class_name + "." + method_name
                                             + "(): The '"
                                             + str(obj_name_from_list_ctrl) + "."
                                             + str(attr_name)
                                             + "' is null or empty. No need to "
                                             + "evaluate the trimming of extra "
                                             + "characters")
                            continue
                    else:
                        logger.info(class_name + "." + method_name
                                    + "(): The attribute name '"
                                    + str(attr_name)
                                    + "' from the list control '"
                                    + str(list_control_name)
                                    + "' is not in XML. The list control "
                                    + "string is '" + str(control_val) + "'")
                        continue
                else:
                    logger.error(class_name + "." + method_name
                                 + "(): The list control '"
                                 + str(list_control_name)
                                 + "' has null attribute name in the comma "
                                 + "separated values. The list control "
                                 + "string is '" + str(control_val) + "'")
                    continue
        else:
            logger.error(class_name + "." + method_name
                         + "(): Attribute names are not there in list control '"
                         + str(list_control_name)
                         + "'. The list control string is '"
                         + str(control_val) + "'")

    if logger.isDebugEnabled():
        logger.debug("Leaving " + class_name + "." + method_name + "()")


# ==============================================================================
# PRIVATE HELPER: _trim_attr_value
# Trim a string to a specified byte length. Uses iterative division by 4
# to estimate the number of characters to remove when multi-byte characters
# cause the UTF-8 byte length to exceed the max length.
#
# Parameters:
#   str_data                 - StructureData object
#   obj_name_from_list_ctrl  - object name for logging
#   attr_name                - attribute name
#   attr_value               - current attribute value string
#   max_length               - maximum allowed byte length
# ==============================================================================
def _trim_attr_value(str_data, obj_name_from_list_ctrl, attr_name,
                     attr_value, max_length):
    method_name = "_trim_attr_value"
    if logger.isDebugEnabled():
        logger.debug("Entering " + class_name + "." + method_name + "()")

    trimmed_attr_value = None
    byte_length = len(str(attr_value).encode("utf-8"))
    attr_length = len(str(attr_value))

    if logger.isDebugEnabled():
        logger.debug(class_name + "." + method_name
                     + "(): The different length attributes of the attribute '"
                     + str(obj_name_from_list_ctrl) + "." + str(attr_name)
                     + "' before the trimming evaluation are as following: "
                     + "Max Length = " + str(max_length)
                     + ", UTF-8 Byte Length = " + str(byte_length)
                     + ", String Length = " + str(attr_length))

    divisor = BigInteger.valueOf(4)

    # Check whether the byte length exceeds the maximum length
    if byte_length > max_length:
        if logger.isDebugEnabled():
            logger.debug(class_name + "." + method_name
                         + "(): The attribute '"
                         + str(obj_name_from_list_ctrl) + "."
                         + str(attr_name) + "' needs to be trimmed")
        j = 1

        while True:
            trimmed_attr_value = None
            trim_amount = 0
            quotient = 0
            remainder = 0

            numerator = BigInteger.valueOf(byte_length - max_length)
            quo_and_rem = numerator.divideAndRemainder(divisor)

            quotient = quo_and_rem[0].intValue()
            remainder = quo_and_rem[1].intValue()

            if remainder > 0:
                trim_amount = quotient + 1
            else:
                trim_amount = quotient

            trimmed_attr_value = attr_value[0:attr_length - trim_amount]

            attr_value = trimmed_attr_value
            attr_length = len(str(attr_value))
            byte_length = len(str(attr_value).encode("utf-8"))

            if logger.isDebugEnabled():
                logger.debug(class_name + "." + method_name
                             + "(): After iteration number '" + str(j)
                             + "', UTF-8 Byte length of the attribute '"
                             + str(obj_name_from_list_ctrl) + "."
                             + str(attr_name) + "' is: " + str(byte_length))
            j += 1

            if byte_length <= max_length:
                break

        if logger.isDebugEnabled():
            logger.debug(class_name + "." + method_name
                         + "(): The different length attributes of "
                         + "the attribute '"
                         + str(obj_name_from_list_ctrl) + "."
                         + str(attr_name)
                         + "' after the trimming are as following: "
                         + "UTF-8 Byte Length = " + str(byte_length)
                         + ", String Length = " + str(attr_length))

        str_data.setCurrentData(attr_name, attr_value)

    if logger.isDebugEnabled():
        logger.debug("Leaving " + class_name + "." + method_name + "()")


# ==============================================================================
# PRIVATE HELPER: _export_data_in_batch
# Modified version of export_data() that exports transactions in batch
# (does not debatch the transactions). Sets non-persistent attribute values
# on each record in the MboSet before publishing the entire set.
#
# Parameters:
#   iface_name          - publish channel interface name
#   ext_sys_name        - external system name
#   attr_name_value_map - dict of {attrName: value} for non-persistent attrs
#   main_export_mbo_set - MboSetRemote containing records to export
#   msi                 - MboSetInfo for the target object
#   object_name         - Maximo object name
#   os_app              - owner application name (or None)
#   max_count           - max records to export (0 = all)
#
# Returns:
#   True if export succeeded
# ==============================================================================
def _export_data_in_batch(iface_name, ext_sys_name, attr_name_value_map,
                          main_export_mbo_set, msi, object_name, os_app,
                          max_count):
    method_name = "_export_data_in_batch"
    if logger.isDebugEnabled():
        logger.debug("Entering " + class_name + "." + method_name + "()")

    successful_export = False

    # Set the owner
    if os_app is not None and str(os_app) != "":
        main_export_mbo_set.setApp(os_app)

    # Set the maxCount
    if max_count == 0:
        max_count = main_export_mbo_set.count()

    # The logic below exports all the records in the MboSet in a single
    # transaction. It also sets the attribute values in each record of the
    # MboSet. Only non-persistent attributes can be set.
    i = 0
    main_export_mbo = main_export_mbo_set.getMbo(i)

    while main_export_mbo is not None:
        if i >= max_count:
            break

        if attr_name_value_map is not None and len(attr_name_value_map) > 0:
            for key in attr_name_value_map.keys():
                if msi.getMboValueInfo(key) is not None:
                    if not msi.getMboValueInfo(key).isPersistent():
                        main_export_mbo.setValue(key, attr_name_value_map[key])
                    else:
                        logger.error(class_name + "." + method_name
                                     + "(): The attributeName '" + str(key)
                                     + "' is persistent in the object '"
                                     + str(object_name)
                                     + "'. Only non-persistent attributes "
                                     + "can be set.")
                        raise MXApplicationException(
                            "iface", "UNKNOWN_IFACE_EXCEPTION")
                else:
                    logger.error(class_name + "." + method_name
                                 + "(): The attributeName '" + str(key)
                                 + "' does not exist in the object '"
                                 + str(object_name) + "'.")
                    raise MXApplicationException(
                        "iface", "UNKNOWN_IFACE_EXCEPTION")

        i += 1
        main_export_mbo = main_export_mbo_set.getMbo(i)

    PublishChannelCache.getInstance().getPublishChannel(
        iface_name).publishTo(main_export_mbo_set, 0, max_count, ext_sys_name)
    trans = main_export_mbo_set.getMXTransaction()
    trans.save()
    trans.commit()
    successful_export = True

    if logger.isDebugEnabled():
        logger.debug("Leaving " + class_name + "." + method_name + "()")
    return successful_export
