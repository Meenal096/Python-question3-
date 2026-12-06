
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from matplotlib.ticker import FormatStrFormatter

n = int(input())

records = []

for i in range(n):
    label, sales = input().split()

    records.append({
        "Label": label,
        "Sales": float(sales)
    })

df = pd.DataFrame(records)

total_sales = df["Sales"].sum()

highest_index = df["Sales"].idxmax()

print(f"Total Sales: {total_sales:.2f}")
print("Highest Sales Label:", df.loc[highest_index, "Label"])
print(f"Highest Sales Value: {df.loc[highest_index, 'Sales']:.2f}")

# Matplotlib Line Chart
fig, ax = plt.subplots()

ax.plot(df["Label"], df["Sales"], marker="o")

for x, y in zip(df["Label"], df["Sales"]):
    ax.annotate(f"{y:.2f}", (x, y))

ax.set_title("Sales Line Chart")
ax.set_xlabel("Label")
ax.set_ylabel("Sales")
ax.yaxis.set_major_formatter(FormatStrFormatter("%.2f"))

fig.tight_layout()
fig.savefig("sales_line.png")
plt.close(fig)

# Seaborn Bar Chart
fig, ax = plt.subplots()

sns.barplot(
    data=df,
    x="Label",
    y="Sales",
    order=df["Label"].tolist(),
    ax=ax
)

for bar in ax.patches:
    height = bar.get_height()
    ax.annotate(
        f"{height:.2f}",
        (bar.get_x() + bar.get_width() / 2, height),
        ha="center",
        va="bottom"
    )

ax.set_title("Sales Bar Chart")
ax.set_xlabel("Label")
ax.set_ylabel("Sales")
ax.yaxis.set_major_formatter(FormatStrFormatter("%.2f"))

fig.tight_layout()
fig.savefig("sales_bar.png")
plt.close(fig)
