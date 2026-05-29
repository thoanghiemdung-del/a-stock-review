# A股复盘 Agent

多源数据采集 + 智能分析 + 日报生成

## 快速开始

```bash
# CLI 模式
python -m a_stock_review.scheduler

# Claude Code Agent
/a-stock-review
```

## 功能

- 7大数据源: 东方财富、同花顺、新浪财经、雪球、开盘啦、韭研公社、淘股吧
- 真实API数据: 腾讯行情API + 东方财富API
- 智能分析: 市场情绪判断、连板梯队、板块轮动、风险提示
- 多MCP协同: browser采集 + filesystem保存 + github管理
- 交易日自动检测

## 日报模块

1. 市场概览 (四大指数 + 涨跌统计)
2. 板块表现 (涨跌幅Top10 + 轮动分析)
3. 连板梯队 (涨停板 + 晋级卡位)
4. 资金流向 (北向资金)
5. 龙虎榜
6. 要闻与公告
7. 社区热点

## 架构

```
a_stock_review/
├── sources.py      # 数据源配置
├── collector.py    # 数据采集 (API + browser MCP)
├── parser.py       # 数据解析
├── analyzer.py     # 智能分析
├── report.py       # Markdown日报生成
└── scheduler.py    # 调度器 + 交易日检测
```

## 首份日报

[2026-05-29 复盘日报](reports/2026-05-29/复盘日报.md)
