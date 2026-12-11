

data = {
    "Product": ["Laptop", "Mobile", "Tablet", "Laptop", "Mobile"],
    "Sales": [50, 80, 40, 70, 90]
}

df = pd.DataFrame(data)

print(df)

total = df["Sales"].sum()

best = df.groupby("Product")["Sales"].sum().idxmax()

print("\nTotal Sales:", total)
print("Best Selling Product:", best)
