---
name: tft-replay
description: 按週整理聯盟戰棋（TFT／雲頂之弈）直播回放，製作依實況主、日期、對局瀏覽的 HTML 圖冊。
---

## Workflow

每週（週一至週日）製作一份 HTML，標示起訖日期，跨週分檔。所有實況主共用[幻滅範例](references/templates/example.html)的樣式、導覽與單局版型，保留範例原檔。

以當週週一日期（`YYYY-MM-DD`）為 `<date>`。首頁存於 `output/<date>/index.html`，影片、截圖等素材存於 `output/<date>/src/`，HTML 使用 `./src/` 相對路徑引用。

1. 讀取 `STATE.md` 及 `references/rules/` 的狀態、檔案與環境規則。確認週期、時區和實況主，按下表逐日查核。YouTube 逐支依[取片與驗證流程](reference/bugs/youtube-replay.md)檢查。區分跨日、未開台和未找到公開存檔，附查核依據。
2. 依 CN、TW、JP、VN、NA 分區選實況主 → 選直播日期 → 選對局（附名次）→ 查看單局詳情。每層可返回上一步。
3. 不推估。逐局核實起訖、本人視角、名次、場地與三次海克斯最終選擇。每次附選項出現到選定的影片，保留刷新與切換棋盤的過程。附選定前畫面及鎖定動畫或已選清單。時間軸與游標只供定位。
4. 從原片擷取 852 × 480 的 2-5、4-5、5-1、結束陣容截圖，可放大並跳回原片。核對回合，排除觀戰、選秀和轉場。本人確實空場時保留畫面並註明。低解析預覽標明原尺寸。
5. 分列原片缺錄、未進入回合與尚未核實，未核實的素材不計入已確認局數。用 Chrome 測試導覽、播放、放大及原片連結。三位審查者獨立檢查完整性及無回放原因，全數同意才驗收。在 `STATE.md` 記錄輸出路徑、局數、缺漏、測試及審查結果。

## 實況主與優先來源

| 地區 | 實況主（別名） | 回放來源 |
|---|---|---|
| CN | 幻滅、紅蓮、迅哥 | [Bilibili 回放小能手](https://space.bilibili.com/15110866?spm_id_from=333.337.search-card.all.click)，按實況主篩選 |
| CN | 倉山負雪 | Bilibili 搜尋「仓山负雪 直播回放」 |
| TW | ironbogg（ironbpgg） | [Twitch](https://www.twitch.tv/ironbogg) |
| TW | 拿鐵（絕世拿鐵） | [Twitch](https://www.twitch.tv/jazlatte) |
| TW | 不能沒有你 | [Twitch](https://www.twitch.tv/withoutyou1030) |
| TW | 天晴（Haruru） | [Twitch](https://www.twitch.tv/harurutft) |
| TW | terry | [Twitch](https://www.twitch.tv/terrytft) |
| TW | K 寶寶（K寶寶） | [Twitch](https://www.twitch.tv/kbaobao) |
| JP | title | [Twitch](https://www.twitch.tv/title_tft) |
| JP | summertimer | [Twitch](https://www.twitch.tv/summertimerrr) |
| VN | yby1 | [YouTube](https://www.youtube.com/@YBY1TFT) |
| VN | GD Royal | [YouTube](https://www.youtube.com/@RoyalTFT) |
| NA | dishsoap | [Twitch](https://www.twitch.tv/dishsoap) |
