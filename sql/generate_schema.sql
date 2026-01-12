-- AutoInsight Database Schema
-- Optimized for Data Analysis & Power BI
-- --------------------------------------------------------

-- 1. Regions (Dimension)
CREATE TABLE Regions (
    RegionID INT PRIMARY KEY,
    RegionName VARCHAR(50) NOT NULL,
    Country VARCHAR(50) NOT NULL
);

-- 2. Employees (Dimension)
CREATE TABLE Employees (
    EmployeeID INT PRIMARY KEY,
    FirstName VARCHAR(50),
    LastName VARCHAR(50),
    Title VARCHAR(50),
    RegionID INT,
    HireDate DATE,
    FOREIGN KEY (RegionID) REFERENCES Regions(RegionID)
);

-- 3. Customers (Dimension)
CREATE TABLE Customers (
    CustomerID INT PRIMARY KEY,
    companyName VARCHAR(100),
    ContactName VARCHAR(100),
    City VARCHAR(50),
    Country VARCHAR(50),
    Segment VARCHAR(20) -- e.g., Corporate, Consumer, Home Office
);

-- 4. Products (Dimension)
CREATE TABLE Products (
    ProductID INT PRIMARY KEY,
    ProductName VARCHAR(100),
    Category VARCHAR(50), -- e.g., Technology, Furniture, Office Supplies
    SubCategory VARCHAR(50),
    UnitCost DECIMAL(10, 2),
    UnitPrice DECIMAL(10, 2), -- List Price
    IsActive BIT DEFAULT 1
);

-- 5. Orders (Fact Header)
CREATE TABLE Orders (
    OrderID INT PRIMARY KEY,
    OrderDate DATE NOT NULL,
    CustomerID INT,
    EmployeeID INT,
    ShipDate DATE,
    ShipMode VARCHAR(20), -- e.g., Standard Class, Second Class, First Class
    FOREIGN KEY (CustomerID) REFERENCES Customers(CustomerID),
    FOREIGN KEY (EmployeeID) REFERENCES Employees(EmployeeID)
);

-- 6. OrderDetails (Fact Line Items)
CREATE TABLE OrderDetails (
    OrderDetailID INT PRIMARY KEY IDENTITY(1,1),
    OrderID INT,
    ProductID INT,
    Quantity INT,
    Discount DECIMAL(4, 2), -- e.g., 0.05 for 5%
    FOREIGN KEY (OrderID) REFERENCES Orders(OrderID),
    FOREIGN KEY (ProductID) REFERENCES Products(ProductID)
);

-- 7. DateDimension (Dimension - Essential for BI)
CREATE TABLE DateDimension (
    DateKey DATE PRIMARY KEY,
    Year INT,
    Quarter INT,
    MonthNo INT,
    MonthName VARCHAR(15),
    DayOfWeekNo INT,
    DayOfWeekName VARCHAR(15),
    IsWeekend BIT
);
