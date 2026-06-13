# 图面获取
import requests
import os

url = 'https://www.travelex.com.cn/media/6477/france-banner.jpg'
root = '/Users/yangwenbin/PycharmProjects/爬虫/'
path = root + url.split('/')[-1]
headers = {'user-agent': 'Mozilla/5.0'}

try:
    if not os.path.exists(root):
        os.makedirs(root)
    if not os.path.exists(path):
        r = requests.get(url, headers=headers)
        r.raise_for_status()
        with open(path, 'wb') as f:
            f.write(r.content)
            f.close()
            print('文件保存成功')
except:
    print('爬取失败')


