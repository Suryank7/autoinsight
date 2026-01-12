# AutoInsight Dashboard Specifications

## 1. Executive Overhead (Strategic View)
**Audience:** C-Suite, VPs
**Goal:** Instant health check of the business.

### Visual Layout
- **Top Ribbon (KPI Cards):**
  - Total Revenue | YoY % (with conditional formatting arrow)
  - Total Profit | Margin %
  - Total Orders | Active Customers
- **Main Chart (Trend):**
  - "Revenue vs Target Trend" (Line & Clustered Column Chart).
  - Bars: Current Revenue. Line: Target.
- **Left Panel (Breakdown):**
  - "Top 5 Products by Profit" (Bar Chart).
- **Right Panel (Map):**
  - "Global Sales Distribution" (Filled Map). Color saturation = Profit Margin.
- **Slicers:**
  - Year/Quarter (Dropdown).
  - Region (Buttons).

---

## 2. Sales & Operations (Tactical View)
**Audience:** Regional Managers, Sales Leads
**Goal:** Identify underperforming categories and operational bottlenecks.

### Visual Layout
- **Scatter Plot (Segmentation):**
  - "Customer Profitability Matrix". 
  - X-Axis: Total Revenue. Y-Axis: Profit Margin. Bubble Size: Order Count.
  - Quadrant analysis: High Volume/Low Margin vs. Low Volume/High Margin.
- **Decomposition Tree (Root Cause Analysis):**
  - Metric: Profit Margin %.
  - Explanations: Region -> Manager -> Category -> Product.
- **Matrix Table (Drill-through):**
  - Rows: Region -> Employee.
  - Values: Revenue, MoM Growth, Discount %.
  - *Interaction:* Right-click employee to drill through to "Order Details".

---

## 3. Finance & Strategy (Financial View)
**Audience:** CFO, Financial Analysts
**Goal:** Margin protection and growth tracking.

### Visual Layout
- **Waterfall Chart:**
  - "Profit Walk": Total Revenue -> Minus COGS -> Minus Discounts -> Final Profit.
- **Gauge Chart:**
  - "YTD Revenue vs Budget".
- **Heatmap (Table with Conditional Formatting):**
  - Rows: Month. Columns: Category. 
  - Values: Profit Margin %. (Red < 20%, Green > 40%).
- **Slicers:**
  - Fiscal Year.
  - Customer Segment.

## Interaction & Navigation
- **Drill-through:** From any product chart -> Drill to "Product Detail" hidden page (shows stock history, returns).
- **Bookmarks:** Toggle between "Revenue View" and "Profit View" on the Executive Dashboard.
