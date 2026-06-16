import pandas as pd
import matplotlib.pyplot as plt
import matplotlib
matplotlib.rcParams['font.sans-serif'] = ['SimHei']  # 中文显示
matplotlib.rcParams['axes.unicode_minus'] = False

# ========== 1. Top 10 页面柱状图 ==========
df_top10 = pd.read_csv("top10_pages.csv")
plt.figure(figsize=(10, 6))
plt.bar(df_top10["pageUrl"], df_top10["count"], color="steelblue")
plt.title("Top 10 热门页面访问量")
plt.xlabel("页面 URL")
plt.ylabel("访问量")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.savefig("top10_pages.png", dpi=150)
plt.close()
print("图1已保存: top10_pages.png")

# ========== 2. 状态码分布饼图 ==========
df_status = pd.read_csv("status_distribution.csv")
labels = df_status["statusCode"].astype(str)
sizes = df_status["count"]
plt.figure(figsize=(6, 6))
plt.pie(sizes, labels=labels, autopct="%1.1f%%", startangle=90,
        colors=["#4CAF50", "#FF9800", "#F44336", "#2196F3"])
plt.title("HTTP 状态码分布")
plt.tight_layout()
plt.savefig("status_distribution.png", dpi=150)
plt.close()
print("图2已保存: status_distribution.png")

# ========== 3. 小时访问趋势折线图 ==========
df_hour = pd.read_csv("hourly_trend.csv")
plt.figure(figsize=(12, 5))
plt.plot(df_hour["hour"], df_hour["count"], marker="o", color="steelblue", linewidth=1.5)
plt.title("小时访问量趋势")
plt.xlabel("时间")
plt.ylabel("访问量")
plt.xticks(rotation=90, fontsize=7)
plt.tight_layout()
plt.savefig("hourly_trend.png", dpi=150)
plt.close()
print("图3已保存: hourly_trend.png")

print("三张图表全部生成完成。")