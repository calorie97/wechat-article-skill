# WeChat Article Crawler Skill

一个用于 AI Agent 的极轻量级微信公众号文章抓取技能。底层使用 `curl_cffi` 模拟真实 Chrome 浏览器的 TLS 指纹，完美绕过微信的反爬限制与代理证书问题。

## 📦 安装方法

在你的 AI Agent 终端中运行：

`npx skills add calorie97/wechat-article-skill --skill wechat-article-crawler`

## 🛠️ 依赖安装

使用该技能前，请确保安装必要的 Python 库：

`pip install curl_cffi beautifulsoup4`

## 🚀 使用方法

直接在 Agent 中发出指令：

> 帮我用 `wechat-article-crawler` 技能，抓取这篇公众号文章的内容：`https://mp.weixin.qq.com/s/xxx...`

Agent 会自动读取 `SKILL.md` 的指引，运行 `crawl_wechat.py` 并提取标题、公众号名称和正文。
