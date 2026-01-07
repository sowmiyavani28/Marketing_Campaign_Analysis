CREATE TABLE IF NOT EXISTS customers (
    ID INTEGER PRIMARY KEY,
    Age INTEGER,
    Income REAL,
    Education TEXT,
    Marital_Status TEXT,
    Country TEXT,
    Children INTEGER,
    Recency INTEGER,

    Total_Spend REAL,
    Total_Purchases INTEGER,

    NumWebPurchases INTEGER,
    NumCatalogPurchases INTEGER,
    NumStorePurchases INTEGER,
    NumWebVisitsMonth INTEGER,

    Response INTEGER,

    High_Income INTEGER,
    Young_Customer INTEGER,
    Campaign_Responder INTEGER,
    High_Web_Engagement INTEGER,
    Family_Customer INTEGER,
    High_Spender INTEGER,
    Ideal_Target_Customer INTEGER
);
