import requests

# 目标URL
url = "https://www.nytimes.com/2026/08/22/world/europe/rest-is-history-podcast-sandbrook-holland.html"

headers = headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
        'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.9',
        'Accept-Language': 'zh-CN,zh;q=0.9',
        'Referer': 'https://cn.nytimes.com/health/',
    }

try:
    response = requests.get(url, headers=headers, timeout=10)
    
    # 检查请求是否成功（状态码为200）
    if response.status_code == 200:
        # 将获取到的网页内容（文本）写入到 news.html 文件
        with open("news.html", "w", encoding="utf-8") as f:
            f.write(response.text)
        print("网页内容已成功保存到 news.html")
    else:
        print(f"请求失败，状态码：{response.status_code}")

except requests.exceptions.RequestException as e:
    print(f"请求时发生错误：{e}")