import matplotlib.pyplot as plt
import wbgapi as wb

# 19 sovereign G20 member countries (excluding regional blocs EU & AU)
g20_codes = [
    "ARG",
    "AUS",
    "BRA",
    "CAN",
    "CHN",
    "FRA",
    "DEU",
    "IND",
    "IDN",
    "ITA",
    "JPN",
    "KOR",
    "MEX",
    "RUS",
    "SAU",
    "ZAF",
    "TUR",
    "GBR",
    "USA",
]

# Fetch annual GDP growth (%) for the 10 most recent available years
df = wb.data.DataFrame("NY.GDP.MKTP.KD.ZG", g20_codes, mrv=10)

# Clean year column names (e.g., "YR2016" -> "2016")
df.columns = [col.replace("YR", "") for col in df.columns]

# Extract India's series and compute the G20 unweighted yearly average
india_gdp = df.loc["IND"]
g20_avg_gdp = df.mean(axis=0)

print(f"India 10-Year Average Growth: {india_gdp.mean():.2f}%")
print(f"G20 10-Year Average Growth:   {g20_avg_gdp.mean():.2f}%")

# Plot the comparison
fig, ax = plt.subplots(figsize=(10, 5))
ax.plot(
    india_gdp.index,
    india_gdp.values,
    marker="o",
    linewidth=2.5,
    label="India (IND)",
)
ax.plot(
    g20_avg_gdp.index,
    g20_avg_gdp.values,
    marker="s",
    linestyle="--",
    linewidth=2,
    label="G20 Average (19 Countries)",
)

# Zero-growth reference line (highlights the 2020 pandemic dip)
ax.axhline(0, color="gray", linewidth=1, alpha=0.7)

ax.set_title("Annual GDP Growth (%): India vs. G20 Average (Last 10 Years)")
ax.set_xlabel("Year")
ax.set_ylabel("GDP Growth (Annual %)")
ax.legend()
ax.grid(True, linestyle="--", alpha=0.5)
plt.tight_layout()
plt.show()
