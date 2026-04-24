# ============================================================
# Project Name: Huawei Revenue Data Analysis
# Data Source: Huawei Official Annual Reports (2014-2023)
# Author: Your Name
# ============================================================

import pandas as pd
import matplotlib.pyplot as plt
import matplotlib
import os

# ── Font settings (prevent garbled characters) ───────────────
matplotlib.rcParams['font.sans-serif'] = ['SimHei']   # Windows
# matplotlib.rcParams['font.sans-serif'] = ['Arial Unicode MS']  # Mac
matplotlib.rcParams['axes.unicode_minus'] = False

# ── Create images folder (if it doesn't exist) ───────────────
os.makedirs("images", exist_ok=True)

# ============================================================
# Step 1: Build the Dataset
# ============================================================

data = {
    "Year": [2014, 2015, 2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023],

    # Unit: 100 million RMB
    "Total Revenue":      [2882, 3950, 5216, 6036, 7212, 8588, 8914, 6368, 6423, 7042],

    # Three major business segments
    "Carrier Business":   [1921, 2297, 2905, 2978, 2940, 2967, 3026, 2815, 2840, 3548],
    "Enterprise Business":[  276,  370,  407,  549,  744,  897, 1003, 1024, 1332, 1543],
    "Consumer Business":  [  653, 1291, 1798, 2473, 3489, 4673, 4829, 2434, 2145, 1787],

    # Net profit
    "Net Profit":         [ 279,  369,  371,  476,  593,  627,  646,  113,  356,  870],

    # R&D expenditure
    "R&D Expenditure":    [ 408,  596,  764,  897, 1015, 1317, 1419, 1427, 1615, 1647],
}

df = pd.DataFrame(data)

print("=" * 50)
print("Huawei Revenue Data Overview")
print("=" * 50)
print(df.to_string(index=False))
print()

# ============================================================
# Step 2: Main Chart - Huawei Total Revenue Line Chart
# ============================================================

fig, ax = plt.subplots(figsize=(12, 6))

ax.plot(
    df["Year"], df["Total Revenue"],
    color="#CF0A2C",        # Huawei Red
    linewidth=2.5,
    marker="o",
    markersize=8,
    label="Total Revenue"
)

# Annotate each data point with its value
for x, y in zip(df["Year"], df["Total Revenue"]):
    ax.annotate(
        f"{y}B",
        xy=(x, y),
        xytext=(0, 12),
        textcoords="offset points",
        ha="center",
        fontsize=9,
        color="#333333"
    )

# Annotate key events
ax.annotate(
    "US Sanctions\n(2019)",
    xy=(2019, 8588),
    xytext=(2019.3, 7800),
    fontsize=9,
    color="gray",
    arrowprops=dict(arrowstyle="->", color="gray")
)

ax.annotate(
    "Chip Supply\nCutoff (2021)",
    xy=(2021, 6368),
    xytext=(2020.2, 5600),
    fontsize=9,
    color="gray",
    arrowprops=dict(arrowstyle="->", color="gray")
)

ax.annotate(
    "Mate60 Launch\nRevenue Recovery (2023)",
    xy=(2023, 7042),
    xytext=(2021.8, 7400),
    fontsize=9,
    color="#CF0A2C",
    arrowprops=dict(arrowstyle="->", color="#CF0A2C")
)

ax.set_title("Huawei Group Total Revenue Trend (2014-2023)", fontsize=16, fontweight="bold", pad=15)
ax.set_xlabel("Year", fontsize=12)
ax.set_ylabel("Revenue (100 Million RMB)", fontsize=12)
ax.set_xticks(df["Year"])
ax.legend(fontsize=11)
ax.grid(axis="y", linestyle="--", alpha=0.5)

plt.tight_layout()
plt.savefig("images/01_Total_Revenue_Trend.png", dpi=150)
plt.show()
print("✅ Chart 1 saved successfully")

# ============================================================
# Step 3: Three Business Segments Line Chart
# ============================================================

fig, ax = plt.subplots(figsize=(12, 6))

colors = ["#CF0A2C", "#1E88E5", "#43A047"]
labels = ["Carrier Business", "Enterprise Business", "Consumer Business"]

# Plot each business segment line
for col, color, label in zip(
    ["Carrier Business", "Enterprise Business", "Consumer Business"],
    colors,
    labels
):
    ax.plot(
        df["Year"], df[col],
        color=color,
        linewidth=2.2,
        marker="o",
        markersize=7,
        label=label
    )

ax.set_title("Huawei Three Business Segments Revenue Trend (2014-2023)", fontsize=16, fontweight="bold", pad=15)
ax.set_xlabel("Year", fontsize=12)
ax.set_ylabel("Revenue (100 Million RMB)", fontsize=12)
ax.set_xticks(df["Year"])
ax.legend(fontsize=11)
ax.grid(axis="y", linestyle="--", alpha=0.5)

plt.tight_layout()
plt.savefig("images/02_Three_Business_Segments.png", dpi=150)
plt.show()
print("✅ Chart 2 saved successfully")

# ============================================================
# Step 4: Revenue vs Net Profit vs R&D Expenditure Comparison
# ============================================================

fig, ax = plt.subplots(figsize=(12, 6))

ax.plot(df["Year"], df["Total Revenue"],    color="#CF0A2C", linewidth=2.5, marker="o", markersize=7, label="Total Revenue")
ax.plot(df["Year"], df["Net Profit"],       color="#1E88E5", linewidth=2.2, marker="s", markersize=7, label="Net Profit")
ax.plot(df["Year"], df["R&D Expenditure"],  color="#43A047", linewidth=2.2, marker="^", markersize=7, label="R&D Expenditure")

ax.set_title("Huawei Revenue / Net Profit / R&D Expenditure Comparison (2014-2023)", fontsize=15, fontweight="bold", pad=15)
ax.set_xlabel("Year", fontsize=12)
ax.set_ylabel("Amount (100 Million RMB)", fontsize=12)
ax.set_xticks(df["Year"])
ax.legend(fontsize=11)
ax.grid(axis="y", linestyle="--", alpha=0.5)

plt.tight_layout()
plt.savefig("images/03_Revenue_Profit_RD_Comparison.png", dpi=150)
plt.show()
print("✅ Chart 3 saved successfully")

# ============================================================
# Step 5: R&D Expenditure as a Percentage of Revenue
# ============================================================

# Calculate R&D expenditure ratio
df["R&D Ratio (%)"] = (df["R&D Expenditure"] / df["Total Revenue"] * 100).round(2)

fig, ax = plt.subplots(figsize=(12, 5))

ax.plot(
    df["Year"], df["R&D Ratio (%)"],
    color="#7B1FA2",
    linewidth=2.5,
    marker="D",
    markersize=8,
    label="R&D Expenditure as % of Total Revenue"
)

# Annotate each data point with its percentage value
for x, y in zip(df["Year"], df["R&D Ratio (%)"]):
    ax.annotate(
        f"{y}%",
        xy=(x, y),
        xytext=(0, 10),
        textcoords="offset points",
        ha="center",
        fontsize=9
    )

ax.set_title("Huawei R&D Expenditure as % of Revenue (2014-2023)", fontsize=15, fontweight="bold", pad=15)
ax.set_xlabel("Year", fontsize=12)
ax.set_ylabel("R&D Ratio (%)", fontsize=12)
ax.set_xticks(df["Year"])
ax.set_ylim(0, 35)
ax.legend(fontsize=11)
ax.grid(axis="y", linestyle="--", alpha=0.5)

plt.tight_layout()
plt.savefig("images/04_RD_Expenditure_Ratio.png", dpi=150)
plt.show()
print("✅ Chart 4 saved successfully")

# ============================================================
# Step 6: Output Key Analysis Conclusions
# ============================================================

print()
print("=" * 50)
print("Key Analysis Conclusions")
print("=" * 50)

# Find the year with the highest and lowest total revenue
max_year = df.loc[df["Total Revenue"].idxmax(), "Year"]
max_rev  = df.loc[df["Total Revenue"].idxmax(), "Total Revenue"]
min_year = df.loc[df["Total Revenue"].idxmin(), "Year"]
min_rev  = df.loc[df["Total Revenue"].idxmin(), "Total Revenue"]

print(f"📌 Highest Revenue Year : {max_year}, {max_rev} Hundred Million RMB")
print(f"📌 Lowest Revenue Year  : {min_year}, {min_rev} Hundred Million RMB")
print(f"📌 10-Year Revenue Growth: {df['Total Revenue'].iloc[-1] - df['Total Revenue'].iloc[0]} Hundred Million RMB")
print(f"📌 2023 R&D Ratio        : {df['R&D Ratio (%)'].iloc[-1]}%")
print(f"📌 Revenue declined significantly due to US sanctions from 2019 to 2021")
print(f"📌 Revenue recovered in 2023, driven by products such as the Mate60 Pro")
print("=" * 50)