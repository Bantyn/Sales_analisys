import random
import pandas as pd
from datetime import datetime, timedelta

# Define sample values for categorical fields
sales_channels = ["Online", "Offline"]
store_locations = ["Surat", "Ahmedabad", "Vadodara"]
customer_types = ["New", "Returning"]
products = [
    ("PROD001", "Men T-Shirt", "Clothing", "ABC Textiles", 300, 550),
    ("PROD002", "Women Jeans", "Clothing", "Denim Hub", 900, 1500),
    ("PROD003", "Sneakers", "Footwear", "Shoe World", 1200, 2200),
    ("PROD004", "Handbag", "Accessories", "Fashion Mart", 700, 1300),
    ("PROD005", "Formal Shirt", "Clothing", "ABC Textiles", 650, 1200),
    ("PROD006", "Watch", "Accessories", "Time House", 2000, 3500),
]

payment_methods = ["UPI", "Card", "Cash"]
seasons = ["Normal", "Festival"]
demand_trends = ["Stable", "Increasing"]

# Generate synthetic records
records = []
start_date = datetime(2025, 1, 1)

for i in range(1000):
    txn_id = f"TXN{i+1:04d}"
    date = start_date + timedelta(days=random.randint(0, 60))
    month = date.strftime("%B")
    year = date.year
    sales_channel = random.choice(sales_channels)
    store_location = random.choice(store_locations)
    
    cust_id = f"CUST{i+1:04d}"
    cust_name = f"Customer{i+1}"
    gender = random.choice(["Male", "Female"])
    age = random.randint(20, 50)
    city = store_location
    customer_type = random.choice(customer_types)
    
    prod = random.choice(products)
    product_id, product_name, category, supplier_name, cost_price, selling_price = prod
    
    opening_stock = random.randint(50, 200)
    quantity_sold = random.randint(5, 30)
    closing_stock = opening_stock - quantity_sold
    reorder_level = random.randint(20, 50)
    
    total_sales = selling_price * quantity_sold
    total_cost = cost_price * quantity_sold
    gross_profit = total_sales - total_cost
    operating_expense = random.randint(1500, 3000)
    net_profit = gross_profit - operating_expense
    profit_margin_percent = round((net_profit / total_sales) * 100, 1)
    
    payment_method = random.choice(payment_methods)
    payment_status = "Paid"
    historical_avg_sales = random.randint(5, 25)
    season = random.choice(seasons)
    demand_trend = random.choice(demand_trends)
    forecasted_demand = random.randint(10, 40)
    stock_status = "Normal" if closing_stock > reorder_level else "Low"
    
    records.append([
        txn_id, date.strftime("%Y-%m-%d"), month, year, sales_channel, store_location,
        cust_id, cust_name, gender, age, city, customer_type,
        product_id, product_name, category, supplier_name,
        cost_price, selling_price, opening_stock, quantity_sold, closing_stock, reorder_level,
        total_sales, total_cost, gross_profit, operating_expense, net_profit, profit_margin_percent,
        payment_method, payment_status, historical_avg_sales, season, demand_trend, forecasted_demand, stock_status
    ])

# Save to CSV
df = pd.DataFrame(records, columns=[
    "transaction_id","date","month","year","sales_channel","store_location",
    "customer_id","customer_name","gender","age","city","customer_type",
    "product_id","product_name","category","supplier_name",
    "cost_price","selling_price","opening_stock","quantity_sold","closing_stock","reorder_level",
    "total_sales","total_cost","gross_profit","operating_expense","net_profit","profit_margin_percent",
    "payment_method","payment_status","historical_avg_sales","season","demand_trend","forecasted_demand","stock_status"
])

df.to_csv("sales_data.csv", index=False)
print("Generated 1000+ records successfully!")