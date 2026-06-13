import requests
import json
import time

headers = {
    "User-Agent": "Mozilla/4.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    "Referer": "https://www.shanghairanking.cn/rankings/bcur/2026"
}

all_univ = []
page = 1

while True:
    # 请求接口
    url = f"https://www.shanghairanking.cn/api/v1/rankings/bcur/2026/data?page={page}&size=50"
    resp = requests.get(url, headers=headers)
    data = resp.json()

    # 当前页大学列表
    items = data["data"]["items"]
    if not items:
        break  # 没有数据，退出循环

    for item in items:
        rank = item["ranking"]
        name_cn = item["nameCn"]  # 中文校名（核心目标）
        name_en = item["nameEn"]
        score = item["totalScore"]
        province = item["provinceCn"]
        all_univ.append([rank, name_cn, name_en, score, province])
        print(f"{rank:4d} | {name_cn}")

    page += 1
    time.sleep(0.3)  # 防请求过快被拦截

# 保存到txt
with open("2026软科大学名单.txt", "w", encoding="utf-8") as f:
    f.write("排名\t学校中文名\t学校英文名\t总分\t省份\n")
    for row in all_univ:
        f.write(f"{row[0]}\t{row[1]}\t{row[2]}\t{row[3]}\t{row[4]}\n")

print(f"\n爬取完成，共{len(all_univ)}所大学")