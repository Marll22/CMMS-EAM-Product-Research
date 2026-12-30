# TMA Systems (WebTMA 7) — Implementation & Setup Guide

## 1. Implementation Phases
1. **Organization, Facility & Repair Center Setup:** Configure Repair Centers, Facilities, Buildings, Floors, Areas/Rooms, Shops/Trades, and Account/Chargeback codes.
2. **Security & API Role Provisioning:** Configure user records, functional roles, and for integrations assign Platform API roles via **Admin -> User Management -> Records -> API Roles Tab -> Edit -> Add Role** (requires Integration Suite license).
3. **Master Data Migration:** Import Locations, Equipment/Assets, Parts/Warehouses, Vendors, Technicians, and PM Schedules.
4. **API & Enterprise Integration:** Review tenant Swagger docs at `https://[yourclientname].webtma.com/platformapi/swagger/index.html` (note: API field codes may differ from UI default langstrings), and connect ERP/HR/BAS/GIS systems.
5. **Training, Mobile Deployment & Go-Live:** Train shop supervisors, technicians (mobileTMA GO), and requesters; execute campus/hospital cutover.

## Verified Sources
- https://knowledgebase.tmasystems.net/hc/en-us/articles/11376691053581-Platform-API-Authorization-and-Authentication
- https://www.tmasystems.com/products/webtma/services/implementation