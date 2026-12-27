# Universal BMS — industry coverage and implementation boundary

This release adds an organization-level **Industry / Sector** profile. The Super Admin can select a sector when creating an organization. The selection is stored on the organization record and existing databases are upgraded additively (default: `general`).

Supported sector profiles:

- General business
- Retail and trading
- Wholesale and distribution
- Manufacturing
- Professional services
- Construction
- Hospitality (hotel, restaurant and tourism)
- Healthcare
- Education
- Agriculture
- Transport and logistics
- NGO and non-profit
- Other

## Shared modules currently present in this codebase

- Organization accounts and tenant-scoped users
- Product/stock records
- Sales and purchase records
- Expenses, samples and losses
- Customer/supplier balances derived from credit sales and purchases
- Decimal-safe monetary shadow columns and weighted-average purchase costing
- Staff accounts with the existing limited role model
- Platform organization account administration and tenant privacy boundary
- SQLite local mode and PostgreSQL production mode

## Important: sector profile is not a claim that every industry module is complete

Selecting a sector does not automatically add a complete clinic, school, hotel, construction, fleet, farm, manufacturing, or NGO workflow. Those require sector-specific records, validations, approvals, reports and tests. This release remains a general trading/business-management foundation. Do not use it as a complete clinical record system, statutory accounting package, payroll system, manufacturing execution system, or regulated-industry platform without implementing and independently validating the corresponding modules.

## Recommended sector-specific modules for future releases

| Sector | Additional workflows required |
|---|---|
| Retail / wholesale | POS, barcode, price lists, multi-branch stock, returns |
| Manufacturing | Bill of materials, production orders, work centres, material consumption, WIP costing |
| Construction | Projects, BOQ, contracts, job costing, progress billing, retention |
| Hospitality | Reservations, rooms/tables, guest folios, service charges, housekeeping |
| Healthcare | Appointments, clinical records, prescriptions, consent, strict health-data access controls |
| Education | Students, admissions, classes, attendance, fees, grading |
| Agriculture | Farms/plots, crop cycles, input use, harvest, livestock, traceability |
| Transport / logistics | Fleet, drivers, trips, fuel, maintenance, shipment tracking |
| Professional services | Projects, timesheets, billable hours, retainers, client billing |
| NGO / non-profit | Grants, restricted funds, donor reporting, project budgets, audit trails |

## Safe deployment rule

Back up the existing database before upgrading. Keep the same persistent database and `SECRET_KEY` across redeployments. Set `ADMIN_EMAIL` and `ADMIN_PASSWORD` in the hosting provider's secret/environment settings; do not commit plaintext credentials into the ZIP or Git repository. The initial Super Admin password must contain at least 16 characters, including lowercase, uppercase, a digit and a symbol. Rotate any password that has been shared in chat before production use.
