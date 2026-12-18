from analytics.data_loader import load_data

df = load_data()
print(df["Order Date"].dtype)
print(df["Order Date"].min(), df["Order Date"].max())