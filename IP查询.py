import requests

url = "https://m.ip138.com/sj.asp?mobile="
headers = {'user-agent': 'Mozilla/5.0'}
try:
    r = requests.get (url+'13316648130',headers = headers)
    r.raise_for_status ()
    print(r.status_code)
    r. encoding = r. apparent_encoding
    print (r. text [:5000])
except:
    print("爬取失败")


# 或使用 params的方法
# import requests
#
# url = "https://m.ip138.com/iplookup.php"
# # 仅修改这里：换成完整可用UA
# headers = {'user-agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 Chrome/126.0.0.0 Safari/537.36'}
# try:
#     # 仅修改这里：用params传ip，不再url字符串拼接
#     r = requests.get(url, headers=headers, params={"ip":"202.204.80.112"}, timeout=10)
#     r.raise_for_status()
#     print(r.status_code)
#     r.encoding = r.apparent_encoding
#     print(r.text[:1000])
# # 仅修改这里：捕获真实异常，不再单纯打印爬取失败
# except requests.exceptions.RequestException as e:
#     print("爬取失败", e)