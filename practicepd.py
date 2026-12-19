import pandas as pd

data = pd.read_csv("saleorders.csv")
print(data)

print("Dataset shape:", data.shape)

print("\nData types:")
print(data.dtypes)

print("\nMissing values:")
print(data.isna().sum())

print("\nDuplicate records:")
print(data.duplicated().sum())

print("\nComplete dataset:")
print(data.to_string())

print(data["order_date"].dtype)

data["category"] = data["category"].str.strip().str.title()
print(data)

missing = data.isna().sum()
print(missing)

data = data.dropna(subset=["quantity", "price"])

data["quantity"] = data["quantity"].replace("two","2")
print(data)
print("------------------------------------")

dup = data.duplicated(["category"]).sum()
print(dup)

dup = data[data.duplicated(keep=False)]
print(dup)

data["quantity"] = pd.to_numeric(data["quantity"])

groups = data.groupby(["category"])["quantity"].sum()
print(groups)

print(data)

removal = data.drop_duplicates()  #it removes row wise repeated one
print(removal)

print(data["category"].drop_duplicates())

# removal["category"] = data.drop_duplicates(subset=["category"])
# print(removal)

# Prefix	Used for
# pd.	Pandas library functions
# data.	DataFrame methods and operations

data["price"] = data["price"].str.replace("₹","",regex=False)

data["price"] = data["price"].str.replace(",","", regex=False)
print(data)