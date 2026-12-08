
import pandas as pd
import os

# Step 1: Define file paths
input_file = "dataset/raw_sales_data.csv"
output_folder = "output"

os.makedirs(output_folder, exist_ok=True)

# Step 2: Read the dataset
df = pd.read_csv(input_file)

print("Original Dataset:")
print(df)

# Step 3: Remove extra spaces from text
for column in df.select_dtypes(include="object").columns:
    df[column] = df[column].str.strip()

# Step 4: Remove duplicate records
original_rows = len(df)
df = df.drop_duplicates()
duplicates_removed = original_rows - len(df)

# Step 5: Handle missing values
df["Customer"] = df["Customer"].fillna("Unknown")

df["Quantity"] = pd.to_numeric(
    df["Quantity"], errors="coerce"
)
df["Price"] = pd.to_numeric(
    df["Price"], errors="coerce"
)

df["Quantity"] = df["Quantity"].fillna(
    df["Quantity"].median()
)

df["Price"] = df["Price"].fillna(
    df["Price"].median()
)

# Step 6: Standardize city names
df["City"] = df["City"].str.title()

# Step 7: Convert order dates
df["Order_Date"] = pd.to_datetime(
    df["Order_Date"], errors="coerce"
)

# Step 8: Save cleaned dataset
output_file = os.path.join(
    output_folder, "cleaned_sales_data.csv"
)

df.to_csv(output_file, index=False)

# Step 9: Display cleaning report
print("\nDATA CLEANING COMPLETED!")
print("Original Rows:", original_rows)
print("Duplicates Removed:", duplicates_removed)
print("Final Rows:", len(df))
print("Missing Values Remaining:", df.isnull().sum().sum())

print("\nCleaned Dataset:")
print(df)

print("\nCleaned file saved at:", output_file)

# Step 10: Automated Sales Analysis

df["Total_Sales"] = df["Quantity"] * df["Price"]

total_sales = df["Total_Sales"].sum()
total_orders = len(df)
total_quantity = df["Quantity"].sum()

print("\n===== SALES SUMMARY =====")

print("Total Sales:", total_sales)
print("Total Orders:", total_orders)
print("Total Quantity Sold:", total_quantity)

# Sales by City
city_sales = df.groupby("City")["Total_Sales"].sum()

print("\nSales by City:")
print(city_sales)

# Sales by Product
product_sales = df.groupby("Product")["Total_Sales"].sum()

print("\nSales by Product:")
print(product_sales)

# Save analysis report
with open("output/sales_report.txt", "w") as file:
    file.write("SALES ANALYSIS REPORT\n")
    file.write("=====================\n")
    file.write(f"Total Sales: {total_sales}\n")
    file.write(f"Total Orders: {total_orders}\n")
    file.write(f"Total Quantity Sold: {total_quantity}\n")

    file.write("\nSales by City:\n")
    file.write(city_sales.to_string())

    file.write("\n\nSales by Product:\n")
    file.write(product_sales.to_string())

print("\nSales report generated successfully!")

# Step 11: Generate Automated Charts

import matplotlib.pyplot as plt

# Chart 1: Sales by City
plt.figure(figsize=(8, 5))

city_sales.plot(kind="bar")

plt.title("Sales by City")
plt.xlabel("City")
plt.ylabel("Total Sales")
plt.tight_layout()

plt.savefig("output/sales_by_city.png")
plt.close()


# Chart 2: Sales by Product
plt.figure(figsize=(8, 5))

product_sales.plot(kind="bar")

plt.title("Sales by Product")
plt.xlabel("Product")
plt.ylabel("Total Sales")
plt.tight_layout()

plt.savefig("output/sales_by_product.png")
plt.close()


# Chart 3: Sales Distribution
plt.figure(figsize=(7, 7))

product_sales.plot(
    kind="pie",
    autopct="%1.1f%%",
    startangle=90
)

plt.title("Sales Distribution by Product")
plt.ylabel("")
plt.tight_layout()

plt.savefig("output/sales_distribution.png")
plt.close()

print("\nAll charts generated successfully!")
