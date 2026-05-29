# /a-stock-review — A股复盘

执行完整 A 股复盘管道:

1. `python -m a_stock_review.scheduler` 获取行情数据
2. 解析 + 分析 + 生成日报
3. 用 browser MCP 补充要闻/龙虎榜/社区热点
4. 用 filesystem MCP 保存日报到 reports/
5. 用 github MCP 提交推送

如果今日非交易日，自动生成休市日报并跳过。
