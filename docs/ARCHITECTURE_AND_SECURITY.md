# Architecture & Security Strategy

## 1. Row-Level Security (RLS) Implementation
We implement **Dynamic RLS** using the `Employees` table to filter data based on the logged-in user.

### Roles Defintion
1. **Global Admin**: Can see all data.
2. **Regional Manager**: Can only see data for their assigned Region.

### DAX Filters
**Role: Regional Manager**
Table: `Regions`
DAX Expression: 
```dax
[RegionName] = LOOKUPVALUE(
    user_security_table[Region], 
    user_security_table[Email], 
    USERPRINCIPALNAME()
)
```
*Note: A `user_security_table` helps map Power BI emails to data regions.*

## 2. Refresh Architecture
### Approach: Hybrid Cloud
- **Source**: SQL Server (On-Premise) or Cloud SQL.
- **Gateway**: "Standard On-premises Data Gateway" installed on the SQL Server host.
- **Schedule**:
  - **Incremental Refresh**: Refresh only the last 10 days of the `Orders` fact table.
  - **Full Refresh**: Weekly (Sunday 2 AM) to restructure dimensions.

### Failure Handling
- **Power Automate Flow**: Triggered on "Data Refresh Failed" alert from Power BI Service.
- **Action**: Sends High-Priority Teams Notification to the BI Support Channel.

## 3. Self-Updating Mechanism
- **SQL Source**: The `Orders` table grows daily via the transactional system.
- **Power BI Service**: Scheduled refresh pulls new rows.
- **Time Intelligence**: `SAMEPERIODLASTYEAR` and `DATESINPERIOD` measures automatically adjust to the new "Today" without code changes.
