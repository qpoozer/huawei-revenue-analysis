# ============================================================
# 项目名称：华为营收状况数据分析
# 数据来源：华为官方年度报告（2014-2023）
# 作者：你的名字
# ============================================================

import pandas as pd
import matplotlib.pyplot as plt
import matplotlib
import os

# ── 中文字体设置（防止乱码）──────────────────────────────────
matplotlib.rcParams['font.sans-serif'] = ['SimHei']   # Windows
# matplotlib.rcParams['font.sans-serif'] = ['Arial Unicode MS']  # Mac 用这行
matplotlib.rcParams['axes.unicode_minus'] = False

# ── 创建 images 文件夹（如果不存在）─────────────────────────
os.makedirs("images", exist_ok=True)

# ============================================================
# 第一步：构建数据集
# ============================================================

data = {
    "年份": [2014, 2015, 2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023],

    # 单位：亿元人民币
    "总营收": [2882, 3950, 5216, 6036, 7212, 8588, 8914, 6368, 6423, 7042],

    # 三大业务板块
    "运营商业务": [1921, 2297, 2905, 2978, 2940, 2967, 3026, 2815, 2840, 3548],
    "企业业务":   [ 276,  370,  407,  549,  744,  897,  1003,  1024, 1332, 1543],
    "消费者业务": [ 653, 1291, 1798, 2473, 3489, 4673, 4829, 2434, 2145, 1787],

    # 净利润
    "净利润": [279, 369, 371, 476, 593, 627, 646, 113, 356, 870],

    # 研发投入
    "研发投入": [408, 596, 764, 897, 1015, 1317, 1419, 1427, 1615, 1647],
}

df = pd.DataFrame(data)

print("=" * 50)
print("华为营收数据概览")
print("=" * 50)
print(df.to_string(index=False))
print()

# ============================================================
# 第二步：主图 - 华为总营收折线图（核心图表）
# ============================================================

fig, ax = plt.subplots(figsize=(12, 6))

ax.plot(
    df["年份"], df["总营收"],
    color="#CF0A2C",        # 华为红
    linewidth=2.5,
    marker="o",
    markersize=8,
    label="总营收"
)

# 在每个点上标注数值
for x, y in zip(df["年份"], df["总营收"]):
    ax.annotate(
        f"{y}亿",
        xy=(x, y),
        xytext=(0, 12),
        textcoords="offset points",
        ha="center",
        fontsize=9,
        color="#333333"
    )

# 标注特殊事件
ax.annotate(
    "美国制裁\n(2019)",
    xy=(2019, 8588),
    xytext=(2019.3, 7800),
    fontsize=9,
    color="gray",
    arrowprops=dict(arrowstyle="->", color="gray")
)

ax.annotate(
    "芯片断供冲击\n(2021)",
    xy=(2021, 6368),
    xytext=(2020.2, 5600),
    fontsize=9,
    color="gray",
    arrowprops=dict(arrowstyle="->", color="gray")
)

ax.annotate(
    "Mate60发布\n业绩回升(2023)",
    xy=(2023, 7042),
    xytext=(2021.8, 7400),
    fontsize=9,
    color="#CF0A2C",
    arrowprops=dict(arrowstyle="->", color="#CF0A2C")
)

ax.set_title("华为集团总营收趋势（2014-2023年）", fontsize=16, fontweight="bold", pad=15)
ax.set_xlabel("年份", fontsize=12)
ax.set_ylabel("营收（亿元人民币）", fontsize=12)
ax.set_xticks(df["年份"])
ax.legend(fontsize=11)
ax.grid(axis="y", linestyle="--", alpha=0.5)

plt.tight_layout()
plt.savefig("images/01_总营收趋势.png", dpi=150)
plt.show()
print("✅ 图1 保存成功")

# ============================================================
# 第三步：三大业务板块折线图
# ============================================================

fig, ax = plt.subplots(figsize=(12, 6))

colors = ["#CF0A2C", "#1E88E5", "#43A047"]
labels = ["运营商业务", "企业业务", "消费者业务"]

for col, color, label in zip(["运营商业务", "企业业务", "消费者业务"], colors, labels):
    ax.plot(
        df["年份"], df[col],
        color=color,
        linewidth=2.2,
        marker="o",
        markersize=7,
        label=label
    )

ax.set_title("华为三大业务板块营收趋势（2014-2023年）", fontsize=16, fontweight="bold", pad=15)
ax.set_xlabel("年份", fontsize=12)
ax.set_ylabel("营收（亿元人民币）", fontsize=12)
ax.set_xticks(df["年份"])
ax.legend(fontsize=11)
ax.grid(axis="y", linestyle="--", alpha=0.5)

plt.tight_layout()
plt.savefig("images/02_三大业务板块.png", dpi=150)
plt.show()
print("✅ 图2 保存成功")

# ============================================================
# 第四步：营收 vs 净利润 vs 研发投入 对比折线图
# ============================================================

fig, ax = plt.subplots(figsize=(12, 6))

ax.plot(df["年份"], df["总营收"],   color="#CF0A2C", linewidth=2.5, marker="o", markersize=7, label="总营收")
ax.plot(df["年份"], df["净利润"],   color="#1E88E5", linewidth=2.2, marker="s", markersize=7, label="净利润")
ax.plot(df["年份"], df["研发投入"], color="#43A047", linewidth=2.2, marker="^", markersize=7, label="研发投入")

ax.set_title("华为营收 / 净利润 / 研发投入对比（2014-2023年）", fontsize=15, fontweight="bold", pad=15)
ax.set_xlabel("年份", fontsize=12)
ax.set_ylabel("金额（亿元人民币）", fontsize=12)
ax.set_xticks(df["年份"])
ax.legend(fontsize=11)
ax.grid(axis="y", linestyle="--", alpha=0.5)

plt.tight_layout()
plt.savefig("images/03_营收利润研发对比.png", dpi=150)
plt.show()
print("✅ 图3 保存成功")

# ============================================================
# 第五步：研发投入占比折线图
# ============================================================

df["研发占比(%)"] = (df["研发投入"] / df["总营收"] * 100).round(2)

fig, ax = plt.subplots(figsize=(12, 5))

ax.plot(
    df["年份"], df["研发占比(%)"],
    color="#7B1FA2",
    linewidth=2.5,
    marker="D",
    markersize=8,
    label="研发投入占总营收比例"
)

for x, y in zip(df["年份"], df["研发占比(%)"]):
    ax.annotate(
        f"{y}%",
        xy=(x, y),
        xytext=(0, 10),
        textcoords="offset points",
        ha="center",
        fontsize=9
    )

ax.set_title("华为研发投入占营收比例（2014-2023年）", fontsize=15, fontweight="bold", pad=15)
ax.set_xlabel("年份", fontsize=12)
ax.set_ylabel("研发占比（%）", fontsize=12)
ax.set_xticks(df["年份"])
ax.set_ylim(0, 35)
ax.legend(fontsize=11)
ax.grid(axis="y", linestyle="--", alpha=0.5)

plt.tight_layout()
plt.savefig("images/04_研发投入占比.png", dpi=150)
plt.show()
print("✅ 图4 保存成功")

# ============================================================
# 第六步：输出关键分析结论
# ============================================================

print()
print("=" * 50)
print("关键分析结论")
print("=" * 50)

max_year = df.loc[df["总营收"].idxmax(), "年份"]
max_rev  = df.loc[df["总营收"].idxmax(), "总营收"]
min_year = df.loc[df["总营收"].idxmin(), "年份"]
min_rev  = df.loc[df["总营收"].idxmin(), "总营收"]

print(f"📌 营收最高年份：{max_year} 年，{max_rev} 亿元")
print(f"📌 营收最低年份：{min_year} 年，{min_rev} 亿元")
print(f"📌 10年营收增长：{df['总营收'].iloc[-1] - df['总营收'].iloc[0]} 亿元")
print(f"📌 2023年研发占比：{df['研发占比(%)'].iloc[-1]}%")
print(f"📌 2019-2021年受制裁影响，营收出现明显下滑")
print(f"📌 2023年凭借 Mate60 Pro 等产品实现营收回升")
print("=" * 50)