# Amazon NA Research Skills

这是一个给 Codex 使用的亚马逊北美选品与竞品分析项目。第一版只做 Amazon US，不依赖付费 API，主要使用浏览器可见的公开信息、你提供的 ASIN/URL/截图，以及 CSV 表格沉淀结果。

## 项目内容

- `skills/amazon-na-competitor-analysis`: Amazon US 竞品、ASIN、评论痛点、Listing 角度分析。
- `skills/amazon-na-product-selection`: 结合竞品数据和 1688/供应链成本做选品评分。
- `skills/seller-sprite-handbag-research`: 使用卖家精灵插件数据做 Amazon US 包包类目、关键词、竞品和机会评分。
- `shared/templates`: CSV 模板。
- `shared/references`: 研究流程和字段说明。
- `scripts/score_opportunities.py`: 给选品机会表计算 100 分评分和建议。
- `scripts/score_handbag_opportunities.py`: 给卖家精灵包包机会表计算评分和建议。
- `scripts/render_case_report.py`: 从案例 CSV 生成 Markdown 报告。
- `scripts/render_sellersprite_handbag_report.py`: 从卖家精灵包包调研 CSV 生成 Markdown 报告。
- `examples/sample-us-case`: 示例美国站案例。
- `cases`: 你的真实案例目录，建议每个机会一个子目录。

## 安装到 Codex

在本仓库根目录运行：

```powershell
.\scripts\install_local_skills.ps1
```

如果目标 skill 已存在，需要明确覆盖：

```powershell
.\scripts\install_local_skills.ps1 -Force
```

安装后重启 Codex，让新 skills 生效。

## 第一次使用

示例提示：

```text
用 $amazon-na-competitor-analysis 分析 Amazon US 的 bento lunch box，ASIN 有 B000TEST、B001TEST，帮我整理竞品表和痛点。
```

```text
用 $amazon-na-product-selection 根据 examples/sample-us-case 的数据判断这个机会是 pass、watch、test 还是 proceed。
```

```text
用 $seller-sprite-handbag-research 根据卖家精灵插件数据整理 Amazon US 包包类目大盘、关键词、竞品和机会评分。
```

## 跑示例脚本

如果系统 `python` 可用：

```powershell
python .\scripts\score_opportunities.py --input .\examples\sample-us-case\product-opportunities.csv --output .\examples\sample-us-case\scorecard.csv
python .\scripts\render_case_report.py --case .\examples\sample-us-case --output .\examples\sample-us-case\report.md
python .\scripts\score_handbag_opportunities.py --input .\examples\sample-sellersprite-handbag-case\handbag-opportunities.csv --output .\examples\sample-sellersprite-handbag-case\handbag-opportunity-scorecard.csv
python .\scripts\render_sellersprite_handbag_report.py --case .\examples\sample-sellersprite-handbag-case --output .\examples\sample-sellersprite-handbag-case\report.md
```

如果是在 Codex 桌面环境里，普通 `python` 不可用时，可以改用 Codex 内置 Python 路径运行。

## 同步到家里电脑

1. 在 GitHub 网页创建一个 private 空仓库。
2. 在这台电脑把远程地址加到本地仓库并 push。
3. 家里电脑 clone 这个仓库。
4. 在家里电脑运行 `.\scripts\install_local_skills.ps1`。
5. 重启 Codex。

不要把真实 API key、账号密码、Cookie、买家隐私或未脱敏供应商敏感资料提交到 GitHub。
