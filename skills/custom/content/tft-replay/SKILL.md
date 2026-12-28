---
name: tft-replay
description: 按週整理聯盟戰棋（TFT／雲頂之弈）直播回放，製作依實況主、日期、對局瀏覽的 HTML 圖冊。
---

## Workflow

每週（週一至週日）製作一份 HTML，標示起訖日期，彙整該週所有選定實況主的對局。跨週分檔。單局詳情沿用[範例](references/templates/example.html)，保留原檔。

以當週週一日期（`YYYY-MM-DD`）為 `<date>`。首頁存於 `output/<date>/index.html`，影片、截圖等素材存於 `output/<date>/src/`，HTML 使用 `./src/` 相對路徑引用。

1. 讀取 `STATE.md` 和 `references/rules/` 下的 `state-rules.md`、`filetree.md`、`env.md`，確認日期範圍、時區和實況主。依下表查找回放並核對玩家視角。
2. 首頁選實況主 → 選該實況主的直播日期 → 選當日對局（附名次）→ 查看單局詳情。每層可返回上一步。
3. 列出名次、場地、三次海克斯最終選擇。每次可點播從選項出現到選定的影片，保留刷新與切換棋盤的過程。
4. 附 2-5、4-5、5-1、結束的清晰陣容截圖，可放大並跳回原片。
5. 用已選清單或圖示核對，標明推測、缺片與觀戰視角。用 Chrome 測試導覽、選牌播放、圖片放大與原片連結，在 `STATE.md` 記錄輸出路徑、局數、缺漏及測試結果。

## 實況主與優先來源

| 地區 | 實況主（別名） | 回放來源 |
|---|---|---|
| 中國 | 幻滅、紅蓮、迅哥 | [Bilibili 回放小能手](https://space.bilibili.com/15110866?spm_id_from=333.337.search-card.all.click)，按實況主篩選 |
| 中國 | 倉山負雪 | Bilibili 搜尋「仓山负雪 直播回放」 |
| 台灣 | ironbogg（ironbpgg） | [Twitch](https://www.twitch.tv/ironbogg) |
| 台灣 | 拿鐵（絕世拿鐵） | [Twitch](https://www.twitch.tv/jazlatte) |
| 台灣 | 不能沒有你 | [Twitch](https://www.twitch.tv/withoutyou1030) |
| 台灣 | 天晴（Haruru） | [Twitch](https://www.twitch.tv/harurutft) |
| 台灣 | terry | [Twitch](https://www.twitch.tv/terrytft) |
| 台灣 | K 寶寶（K寶寶） | [Twitch](https://www.twitch.tv/kbaobao) |
| 日本 | title | [Twitch](https://www.twitch.tv/title_tft) |
| 日本 | summertimer | [Twitch](https://www.twitch.tv/summertimerrr) |
| 越南 | yby1 | [YouTube](https://www.youtube.com/@YBY1TFT) |
| 越南 | GD Royal | [YouTube](https://www.youtube.com/@RoyalTFT) |
| 美國 | dishsoap | [Twitch](https://www.twitch.tv/dishsoap) |
