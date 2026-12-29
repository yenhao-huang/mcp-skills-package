---
name: hw-survey
description: 調查 GPU、CPU 或加速器的硬體架構，附架構圖及上一代同級產品比較。適用於「調查 L40」或「L40 跟上一代架構差在哪」等請求。
---

# Hardware survey

## Workflow

1. 確認型號、晶片代號與架構世代。從原廠白皮書或規格表找出上一代同級產品，簡述配對依據。若無直接前代，標明比較對象及限制。
2. 在回答中展示整體晶片和核心內部架構圖（GPU 用 SM 或 CU），各附來源連結、頁碼或圖號。原圖無法展示時，依已核實的資料畫簡短文字方塊圖，標成示意圖。若引用完整晶片圖，註明該型號實際啟用的單元數。
3. 用一張短表比較前代與本代的運算單元、快取、記憶體容量及頻寬。區分每核心與全晶片數值，核對單位。用一兩句解釋最重要的變化如何影響使用者的工作負載，避免把峰值規格當成實測加速。
4. 交付前核對圖、表與型號一致。若追蹤進度，依 [狀態規則](references/rules/state-rules.md) 在 STATE.md 記錄型號、圖源與比較依據。

## L40 架構圖範例

下圖依 NVIDIA Ada 白皮書重繪。調查其他型號時，請換成對應架構與規格。

**整體晶片**　[圖 1](https://images.nvidia.com/aem-dam/Solutions/geforce/ada/nvidia-ada-gpu-architecture.pdf#page=7) 顯示完整 AD102 的 144 個 SM。依[附錄 C 表 4](https://images.nvidia.com/aem-dam/Solutions/geforce/ada/nvidia-ada-gpu-architecture.pdf#page=37)，L40 啟用 142 個，上一代 A40 為 84 個。

![L40 使用的 AD102 完整晶片配置示意圖](references/templates/L40-GPU.svg)

**單一 SM**　[圖 5](https://images.nvidia.com/aem-dam/Solutions/geforce/ada/nvidia-ada-gpu-architecture.pdf#page=11) 顯示 Ada SM 的四個運算分區與共用的 L1 快取及共享記憶體。

![Ada SM 內部架構示意圖](references/templates/L40-SM.svg)
