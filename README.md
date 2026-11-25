服務壞了
    ↓
docker ps

容器活著？
    ↓
docker logs

錯在哪？
    ↓
curl API

API正常？
    ↓
找到問題

## 推上GIT

git init
git add .
git commit -m "Initial ETF Monitor"     #"版本名"


##  反正就是一直補觀念 哪都放一點
PostgreSQL = 資料庫
FastAPI = API
n8n = 自動化
Docker = 部署環境
GitHub = 原始碼管理


## 推git hub

git remote set-url origin https://github.com/lun-7055/ETF01.git
git remote -v

#origin  https://github.com/lun-7055/ETF01.git (fetch)
#origin  https://github.com/lun-7055/ETF01.git (push)

成功後

git commit -m "init ETF01"
git branch -M main
git push -u origin main

終端機回傳 branch 'main' set up to track 'origin/main'

# Images           不想被上傳的放.gitignore  
image.jpg 







## 建立映像檔

在專案根目錄：

PowerShell
docker compose build

## 成功會看到：

Plain Text
Successfully built
## 啟動
PowerShell
docker compose up -d
 

## 看到：

Plain Text
Creating stock-monitor ... done
## 檢查
PowerShell
docker ps

## 應該會看到：

Plain Text
stock-monitor
0.0.0.0:8000->8000/tcp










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