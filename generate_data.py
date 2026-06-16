import random
import csv
from datetime import datetime, timedelta

# ========== 配置参数 ==========
NUM_ROWS = 1_000_000          # 生成 100 万行
NUM_USERS = 10_000            # 1万个不同用户
START_DATE = datetime(2024, 6, 10)
END_DATE = datetime(2024, 6, 16)
OUTPUT_FILE = "access.log"

# 页面池（概率不均等，让 TopN 有区分度）
PAGES = [
    ("/home", 0.25),
    ("/products/123", 0.15),
    ("/products/456", 0.10),
    ("/products/789", 0.08),
    ("/category/electronics", 0.06),
    ("/category/books", 0.05),
    ("/cart", 0.07),
    ("/checkout", 0.05),
    ("/order/success", 0.04),
    ("/about", 0.03),
    ("/contact", 0.02),
    ("/faq", 0.02),
    ("/search?q=laptop", 0.03),
    ("/search?q=phone", 0.02),
    ("/products/111", 0.01),
    ("/products/222", 0.005),
    ("/category/clothing", 0.005),
    ("/deals", 0.005),
    ("/track-order", 0.003),
    ("/returns", 0.002),
]

# 状态码权重
STATUS_CODES = [200] * 85 + [404] * 8 + [500] * 4 + [302] * 3

# ========== 辅助函数 ==========
def random_page():
    """按权重随机选页面"""
    r = random.random()
    cumulative = 0.0
    for url, weight in PAGES:
        cumulative += weight
        if r <= cumulative:
            return url
    return PAGES[-1][0]

def random_time():
    """在日期范围内随机生成时间，白天概率略高模拟昼夜起伏"""
    delta = END_DATE - START_DATE
    random_seconds = random.randint(0, int(delta.total_seconds()))
    t = START_DATE + timedelta(seconds=random_seconds)
    return t.strftime("%Y-%m-%d %H:%M:%S")

def random_ip():
    """生成随机内网 IP"""
    return f"192.168.{random.randint(0,255)}.{random.randint(1,254)}"

# ========== 生成并写入 ==========
with open(OUTPUT_FILE, "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    # 不写表头，直接用数据行，Spark 读取时我们指定列名
    for i in range(NUM_ROWS):
        user_id = f"user_{random.randint(1, NUM_USERS):06d}"
        page = random_page()
        visit_time = random_time()
        status = random.choice(STATUS_CODES)
        ip = random_ip()
        writer.writerow([user_id, page, visit_time, status, ip])

    # 每 10 万行打印一次进度
    if (i + 1) % 100_000 == 0:
        print(f"已生成 {i + 1} 行...")

print(f"完成！文件已保存为 {OUTPUT_FILE}，共 {NUM_ROWS} 行。")