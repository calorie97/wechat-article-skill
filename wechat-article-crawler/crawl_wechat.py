import sys
from curl_cffi import requests
from bs4 import BeautifulSoup


def fetch_article(url: str):
    # impersonate="chrome120" 是关键，它让请求的指纹看起来像 Chrome 120
    resp = requests.get(url, impersonate="chrome120", timeout=15)
    resp.raise_for_status()

    soup = BeautifulSoup(resp.text, "html.parser")

    title_tag = soup.find(id="activity-name")
    author_tag = soup.find(id="js_name")
    content_tag = soup.find(id="js_content")

    title = title_tag.get_text(strip=True) if title_tag else "未知标题"
    author = author_tag.get_text(strip=True) if author_tag else "未知公众号"

    if content_tag:
        # 处理图片懒加载：把 data-src 挪到 src
        for img in content_tag.find_all("img"):
            if img.get("data-src"):
                img["src"] = img["data-src"]
        content = content_tag.get_text("\n", strip=True)
    else:
        content = "未找到正文内容"

    return {"title": title, "author": author, "content": content}


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("用法: python crawl_wechat.py <文章链接>")
        sys.exit(1)
    result = fetch_article(sys.argv[1])
    print(f"标题：{result['title']}")
    print(f"公众号：{result['author']}")
    print("=" * 40)
    print(result['content'])