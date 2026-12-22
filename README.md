```text
┌────────────┐
│   Docker   │
└─────┬──────┘
      │
      ▼
┌──────────────────────┐
│      FastAPI         │
│ ETF Monitoring API   │
└─────────┬────────────┘
          │
          ├───────────────┐
          │               │
          ▼               ▼
┌────────────────┐  ┌────────────────┐
│   yfinance     │  │  Target Rules  │
│ Yahoo Finance  │  │ Alert Engine   │
└────────────────┘  └───────┬────────┘
                             │
                             ▼
                     ┌─────────────┐
                     │ Telegram    │
                     │ Notification│
                     └─────────────┘

          ▲
          │
┌─────────┴──────────┐
│       n8n          │
│ Daily Scheduler    │
└────────────────────┘
```

ETF Monitoring System

技術：
- Python
- FastAPI
- Docker
- n8n
- Telegram Bot

功能：
- ETF價格監控
- MA20分析
- BUY/SELL訊號
- 目標價通知
- 每日自動推播

架構圖
(你的流程圖)

部署方式
docker build
docker run

使用方式
/check



## 還沒結束  再來要再搞  多少買多少賣的通知  
