import pandas as pd

data = pd.read_excel("online_retail_II.xlsx")

data2 = pd.read_excel("online_retail_II.xlsx", sheet_name="Year 2010-2011")

df = pd.DataFrame(data2)

df.info()

df.head(10)

df.tail(10)

df.shape

df["Customer ID"] = df["Customer ID"].astype("string").fillna("Unknown")  

df = df.dropna(subset=["Description"])

df[df["Quantity"] > 0]

df["Quantity"] = df["Quantity"].abs()

df["Invoice"] = df["Invoice"].str.replace(r"^C", "", regex=True)

df["StockCode"] = df["StockCode"].str.replace(r"[A-Za-z]^", "", regex=True)

df[df["Price"] == 0]

df[df["Price"] < 0]

df.loc[df["Price"] == 0, "Price"] = df["Price"].replace(0, pd.NA).mean()
