# 百度搜索
import requests
try:
    # 1. 目标网址
    url = "https://www.baidu.com/s"
    # 2. 访问网站
    headers = {'user-agent': 'Mozilla/5.0'}
    params = {'wd': 'France'}
    res = requests.get(url, headers = headers, params = params)
    print(res.status_code)
    print(res.request.headers)
    print(res.request.url)
    res.raise_for_status()
    res.encoding = res.apparent_encoding
    print(len(res.text))
    print(res.text[:1000])
except:
    print('网络异常')

#print(res.text)


# # 3. 解析网页
# soup = BeautifulSoup(res.text, "html.parser")
# texts = soup.find_all("p")
# for t in texts:
#     print(t.get_text())
# # 4. 提取内容
# title = soup.title.text
# print("网页标题：", title)