import wbgapi as wb

# Download 10 most recent years of GDP growth for India ("IND") as a pandas DataFrame
df = wb.data.DataFrame("NY.GDP.MKTP.KD.ZG", "IND", mrv=10)

# Print the data and calculate the average across those years
print(df)
avg_growth = df.mean(axis=1).item()
print(f"10-Year Average GDP Growth: {avg_growth:.2f}%")
