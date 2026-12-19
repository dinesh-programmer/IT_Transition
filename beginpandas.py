import pandas as pd

data = pd.read_csv("sales_orders_raw.csv")
print(data.head())    #First 5 values
print(data.tail())    #last 5 values
print("shape:", data.shape)  #total columns and rows(ex:15,7)
print("columns:", data.columns) # all column names
print("dtypes:", data.dtypes)   # The type of values inside each column
print("-------------------------------------")

#retrieve one column
print(data["customer_name"])
print("-------------------------------------")

print(data.columns[3])    # It fetches the column_name at 2nd index(order_date)
print("-------------------------------------")

#retrieve multiple columns
print(data[["order_id","city"]].head()) #used double square brackets
print("---------------------------------------------")
print(data.iloc[1]) #It prints entire row details of index 1
print("----------------------------------")

#Usually iloc takes both row and column for retrieving if it takes only single number then
# it is the row value
# Remember this forever:
# ROW = Horizontal ↔
# COLUMN = Vertical ↕
# : everything

print(data.iloc[2:4])
print(data.iloc[:, 1])
print("--------------------------------")


print(data.iloc[2, :])	#Complete row, displayed vertically as a Series single bracket pandas displays like that
print(data.iloc[[2], :]) # all columns but 2nd entire row(horizontal) as a Dataframe
print("--------------------------------")

#Filtering
filtered = data[data["quantity"] > 3]
print(filtered)
print("--------------------------------")

operator = (data["city"]== "hyderabad") & (data["status"] == "delivered")
print(operator)
print("--------------------------------")


#Handling missing values(isna() and filna())
data = pd.read_csv("sales_orders_raw.csv")
print(data.head())
#basically isna does find the missing values of each column and sum counts how many are there
print(data["email"].isna().sum())
#This code prints the missing values their count from all the columns
print(data.isna().sum())
#Fillna()
#This code replaces the missing values
data["email"] = data["email"].fillna("not provided")  # this modifies in the dataset as well
print(data.isna().sum())
print("---------------------------------------")
print(data)

# pending = data[data["status"] == "Pending"]   #Basic
pending = data.loc[data["status"] == "Pending"]  #Also I can write like this
print(pending)
print("---------------------------------------")

print(data.duplicated())
print("Total duplicates:", data.duplicated().sum())
print("---------------------------------------")

#Removing duplicates
cleaned_data = data.drop_duplicates(keep="first")
print(cleaned_data)  #second occured annanya iyer got removed only first will be displayed

#lets check columnn wise
col = data.drop_duplicates(subset = ["status"],keep= False)
print(col)       #All delivered rows are removed

data["status"] = data["status"].str.lower() # this is one way to change all status values in lower case.

#Rename
renamed_data = data.rename(columns = {"customer_name":"name"}) #syntax
print(renamed_data.columns)

#Replace
data["status"] = data["status"].replace("Pending","pending")
print(data)
print("-------------------------------------")

#Creating a new column
# lets say that if I want to calculate 2 columns one is price column and other is quantity column,
# at that time I need another column to store that calculation.
data["unit_price"] = data["unit_price"].str.replace(",", "").astype(float) # we have comma in unitprice it removes
data["total_amount"] = data["quantity"] * data["unit_price"] #price I just defined by default
print(data)  #So that calculated part is stored in total_amount column
# print(data.columns)
print(data.to_string())  # this displays all the rows and columns without hiding.

#sortby
data.sort_values(by="quantity", ascending=False)  #quantity column values sorts by descending order
#true = ascending
#false = descending
print("-------------------------------------")

data = data.sort_values(by=["city", "quantity"], ascending=[True, False])
print(data)
print(data.to_string())
print("-------------------------------------")

#groupby

grouping = data.groupby("category")["quantity"].count() #grouping by category
print(grouping)
print("-------------------------------------")

replacing = data["category"].str.replace(",","&")
print(replacing)

#Mean,Sum,max
data.groupby("city")["quantity"].max() #Finds the highest quantity in each city.
data.groupby("city")["quantity"].sum() #Adds quantities for each city.
data.groupby("city")["quantity"].mean() #Calculates average quantity for each city.
print("-------------------------------------")

#converting datatype
data["unit_price"] = data["unit_price"].astype(float)
print(data)

#string_operations
# They help us clean, search and modify text inside a column.
filtering = data.loc[data["city"].str.contains("hyd",case=False,na=False),"customer_name"]
print(filtering)
print("-------------------------------------")

#without loc
# filtering = data[data["city"].str.contains("hyd", case=False, na=False)]["customer_name"]
# print(filtering)

#Date handling
#converting the column values into date datatype.And also we can perform operations on that
# ex- "14/05/2022"(original from dataset) after conversion 14/05/2022(No str)
# data["date"] = pd.to_datetime(data["date"]) #syntax

#once pandas recognize the date we can extract month, year, and day
# data["date"] = (data["date"]).dt.year
# print(data)
# data["date"] = data[["date","year"]].dt.year #to extract year and day like all at once
# print(data)

#Filtering using dates
# december_orders = data[data["order_date"].dt.month == 12]
# print(december_orders)
#
# dec = data[
#     (data["order_date"].dt.year == 2026) &
#     (data["order_date"].dt.month == 12)
# ]
# print(dec)

# Reading JSON files
# how to read json using pandas
# data = pd.read_json("cleaned_orders.json")

#Export to json file
data.to_csv("cleaned_orders.csv", index=False)
#- index=False  Does not save Pandas row numbers as an extra column.
# "cleaned_orders.csv" is new file name
data.to_json("cleaned_orders.json", orient="records", indent=4)
#orient = save each row as json object
#indent = better readability

# dec_data = data[data["order_date"].dt.month == 12] #pd.to_datetime() → Converts text into dates.
# print(dec_data)
#here date is in str format. to extract the date year/month that column must be in date_time format
#before converting
print(data["order_date"].dtype)  #str

#converting into datetime format
# data["order_date"] = pd.to_datetime(data["order_date"])
# print(data["order_date"].dtype)
#extracting
# dec_date = data["order_date"].dt.year
# print(dec_date)