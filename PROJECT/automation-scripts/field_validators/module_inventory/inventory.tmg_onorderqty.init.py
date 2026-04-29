################################################################################
# Script: inventory.tmg_onorderqty.init.py
# Extension: IN-D02
# Author: Meenakshi Gupta, Modified by Ramya Gunda
# Date: 2008-04-01, Modified: 2023-04-04
#
# Description:
# Field validation script for INVENTORY.TMG_ONORDERQTY that calculates the total
# quantity on order for an item/storeroom combination. Sums open PR and PO
# quantities minus received quantities.
#
# Business Logic:
# - Calculates quantity on order from two sources:
#   1. PRLines: Sum orderqty for PRs with status not CAN or CLOSE
#   2. POLines: Sum (orderqty - receivedqty) for POs with status not CAN, CLOSE, or REVISD
#
# - Formula: TMG_ONORDERQTY = PR_OrderQty + (PO_OrderQty - PO_ReceivedQty)
# - Sets value on initialization for display purposes
#
# TR/PPM References:
# - IN-D02: Quantity on order calculation
#
# Dependencies:
# - MboValueAdapter (parent class)
# - TMG_PRLINE relationship (PRLines for item/storeroom)
# - TMG_POLINE relationship (POLines for item/storeroom)
# - PR table (PR status)
# - POREV table (PO status)
#
# Launch Point: SCINVONORDER_INIT
# Object: INVENTORY
# Event: INITIALIZE
################################################################################

from psdi.mbo import MboConstants

# Get the MboValue object for this field
mbo_value = mbo.getMboValue(launchpoint.getAttributeName())

################################################################################
# runInitialize - Execute when record is loaded
################################################################################
def runInitialize():
    """
    Calculates and sets the quantity on order for this inventory item/storeroom.
    Sums open PR quantities and open PO quantities (minus received).
    """
    qty_on_order = 0.0
    pr_order_qty = 0.0
    po_order_qty = 0.0
    
    inventory_mbo = mbo_value.getMbo()
    
    # Get PRLines for this item/storeroom combination
    prline_set = inventory_mbo.getMboSet("TMG_PRLINE")
    
    # Sum PR order quantities for open PRs
    for i in range(prline_set.count()):
        prline = prline_set.getMbo(i)
        
        # Get PR status
        pr_set = prline.getMboSet("PR")
        if not pr_set.isEmpty():
            pr = pr_set.getMbo(0)
            status = pr.getString("status")
            
            # Include if not cancelled or closed
            if status != "CAN" and status != "CLOSE":
                pr_order_qty += prline.getDouble("orderqty")
    
    # Get POLines for this item/storeroom combination
    poline_set = inventory_mbo.getMboSet("TMG_POLINE")
    
    # Sum PO order quantities (minus received) for open POs
    for i in range(poline_set.count()):
        poline = poline_set.getMbo(i)
        
        # Get PO status
        porev_set = poline.getMboSet("POREV")
        if not porev_set.isEmpty():
            porev = porev_set.getMbo(0)
            status = porev.getString("status")
            
            # Include if not cancelled, closed, or revised
            if status != "CAN" and status != "CLOSE" and status != "REVISD":
                order_qty = poline.getDouble("orderqty")
                received_qty = poline.getDouble("receivedqty")
                po_order_qty += (order_qty - received_qty)
    
    # Calculate total quantity on order
    qty_on_order = pr_order_qty + po_order_qty
    
    # Set the value (11L = NOACCESSCHECK | NOVALIDATION_AND_NOACTION)
    inventory_mbo.setValue("tmg_onorderqty", qty_on_order, 11)


################################################################################
# Script Configuration
################################################################################
scriptConfig = {
    "autoscript": "TMG.INVENTORY.ONORDERQTY.INIT",
    "description": "Calculate quantity on order from open PRs and POs",
    "version": "1.0.0",
    "active": True,
    "logLevel": "ERROR",
    "liveDate": "2008-04-01",
    "references": ["IN-D02"],
    "launchpoints": [
        {
            "name": "SCINVONORDER_INIT",
            "object": "INVENTORY",
            "attribute": "TMG_ONORDERQTY",
            "event": "INITIALIZE",
            "description": "Calculate on-order quantity on inventory load"
        }
    ]
}
