# SellerSprite 北美包包市场调研流程

## 工具边界

- 卖家精灵适合做 Amazon 页面内的选品初筛、市场分析、关键词挖掘、关键词反查、ASIN 透视、Review 分析和趋势观察。
- 月销量、月销售额、搜索量等是估算和建模数据，用来做 go/no-go 判断，不当作真实财报。
- 价格、BSR、评分等前台数据更接近实时页面状态；销量通常按日更新，关键词通常按月更新。
- 不读取密码、验证码、Cookie、付款、账号设置；这些必须由用户自己操作。

## 第一轮：类目大盘

入口：Amazon Best Sellers > Women's Handbags, Purses & Wallets。

依次扫描：

```text
Clutches & Evening Bags
Crossbody Bags
Fashion Backpacks
Hobo Bags
Satchels
Shoulder Bags
Top-Handle Bags
Totes
Wallets
Wristlets
```

每个类目只采一行市场概况，先判断是否值得深挖。

优先关注：

- 月销售额是否足够大。
- 平均价格是否能支撑利润。
- 评论门槛是否过高。
- 商品、品牌、卖家集中度是否过强。
- 新品销量占比是否说明仍有新机会。
- 中国卖家和 FBA 占比是否适合现有供应链。
- 退货率是否过高。

## 第二轮：关键词验证

对筛出的 2-3 个类目各选 3-5 个关键词，进入 Amazon 搜索页，用卖家精灵查看关键词和 Top 20 数据。

关键词按这些桶归类：

- 核心品类词：`crossbody bag`, `tote bag`
- 场景词：`travel`, `work`, `stadium`, `wedding`
- 材质词：`vegan leather`, `nylon`, `canvas`
- 人群词：`for women`, `for teen girls`
- 尺寸容量词：`small`, `large`, `laptop`, `phone`
- 颜色词：`black`, `beige`, `clear`
- 功能词：`anti theft`, `waterproof`, `RFID`
- 礼品词：`gift for women`, `birthday gift`

## 第三轮：竞品拆解

每个候选关键词抓 Top 20-50 ASIN。包包类目重点看：

- 拉链坏、卡顿。
- 肩带断、背着不舒服。
- 五金掉色、扣具断裂。
- 容量不符，手机/电脑/水杯放不下。
- 材质廉价、异味、掉皮。
- 颜色和图片不一致。
- 包型软塌，不够挺。
- 缝线差、线头多。
- 尺寸太小或太大。
- 退货率高。

## 输出判断

输出 `proceed/test/watch/pass`：

- `proceed`: 数据、供应链和风险控制都支持进入样品。
- `test`: 有机会，适合小批量验证。
- `watch`: 数据不完整或风险不明，继续观察。
- `pass`: 竞争、利润或质量风险不支持进入。
