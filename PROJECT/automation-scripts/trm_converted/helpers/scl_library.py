"""
SCL Library - Python equivalents for TRM TMG_RulesManagerLibrary.js functions

This module provides Python/Jython implementations of all functions from the
Tivoli Rules Manager TMG_RulesManagerLibrary.js for use in Maximo Automation Scripts.

Location: automation-scripts/trm_converted/helpers/scl_library.py

Original Source: develop/TRM/TMG_RulesManagerLibrary.js

HISTORY:
Date        Developer       Description
2025-12-11  Conversion      Initial Python conversion from TRM JavaScript
"""

from psdi.mbo import MboConstants
from psdi.util import MXApplicationException
from psdi.server import MXServer
from java.util import Date, Calendar
from java.util.logging import Logger
import re

# Initialize module logger
logger = Logger.getLogger("autoscript.scl_library")


class SCL:
    """
    Static utility class mirroring TRM SCL functions.
    All methods are static and can be called without instantiation.
    
    Example:
        from scl_library import SCL
        result = SCL.create_relationship(mbo, "PERSON", "personid = 'WILSON'")
    """
    
    # =========================================================================
    # STRING UTILITY FUNCTIONS
    # =========================================================================
    
    @staticmethod
    def replace_all(string, target, replacement):
        """
        Replace all occurrences of target with replacement in string.
        
        JavaScript equivalent: SCL.replaceAll(string, target, replacement)
        
        Args:
            string: The source string
            target: The character(s) to be replaced
            replacement: The character(s) to use as replacement
            
        Returns:
            String with all replacements made
        """
        if string is None:
            return None
        return str(string).replace(target, replacement)
    
    @staticmethod
    def has_alpha(the_string):
        """
        Check if string contains alphabetic characters.
        
        JavaScript equivalent: SCL.HasAlpha(theString)
        
        Args:
            the_string: String to check
            
        Returns:
            Boolean - True if string contains alphabetic characters
        """
        if the_string is None:
            return False
        return bool(re.search('[A-Za-z]', str(the_string)))
    
    @staticmethod
    def validate_email_address(email_address):
        """
        Validate email address format.
        
        JavaScript equivalent: SCL.validateEmailAddress(emailAddress)
        
        Args:
            email_address: Email address to validate
            
        Returns:
            Boolean - True if valid email format
        """
        if email_address is None:
            return False
        pattern = r'^(?=.{1,64}@)[A-Za-z0-9_-]+(\.[A-Za-z0-9_-]+)*@[^-][A-Za-z0-9-]+(\.[A-Za-z0-9-]+)*(\.[A-Za-z]{2,})$'
        return bool(re.match(pattern, str(email_address)))
    
    # =========================================================================
    # RELATIONSHIP FUNCTIONS
    # =========================================================================
    
    @staticmethod
    def create_relationship(parent_mbo, child_object, query):
        """
        Create an ad-hoc relationship to another object with a custom where clause.
        
        JavaScript equivalent: SCL.CreateRelationship(parentMBO, childstring, query)
        
        Args:
            parent_mbo: The parent MBO
            child_object: String name of the child object (e.g., "PERSON", "WORKORDER")
            query: WHERE clause for the relationship
            
        Returns:
            MboSet containing the related records
        """
        rel_name = "$" + parent_mbo.getName() + "_" + child_object
        mbo_set = parent_mbo.getMboSet(rel_name, child_object, query)
        return mbo_set
    
    @staticmethod
    def create_relationship_by_given_name(parent_mbo, child_mbo, relationship_name, query):
        """
        Create a relationship with a specified name.
        
        JavaScript equivalent: SCL.CreateRelationshipByGivenName(parentMBO, childMBO, relationshipname, query)
        
        Args:
            parent_mbo: The parent MBO
            child_mbo: String name of the child object
            relationship_name: Name for the relationship
            query: WHERE clause for the relationship
            
        Returns:
            MboSet containing the related records
        """
        mbo_set = parent_mbo.getMboSet(relationship_name, child_mbo, query)
        return mbo_set
    
    @staticmethod
    def relationship(mbo, rel_name):
        """
        Get a named relationship from an MBO.
        
        Args:
            mbo: The MBO
            rel_name: Name of the existing relationship
            
        Returns:
            MboSet from the relationship
        """
        return mbo.getMboSet(rel_name)
    
    # =========================================================================
    # SECURITY / USER FUNCTIONS
    # =========================================================================
    
    @staticmethod
    def user_in_group(group, grouplist):
        """
        Check if a group is in the grouplist.
        
        JavaScript equivalent: SCL.userInGroup(group, grouplist)
        
        Args:
            group: Group name to check
            grouplist: List of groups
            
        Returns:
            Boolean - True if group is in the list
        """
        if grouplist is None:
            return False
        return group in grouplist
    
    @staticmethod
    def user_in_person_group(mbo, persongrp, username, site=None):
        """
        Check if a user is in a person group (optionally scoped by site/org).
        
        JavaScript equivalent: SCL.UserInPersonGroup(MBO, persongrp, username, site)
        
        Args:
            mbo: The calling MBO
            persongrp: Person group to check
            username: Person ID to check
            site: Optional site ID for scope
            
        Returns:
            Boolean - True if user is in the person group
        """
        if site:
            qry = "respparty = '" + username + "' and persongroup = '" + persongrp + "' and ("
            qry += "(useforsite is null and usefororg is null) or "
            qry += "(useforsite is null and usefororg = (select orgid from site where siteid = '" + site + "')) or "
            qry += "(useforsite = '" + site + "'))"
        else:
            qry = "respparty = '" + username + "' and persongroup = '" + persongrp + "'"
        
        usrgrp = SCL.create_relationship(mbo, "PERSONGROUPTEAM", qry)
        return usrgrp.count() > 0
    
    @staticmethod
    def user_in_person_grps(mbo, persongrplist, username, site=None):
        """
        Check if a user is in any of a set of person groups.
        
        JavaScript equivalent: SCL.UserInPersonGrps(MBO, persongrplist, username, site)
        
        Args:
            mbo: The calling MBO
            persongrplist: Comma-separated person groups like "'group1','group2'"
            username: Person ID to check
            site: Optional site ID for scope
            
        Returns:
            Boolean - True if user is in any of the person groups
        """
        pglist = "(" + persongrplist + ",'NotAMatch')"
        
        if site:
            qry = "respparty = '" + username + "' and persongroup in " + pglist + " and ("
            qry += "(useforsite is null and usefororg is null) or "
            qry += "(useforsite is null and usefororg = (select orgid from site where siteid = '" + site + "')) or "
            qry += "(useforsite = '" + site + "'))"
        else:
            qry = "respparty = '" + username + "' and persongroup in " + pglist
        
        usrgrp = SCL.create_relationship(mbo, "PERSONGROUPTEAM", qry)
        return usrgrp.count() > 0
    
    @staticmethod
    def user_has_sig_option(mbo, the_app, the_option, grouplist):
        """
        Check if user has a signature option granted through any of their groups.
        
        JavaScript equivalent: SCL.UserHasSigOption(MBO, theApp, theOption, grouplist)
        
        Args:
            mbo: The calling MBO
            the_app: Application name
            the_option: Signature option name
            grouplist: List of user's security groups
            
        Returns:
            Boolean - True if user has the sig option
        """
        if not grouplist:
            return False
        
        groups_str = "','".join(grouplist) if isinstance(grouplist, list) else str(grouplist)
        qry = "app = '" + the_app + "' and optionname = '" + the_option + "' and groupname in ('" + groups_str + "','NotAMatch')"
        
        app_auth_set = SCL.create_relationship(mbo, "APPLICATIONAUTH", qry)
        return app_auth_set.count() > 0
    
    @staticmethod
    def is_user_upline_to(mbo, personid, username):
        """
        Check if username is in the supervisor chain above personid.
        
        JavaScript equivalent: SCL.IsUserUplineTo(MBO, personid, username)
        
        Args:
            mbo: The calling MBO
            personid: The person to check upline from
            username: The logged in user to find in the chain
            
        Returns:
            Boolean - True if username is in personid's supervisor chain
        """
        qry = "userid in (select personid from person connect by prior supervisor = personid start with personid = '"
        qry += personid + "') and userid = '" + username + "'"
        
        upline_set = SCL.create_relationship(mbo, "MAXUSER", qry)
        return upline_set.count() > 0
    
    # =========================================================================
    # DATE/TIME FUNCTIONS
    # =========================================================================
    
    @staticmethod
    def fix_time_of_day(the_date, the_hour, the_min):
        """
        Set specific time on a date.
        
        JavaScript equivalent: SCL.FixTimeOfDay(theDate, theHour, theMin)
        
        Args:
            the_date: Date to modify
            the_hour: Hour (0-23)
            the_min: Minute (0-59)
            
        Returns:
            Date with time set
        """
        cal = Calendar.getInstance()
        cal.setTime(the_date)
        cal.set(Calendar.HOUR_OF_DAY, the_hour)
        cal.set(Calendar.MINUTE, the_min)
        cal.set(Calendar.SECOND, 0)
        cal.set(Calendar.MILLISECOND, 0)
        return cal.getTime()
    
    @staticmethod
    def get_week(d):
        """
        Get ISO Work Week number (01-53) - TMG modified (week starts Saturday).
        
        JavaScript equivalent: SCL.getWeek(d)
        
        Args:
            d: Date to convert
            
        Returns:
            String - 2-digit week number (01-53)
        """
        cal = Calendar.getInstance()
        cal.setTime(d)
        # Adjust for TMG week starting Saturday (original was Monday)
        day_of_week = cal.get(Calendar.DAY_OF_WEEK)
        # Convert to 0-6 where Saturday = 0
        adjusted_day = (day_of_week + 1) % 7
        
        # Move to Tuesday of target week
        cal.add(Calendar.DATE, -adjusted_day + 3)
        first_tuesday = cal.getTimeInMillis()
        
        # Get first Tuesday of year
        cal.set(Calendar.MONTH, 0)
        cal.set(Calendar.DAY_OF_MONTH, 1)
        if cal.get(Calendar.DAY_OF_WEEK) != Calendar.TUESDAY:
            days_until_tuesday = (Calendar.TUESDAY - cal.get(Calendar.DAY_OF_WEEK) + 7) % 7
            cal.add(Calendar.DATE, days_until_tuesday)
        
        year_first_tuesday = cal.getTimeInMillis()
        
        week_num = 1 + int((first_tuesday - year_first_tuesday) / 604800000)
        return str(week_num).zfill(2)
    
    @staticmethod
    def get_week_year(d):
        """
        Get ISO Work Week Year (4 digits) - TMG modified.
        
        JavaScript equivalent: SCL.getWeekYear(d)
        
        Args:
            d: Date to convert
            
        Returns:
            Integer - 4-digit year for the work week
        """
        cal = Calendar.getInstance()
        cal.setTime(d)
        day_of_week = cal.get(Calendar.DAY_OF_WEEK)
        adjusted_day = (day_of_week + 8) % 7
        cal.add(Calendar.DATE, -adjusted_day + 3)
        return cal.get(Calendar.YEAR)
    
    @staticmethod
    def get_work_week(d, mode):
        """
        Get TMG work week in YYWW format.
        
        JavaScript equivalent: SCL.getWorkWeek(d, mode)
        
        Args:
            d: Date to convert
            mode: "C" for string, "N" for number
            
        Returns:
            String or number in YYWW format (e.g., "2452" for 2024 week 52)
        """
        fy = SCL.get_week_year(d) % 100
        fw = SCL.get_week(d)
        fyw = str(fy).zfill(2) + fw
        
        if mode == "C":
            return fyw
        elif mode == "N":
            return int(fyw)
        else:
            return "Err"
    
    # =========================================================================
    # INVENTORY FUNCTIONS
    # =========================================================================
    
    @staticmethod
    def get_inv_matl_cond(mbo, the_site, the_store, the_item, the_bin, the_lot=None):
        """
        Get material condition from inventory balance.
        
        JavaScript equivalent: SCL.GetInvMatlCond(MBO, theSite, theStore, theItem, theBin, theLot)
        
        Args:
            mbo: The calling MBO
            the_site: Site ID
            the_store: Storeroom location
            the_item: Item number
            the_bin: Bin number
            the_lot: Optional lot number
            
        Returns:
            String - material condition value
        """
        if not the_item or not the_bin:
            return ""
        
        qry = "itemnum='" + the_item + "' and binnum='" + the_bin + "' and location='" + the_store + "' and siteid='" + the_site + "'"
        if the_lot:
            qry += " and lotnum='" + the_lot + "'"
        
        inv_bal_set = SCL.create_relationship(mbo, "INVBALANCES", qry)
        if inv_bal_set.count() > 0:
            return inv_bal_set.getMbo(0).getString("TMG_MATLCONDITION")
        return ""
    
    # =========================================================================
    # VALIDATION FUNCTIONS
    # =========================================================================
    
    @staticmethod
    def validate_person(personrec):
        """
        Validate person record meets required criteria.
        
        JavaScript equivalent: SCL.ValidatePerson(personrec)
        
        Args:
            personrec: Person MBO to validate
            
        Returns:
            String - "PASSED" if valid, error message otherwise
        """
        personid = personrec.getString("PERSONID")
        
        if personrec.isNull("DEPARTMENT") or personrec.isNull("EMPLOYEETYPE"):
            return "Department and Employee Type are required on the PERSON record " + personid
        
        status = personrec.getString("STATUS")
        emp_type = personrec.getString("EMPLOYEETYPE")
        
        if status == "ACTIVE" and emp_type and emp_type[0] == 'N':
            if personrec.isNull("TMG_COMPANY"):
                return "Company code is required for this employee type on the PERSON record " + personid
            else:
                department = personrec.getString("DEPARTMENT")
                company = personrec.getString("TMG_COMPANY")
                
                if department[:3] != "COM":
                    qry = "type = 'SUPPLIER' and tmg_status in ('ACTIVE','SUSPEND','QASUSPEND') and orgid = '" + department[:3] + "' and company = '" + company + "'"
                else:
                    qry = "type = 'SUPPLIER' and tmg_status in ('ACTIVE','SUSPEND','QASUSPEND') and company = '" + company + "'"
                
                company_set = SCL.create_relationship(personrec, "COMPANIES", qry)
                if company_set.count() == 0:
                    return "Required company code is invalid for this person record " + personid
        
        elif status == "ACTIVE" and emp_type and emp_type[0] == 'E' and not personrec.isNull("TMG_COMPANY"):
            return "Company code must be null for this employee type on the PERSON record " + personid
        
        return "PASSED"
    
    @staticmethod
    def validate_qa_term(po, poline):
        """
        Validate QA Terms on PO line.
        
        JavaScript equivalent: SCL.ValidateQATerm(PO, POLINE)
        
        Args:
            po: PO MBO
            poline: POLINE MBO
            
        Returns:
            String - "NOERROR", "UNAPPROVEDQATERM", or "NOQATERMS"
        """
        ponum = po.getString("PONUM")
        revisionnum = po.getInt("REVISIONNUM")
        siteid = po.getString("SITEID")
        itemnum = poline.getString("ITEMNUM")
        
        qry = "ponum='" + ponum + "' and revisionnum=" + str(revisionnum)
        qry += " and siteid='" + siteid + "' and plusitemnum ='" + itemnum + "'"
        qry += " and plusitemnum is not null and termid like 'QATERM%'"
        
        qa_term_set = SCL.create_relationship(po, "POTERM", qry)
        
        if qa_term_set.count() == 0:
            return "NOQATERMS"
        
        qa_term = qa_term_set.moveFirst()
        while qa_term is not None:
            term_set = qa_term.getMboSet("TERM")
            if term_set.count() > 0:
                term = term_set.getMbo(0)
                if term.getString("PLUSSTATUS") != "APPR":
                    return "UNAPPROVEDQATERM"
            qa_term = qa_term_set.moveNext()
        
        return "NOERROR"
    
    @staticmethod
    def item_is_readonly(mbo, username, grouplist, app_name):
        """
        Check if item should be readonly based on status and user permissions.
        
        JavaScript equivalent: SCL.itemisreadonly(MBO, username, grouplist, appName)
        
        Args:
            mbo: The Item/ServiceItem/ToolItem MBO
            username: Current user's person ID
            grouplist: User's security groups
            app_name: Application name
            
        Returns:
            Boolean - True if item should be readonly
        """
        is_readonly = True
        
        # Get status from item or parent
        mbo_name = mbo.getName()
        if mbo_name in ["ITEM", "SERVICEITEMS", "TOOLITEM"]:
            current_status = mbo.getString("STATUS")
        else:
            current_status = mbo.getOwner().getString("STATUS") if mbo.getOwner() else "NOSTATUS"
        
        if current_status == "EDIT":
            person_groups = "'PROENG','CENTCOMM','LPEGASENG','LPEGASMM','LPEGASSAF','LPEDIST','LPETRANS','LPESUB','LPEGEN','LPENUC','LPEIT','LPEFACIL'"
            if SCL.user_in_person_grps(mbo, person_groups, username):
                is_readonly = False
        
        if current_status in ["REQUEST", "PENDING"]:
            if SCL.user_has_sig_option(mbo, app_name, "INSERT", grouplist):
                is_readonly = False
        
        return is_readonly
    
    # =========================================================================
    # WORKORDER FUNCTIONS
    # =========================================================================
    
    @staticmethod
    def is_long_path(the_wo):
        """
        Check if workorder is long path based on worktype.
        
        JavaScript equivalent: SCL.isLongPath(theWO)
        
        Args:
            the_wo: Workorder MBO
            
        Returns:
            Boolean - True if long path
        """
        if the_wo.getBoolean("TMG_MINORMAINT"):
            return False
        
        wktyp_set = the_wo.getMboSet("TMG_LONGPATH")
        return wktyp_set.count() > 0
    
    @staticmethod
    def is_minor(the_wo):
        """
        Check if workorder is minor maintenance type.
        
        JavaScript equivalent: SCL.isMinor(theWO)
        
        Args:
            the_wo: Workorder MBO
            
        Returns:
            Boolean - True if minor
        """
        if the_wo.getBoolean("TMG_MINORMAINT"):
            return True
        
        wktyp_set = the_wo.getMboSet("TMG_MINORTYPES")
        return wktyp_set.count() > 0
    
    @staticmethod
    def is_si_permit(the_wo):
        """
        Check if workorder is a Staff/Insul permit type (non-Quick).
        
        JavaScript equivalent: SCL.isSIPermit(theWO)
        
        Args:
            the_wo: Workorder MBO
            
        Returns:
            Boolean - True if SI permit type
        """
        wktyp_set = the_wo.getMboSet("TMG_SIPERMITTYPES")
        return wktyp_set.count() > 0
    
    @staticmethod
    def wo_stat_seq(the_status):
        """
        Get TMG logical sequence number for workorder status.
        
        JavaScript equivalent: SCL.WOStatSeq(theStatus)
        
        Args:
            the_status: Workorder status string
            
        Returns:
            Integer - sequence number (0 if unknown)
        """
        status_sequence = {
            "WAPPR": 1, "WPLAN": 2, "PLANNED": 3, "PMAPPR": 4,
            "WMATL": 5, "APPR": 6, "SCHED": 7, "INPRG": 8,
            "WKCOMP": 9, "COMP": 10, "CLOSE": 11, "CAN": 12
        }
        return status_sequence.get(the_status, 0)
    
    @staticmethod
    def has_wo_been_appr(mwo):
        """
        Check if workorder has ever been approved.
        
        JavaScript equivalent: SCL.hasWObeenAPPR(mwo)
        
        Args:
            mwo: Workorder MBO
            
        Returns:
            Boolean - True if WO has been approved at any point
        """
        internal_status = mwo.getString("INTERNALSTATUS")
        if internal_status != "WAPPR":
            return True
        
        wonum = mwo.getString("WONUM")
        siteid = mwo.getString("SITEID")
        qry = "status not in (select value from synonymdomain where domainid like 'WOSTATUS' and maxvalue = 'WAPPR') "
        qry += "and wonum = '" + wonum + "' and siteid = '" + siteid + "'"
        
        appr_stat_set = SCL.create_relationship_by_given_name(mwo, "WOSTATUS", "taskwostatus", qry)
        return appr_stat_set.count() > 0
    
    # =========================================================================
    # DATABASE FUNCTIONS
    # =========================================================================
    
    @staticmethod
    def update_via_jdbc(sql):
        """
        Execute SQL statement directly via JDBC (use sparingly).
        
        JavaScript equivalent: SCL.updateviajdbc(sql)
        
        Args:
            sql: SQL statement to execute
            
        Returns:
            Integer - number of rows affected
            
        Raises:
            Exception if database update fails
        """
        try:
            mx_server = MXServer.getMXServer()
            con_key = mx_server.getSystemUserInfo().getConnectionKey()
            con = mx_server.getDBManager().getConnection(con_key)
            stmt = con.createStatement()
            
            try:
                retval = stmt.executeUpdate(sql)
                con.commit()
            finally:
                stmt.close()
                mx_server.getDBManager().freeConnection(con_key)
            
            return retval
        except Exception as e:
            logger.severe("Failed to update database: " + str(e))
            raise Exception("Failed to update database. " + str(e))
    
    # =========================================================================
    # UTILITY FUNCTIONS
    # =========================================================================
    
    @staticmethod
    def get_mins(duration):
        """
        Convert duration in HH:MM format to minutes.
        
        JavaScript equivalent: SCL.getMins(duration)
        
        Args:
            duration: Duration string in HH:MM format
            
        Returns:
            Integer - total minutes
        """
        if not duration:
            return 0
        
        dur = str(duration)
        if ":" in dur:
            parts = dur.split(":")
            hours = int(parts[0]) if parts[0] else 0
            mins = int(parts[1]) if parts[1] else 0
            return (hours * 60) + mins
        
        return 0
    
    @staticmethod
    def get_tax_code(mbo, commoditygroup, commodity):
        """
        Get tax code from commodity.
        
        JavaScript equivalent: SCL.getTaxCode(mbo, commoditygroup, commodity)
        
        Args:
            mbo: The calling MBO
            commoditygroup: Commodity group
            commodity: Commodity code
            
        Returns:
            String - tax code
            
        Raises:
            MXApplicationException if tax code not found
        """
        qry = "parent = '" + commoditygroup + "' and commodity = '" + commodity + "'"
        commodity_set = SCL.create_relationship(mbo, "COMMODITIES", qry)
        
        if commodity_set.count() > 0:
            tax_code = commodity_set.getMbo(0).getString("TMG_TAXCODE")
            if tax_code:
                return tax_code
            else:
                raise MXApplicationException("scl", "taxCodeNotFound")
        
        raise MXApplicationException("scl", "commodityNotFound")


# For backward compatibility, also expose as module-level functions
def create_relationship(parent_mbo, child_object, query):
    """Module-level wrapper for SCL.create_relationship"""
    return SCL.create_relationship(parent_mbo, child_object, query)

def user_in_person_group(mbo, persongrp, username, site=None):
    """Module-level wrapper for SCL.user_in_person_group"""
    return SCL.user_in_person_group(mbo, persongrp, username, site)

def has_alpha(the_string):
    """Module-level wrapper for SCL.has_alpha"""
    return SCL.has_alpha(the_string)

def validate_email_address(email):
    """Module-level wrapper for SCL.validate_email_address"""
    return SCL.validate_email_address(email)
