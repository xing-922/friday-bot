# 星期五

星河做的 Discord 機器人。管理、log、等級、精選牆、統計排行、客服單、追蹤、抽獎與跨服音效版，一個 `/manage` 面板全部設定，不用背一堆指令。

- **文檔網站**：https://xing-922.github.io/friday-bot/
- **邀請星期五**：https://discord.com/oauth2/authorize?client_id=1580559920116273218&permissions=10327144525022&scope=bot%20applications.commands
- **支援伺服器**：https://discord.gg/C2GWaxe9Wg
- **開發者主頁**：https://xing-922.github.io/

## 功能

- **管理**
  - `/manage` 管理面板：身份組、反應身份組、歡迎／離開／加成、自動回覆、定時訊息、權限授權、語音房、客服單等
  - `/clear`、`/timeout`、`/kick`、`/ban`、`/giveaway`
  - 蜜罐防詐騙、連結修復、置底／自動發布
- **紀錄**
  - log／modlog：訊息刪改、成員進出、身份組與頻道變更等
  - `/history` 查看頻道被刪的訊息（管理員限定）
  - `/info`、`/user_info` 查看伺服器、身份組與用戶資訊
- **等級與排行**
  - 訊息／語音等級分開計算，`/level` 看進度與排行榜
  - `/top` 訊息／語音排行，可選時間範圍與單一頻道
  - `/emoji_count` 表情／貼圖使用次數統計與排行
- **工具**
  - 精選牆：記錄被標記的訊息，原訊息編輯會跟著更新
  - X／YouTube 追蹤：有新貼文或影片自動發到指定頻道
  - `/sound` 跨服音效版：一則面板播放各伺服器音效
  - `/memo` 備忘錄、`/timer` 計時器、長按訊息選單

完整指令說明見文檔網站。

## 這個倉庫放什麼

文檔網站本體（`index.html`）與圖示、PWA 設定。機器人程式不在這個倉庫。
