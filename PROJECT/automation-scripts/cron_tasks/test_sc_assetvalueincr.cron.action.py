# =============================================================================
# Script Information
# =============================================================================
# Script Name: TMG_ASSETVALUEINCR.CRON.ACTION
# Launch Point Type: CRONTASK
# Active: True
# Debug Mode: False
#
# =============================================================================
# Description:
# =============================================================================
# Calculates asset REPLACECOST based on years since INSTALLDATE.
#
# Formula:
#   REPLACECOST = PURCHASEPRICE * (1.03 ^ years_since_install)
#
# Example (PURCHASEPRICE = $100,000, INSTALLDATE = 2023-03-24):
#   2023: 0 years -> $100,000.00
#   2024: 1 year  -> $103,000.00
#   2025: 2 years -> $106,090.00
#   2026: 3 years -> $109,272.70
#
# Cron Task Parameters:
#   - SiteId:  Comma-separated site IDs (blank = all)
#   - Rate:    Annual rate as decimal (default: 0.03 = 3%)
#
# =============================================================================
# Author: SDK Conversion Tool
# Naming Convention: tmg_assetvalueincr.cron.action.py
#
# =============================================================================
# Revision History:
# =============================================================================
# Date         Author     Description
# 20260324     SDK        1.0 - Initial creation
# 20260324     SDK        1.1 - Simplified: calculate from INSTALLDATE + years
# =============================================================================

from java.util import Calendar
from psdi.mbo import MboConstants
from psdi.server import MXServer

# Constants
BATCH_SIZE = 500
DEFAULT_RATE = 0.03


def main():
    mxServer = MXServer.getMXServer()
    logger = service.getLogger()
    logger.info("TMG_ASSETVALUEINCR: Starting asset value calculation")

    userInfo = mbo.getUserInfo()
    today = mxServer.getDate()

    # Current year
    cal = Calendar.getInstance()
    cal.setTime(today)
    current_year = cal.get(Calendar.YEAR)

    # Read cron parameters
    rate = DEFAULT_RATE
    site_filter = None
    try:
        rate_param = croninstance.getParamAsString("Rate")
        if rate_param is not None and rate_param.strip() != "":
            rate = float(rate_param.strip())
    except Exception:
        pass

    try:
        site_param = croninstance.getParamAsString("SiteId")
        if site_param is not None and site_param.strip() != "":
            site_filter = site_param.strip()
    except Exception:
        pass

    logger.info("TMG_ASSETVALUEINCR: Rate=" + str(rate) + " SiteId=" + str(site_filter))

    # Build WHERE
    where = "status='ACTIVE' and purchaseprice > 0 and installdate is not null"
    if site_filter:
        sites = ",".join(["'" + s.strip() + "'" for s in site_filter.split(",")])
        where += " and siteid in (" + sites + ")"

    # Process assets
    asset_set = None
    updated = 0

    try:
        asset_set = mxServer.getMboSet("ASSET", userInfo)
        asset_set.setWhere(where)
        asset_set.reset()
        count = asset_set.count()
        logger.info("TMG_ASSETVALUEINCR: Found " + str(count) + " assets")

        i = 0
        while i < count:
            a = asset_set.getMbo(i)
            if a is None:
                i += 1
                continue

            try:
                install_date = a.getDate("INSTALLDATE")
                purchase_price = a.getDouble("PURCHASEPRICE")

                # Calculate years since install
                inst_cal = Calendar.getInstance()
                inst_cal.setTime(install_date)
                install_year = inst_cal.get(Calendar.YEAR)
                years = current_year - install_year

                if years < 0:
                    i += 1
                    continue

                # REPLACECOST = PURCHASEPRICE * (1 + rate) ^ years
                new_value = purchase_price * ((1.0 + rate) ** years)
                new_value = round(new_value, 2)

                a.setValue("REPLACECOST", new_value,
                           MboConstants.NOACCESSCHECK | MboConstants.NOVALIDATION)
                updated += 1

                if logger.isDebugEnabled():
                    logger.debug("TMG_ASSETVALUEINCR: " + a.getString("ASSETNUM")
                                 + " install=" + str(install_year)
                                 + " years=" + str(years)
                                 + " price=" + str(purchase_price)
                                 + " newValue=" + str(new_value))

            except Exception as e:
                logger.error("TMG_ASSETVALUEINCR: Error on " + a.getString("ASSETNUM") + ": " + str(e))

            if (i + 1) % BATCH_SIZE == 0:
                asset_set.save()

            i += 1

        asset_set.save()
        logger.info("TMG_ASSETVALUEINCR: Done. Updated " + str(updated) + "/" + str(count))

    except Exception as e:
        logger.error("TMG_ASSETVALUEINCR: Fatal: " + str(e))
        raise
    finally:
        if asset_set is not None:
            asset_set.close()


# ---------------------------------------------------------------------------
# Main entry point - called by Maximo Cron Task framework
# ---------------------------------------------------------------------------
main()


# =============================================================================
# SCRIPT CONFIGURATION
# =============================================================================
scriptConfig = {
    "autoscript": "TMG_ASSETVALUEINCR.CRON.ACTION",
    "description": "Annual asset value increment - compounds REPLACECOST by 3% annually",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "scriptLaunchPoints": [
        {
            "launchPointName": "TMG_ASSETVALUEINCR",
            "launchPointType": "CRONTASK",
            "crontaskName": "TMG_ASSETVALUEINCR",
            "description": "Annual 3% asset value increment based on original purchase price",
            "active": True
        }
    ]
}
