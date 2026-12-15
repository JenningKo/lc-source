# lc-source

LiveContainer 源，源地址：https://raw.githubusercontent.com/JenningKo/lc-source/main/source.json

## 加软件（给 AI 看的说明）
1. 在 apps.json 里加一项：{"repo": "作者/仓库名", "description": "一句话说明"}，仓库须在 GitHub Releases 提供 .ipa。
2. 提交到 main。GitHub Actions 每天 02:00 UTC 自动运行 update.py，查各仓库最新 Release、下载 IPA 解析 Info.plist、重写 source.json 并提交。
3. 等不及可手动触发 Actions 的 update source workflow。
4. 不要手改 source.json，它由 update.py 生成。
