# Meter entries requirements on all meter-based Work Orders

- **Source URL:** https://knowledge.eptura.com/Asset/Modules/Work_Orders/Meter_entries_requirements_on_all_meter-based_Work_Orders
- **Source Type:** Official Vendor
- **Format:** HTML (extracted Markdown)
- **Retrieved:** 2026-12-23

---

To preserve the integrity of your database, meter entries are always required on all meter-based PM Work Orders.

This is independent of the option found under Settings > Module Settings/Work Orders > Workflow that allows companies to mandate log entries on ALL work orders with Assets containing Logs. This setting is still available .

This setting impacts work orders if all four of the following conditions occur :

- The work order was generated through a scheduled PM
- The PM cycle is scheduled to reset upon completion of the Work Order
- The PM is meter-based (for example: 1000 hour service, 5000 kilometers oil change, etc)
- The meter in question has not been updated within the past 7 days
If all four happen, the work order will require the user to update the meter reading, before you are allowed to complete it.

Meter option in Work Order Settings

What happens on the Work Orders ...

If completion of a PM Work Order is attempted, and it still requires a log entry, the user will see the message "Logs Needing Current Readings - Please provide entries for the following logs before completing this Work Order: Miles".

The requiring meters needs to be entered to ensure the accuracy of the next due date on your PMs . If the meter is not entered, the scheduled PMs would not properly estimate the next due date. The next due date for log-based PM cycles, are calculated using the Asset's daily utilization rate.  That countdown date starts from the meter reading the last time the service was performed.