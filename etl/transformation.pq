// Power Query (M) Transformation Logic
// Copy and paste this into the Advanced Editor in Power BI

let
    // 1. Load Raw Data (Assuming CSVs or SQL Source)
    Source_Orders = Csv.Document(File.Contents("C:\Users\lalit\Desktop\MS Elevate\Introduction to Power BI\sql\data_output\orders.csv"),[Delimiter=",", Columns=6, Encoding=1252, QuoteStyle=QuoteStyle.None]),
    PromotedHeaders_Orders = Table.PromoteHeaders(Source_Orders, [PromoteAllScalars=true]),
    
    Source_Details = Csv.Document(File.Contents("C:\Users\lalit\Desktop\MS Elevate\Introduction to Power BI\sql\data_output\order_details.csv"),[Delimiter=",", Columns=5, Encoding=1252, QuoteStyle=QuoteStyle.None]),
    PromotedHeaders_Details = Table.PromoteHeaders(Source_Details, [PromoteAllScalars=true]),

    Source_Products = Csv.Document(File.Contents("C:\Users\lalit\Desktop\MS Elevate\Introduction to Power BI\sql\data_output\products.csv"),[Delimiter=",", Columns=7, Encoding=1252, QuoteStyle=QuoteStyle.None]),
    PromotedHeaders_Products = Table.PromoteHeaders(Source_Products, [PromoteAllScalars=true]),

    // 2. Data Cleaning & Typing
    Typed_Orders = Table.TransformColumnTypes(PromotedHeaders_Orders,{{"OrderID", Int64.Type}, {"OrderDate", type date}, {"CustomerID", Int64.Type}, {"EmployeeID", Int64.Type}, {"ShipDate", type date}}),
    Typed_Details = Table.TransformColumnTypes(PromotedHeaders_Details,{{"OrderDetailID", Int64.Type}, {"OrderID", Int64.Type}, {"ProductID", Int64.Type}, {"Quantity", Int64.Type}, {"Discount", type number}}),
    Typed_Products = Table.TransformColumnTypes(PromotedHeaders_Products,{{"ProductID", Int64.Type}, {"UnitCost", type number}, {"UnitPrice", type number}}),

    // 3. Join Facts (Denormalize for Star Schema Fact Table)
    // Merge Orders + OrderDetails
    Merged_Fact = Table.NestedJoin(Typed_Details, {"OrderID"}, Typed_Orders, {"OrderID"}, "Orders", JoinKind.LeftOuter),
    Expanded_Orders = Table.ExpandTableColumn(Merged_Fact, "Orders", {"OrderDate", "CustomerID", "EmployeeID", "ShipDate", "ShipMode"}, {"OrderDate", "CustomerID", "EmployeeID", "ShipDate", "ShipMode"}),

    // Merge Product Info for Cost/Price calculations (Slowly Changing Dimensions handled here if needed)
    Merged_Products = Table.NestedJoin(Expanded_Orders, {"ProductID"}, Typed_Products, {"ProductID"}, "Products", JoinKind.LeftOuter),
    Expanded_Products = Table.ExpandTableColumn(Merged_Products, "Products", {"UnitCost", "UnitPrice", "Category"}, {"UnitCost", "UnitPrice", "Category"}),

    // 4. Calculations
    // Revenue = Quantity * UnitPrice * (1 - Discount)
    Added_Revenue = Table.AddColumn(Expanded_Products, "Revenue", each [Quantity] * [UnitPrice] * (1 - [Discount]), type number),
    
    // Total Cost = Quantity * UnitCost
    Added_Cost = Table.AddColumn(Added_Revenue, "TotalCost", each [Quantity] * [UnitCost], type number),
    
    // Profit = Revenue - TotalCost
    Added_Profit = Table.AddColumn(Added_Cost, "Profit", each [Revenue] - [TotalCost], type number),

    // 5. Final Fact Table Cleanup
    Fact_Sales = Table.SelectColumns(Added_Profit, {"OrderDetailID", "OrderID", "OrderDate", "CustomerID", "EmployeeID", "ProductID", "RegionID", "Quantity", "Discount", "Revenue", "TotalCost", "Profit", "ShipMode"})
in
    Fact_Sales
