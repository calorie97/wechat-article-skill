\---

name: wechat-article-crawler

description: 抓取微信公众号文章的标题、公众号名称和正文内容。当用户提供 mp.weixin.qq.com 的链接并要求提取文章文本、爬取公众号文章或保存文章内容时使用。

\---



\# 微信公众号文章抓取技能



这个技能用于根据用户提供的微信公众号文章链接，提取其中的标题、公众号名称和纯文本正文。



\## 前置条件



在使用本脚本前，需要确保已安装所需的依赖：

1\. 安装 Python 库：`pip install playwright`

2\. 安装浏览器内核：`playwright install chromium`



\## 使用方法



当用户提供 `https://mp.weixin.qq.com/s/...` 格式的链接时，请在终端执行以下命令：



```bash

python crawl\_wechat.py "用户的链接"

