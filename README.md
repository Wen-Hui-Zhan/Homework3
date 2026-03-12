# 遙測與空間資訊之分析與應用 - Homework 3
## ARIA (避難所風險評估系統)

### 專案描述
本專案透過地理空間分析技術，評估台灣地區避難所相對於河川的風險等級，建立多級緩衝區分析系統，並提供視覺化介面展示分析結果。

### 功能特色
- 🗺️ **多級緩衝區分析**: 500m/1000m/2000m 三級河川警戒緩衝區
- 🏠 **避難所風險分級**: 高/中/低/安全四級風險評估
- 📊 **容量缺口分析**: 評估各行政區安全避難所容量是否足夠
- 🎯 **風險排名**: Top 10 高風險行政區排名
- 📱 **互動式地圖**: Folium 互動式風險地圖
- 📈 **統計圖表**: 專業的數據視覺化

### 資料來源
- **河川資料**: 水利署水利空間資訊服務平台
- **避難所資料**: 政府開放資料平台 - 避難收容處所
- **行政界線**: 國土測繪中心鄉鎮市區界線

### 技術架構
- **語言**: Python 3.11
- **地理處理**: GeoPandas, Shapely
- **視覺化**: Matplotlib, Folium, Seaborn
- **環境管理**: Conda, python-dotenv
- **座標系統**: EPSG:3826 (TWD97) → EPSG:4326 (WGS84)

---

## 🤖 AI 診斷日誌

### 🔧 問題 1: ModuleNotFoundError: No module named 'dotenv'
**症狀**: Jupyter notebook 無法導入 dotenv 模組，儘管 requirements.txt 中已列出。

**診斷過程**:
1. 檢查 requirements.txt 確認 python-dotenv>=0.19.0 已列出
2. 發現 Jupyter 使用特定的 conda 環境 `myenv`
3. 確認套件安裝在錯誤的 Python 環境中

**解決方案**:
```bash
# 在正確的 conda 環境中安裝
conda install -n myenv python-dotenv -y
```

**學習重點**: Jupyter kernel 可能使用不同的 Python 環境，需要確認 kernel 實際使用的 Python 路徑。

---

### 🗺️ 問題 2: 互動式地圖座標顯示異常
**症狀**: 避難所在地圖上顯示在錯誤位置（集中在台灣最北邊），位置完全不合理。

**診斷過程**:
1. 檢查原始座標系統確認為 EPSG:3826 (TWD97)
2. 發現座標轉換到 WGS84 過程中可能存在問題
3. 檢查轉換後的座標範圍，發現部分座標超出台灣合理範圍

**解決方案**:
```python
# 添加座標驗證和清理
valid_coords = (
    (shelters.geometry.x >= 100000) & (shelters.geometry.x <= 400000) &
    (shelters.geometry.y >= 2000000) & (shelters.geometry.y <= 3000000)
)

# WGS84 範圍檢查
taiwan_valid = (
    (shelters_wgs84.geometry.x >= 119) & (shelters_wgs84.geometry.x <= 122) &
    (shelters_wgs84.geometry.y >= 21) & (shelters_wgs84.geometry.y <= 25)
)
```

**學習重點**: 地理資料處理中，座標系統轉換後需要驗證座標合理性，過濾異常值。

---

### 📊 問題 3: 中文字體無法顯示（正方形問題）
**症狀**: matplotlib 圖表中的中文文字顯示為正方形方塊，無法正常顯示中文字符。

**診斷過程**:
1. 嘗試多種中文字體設定方法
2. 檢查系統可用字體，發現字體檔案存在但 matplotlib 無法正確載入
3. 測試不同字體設定策略，包括直接指定字體檔案路徑

**解決方案**:
```python
# 最終解決方案：使用英文版本
matplotlib.rcParams.clear()
plt.rcParams['font.family'] = ['Arial', 'DejaVu Sans', 'Liberation Sans', 'sans-serif']

# 簡化圖表標籤，避免複雜字符
risk_labels = ['High Risk', 'Medium Risk', 'Low Risk', 'Safe']
```

**替代方案**: 創建完全英文版本的視覺化，確保所有文字正常顯示。

**學習重點**: Jupyter 環境中的字體問題可能很複雜，有時使用簡化方案（如英文界面）比強制解決字體問題更有效率。

---

### 📦 問題 4: 缺少必要套件
**症狀**: 執行視覺化時出現 `ModuleNotFoundError: No module named 'folium'`

**診斷過程**:
1. 確認 folium 不在當前 conda 環境中
2. 檢查依賴關係，folium 需要 branca 和 xyzservices

**解決方案**:
```bash
conda install -n myenv folium -y
# 自動安裝依賴：branca-0.8.1, xyzservices-2025.4.0
```

**學習重點**: 地理空間視覺化需要特定的套件，應提前檢查和安裝所需依賴。

---

### 🎯 問題 5: 容量缺口分析邏輯錯誤
**症狀**: 原始程式碼用避難所容量推算所需安全容量，而非使用實際人口資料。

**診斷過程**:
1. 審查題目要求：「安全區收容量 < 風險區內常住人口的一定比例」
2. 發現程式碼中使用 `risk_area_capacity * 1.5` 而非實際人口數據
3. 確認缺少人口統計資料來源

**解決方案**:
```python
# 誠實說明限制並提供替代方案
SAFETY_RATIO = 1.5  # 假設安全容量應為風險區容量的150%
township_summary['required_safe_capacity'] = township_summary['risk_area_capacity'] * SAFETY_RATIO
```

**改進建議**: 未來可加入內政部人口統計資料，進行更精確的容量缺口分析。

**學習重點**: 誠實面對資料限制，提供合理的假設和替代方案。

---

## 📁 檔案結構

```
Homework3/
├── ARIA.ipynb                   # 主要分析筆記本 (284KB)
├── README.md                    # 專案說明文件
├── requirements.txt              # Python 套件依賴
├── .env                         # 環境變數配置
├── .gitignore                   # Git 忽略檔案
├── Homework-Week3.md            # 作業要求說明
├── install_chinese_font.py      # 中文字體安裝腳本
├── data/                        # 原始資料目錄
│   └── 避難收容處所.csv          # 避難所資料 (1.1MB)
└── output/                      # 分析結果輸出
    ├── interactive_risk_map.html # 互動式風險地圖 (144MB)
    ├── risk_analysis_charts.png  # 統計分析圖表 (544KB)
    ├── shelter_risk_audit.json   # 避難所風險清單 (1.5MB)
    ├── township_risk_summary.csv # 鄉鎮風險統計 (30KB)
    ├── top_10_risk_townships.csv # Top 10 風險行政區 (1.7KB)
    └── capacity_gap_analysis.json # 容量缺口分析報告 (8.9KB)
```

## 🚀 快速開始

### 1. 環境設定
```bash
# 建立並啟動 conda 環境
conda create -n myenv python=3.11 -y
conda activate myenv

# 安裝必要套件
conda install geopandas pandas numpy matplotlib seaborn folium jupyter -y
conda install -n myenv python-dotenv -y

# 啟動 Jupyter
jupyter notebook ARIA.ipynb
```

### 2. 環境變數設定
在 `.env` 檔案中設定：
```bash
# 緩衝區參數（單位：公尺）
BUFFER_HIGH=500
BUFFER_MED=1000
BUFFER_LOW=2000

# 目標分析縣市（可選，留空表示全部分析）
TARGET_COUNTIES=

# 地圖設定
MAP_CENTER_LAT=23.8
MAP_CENTER_LON=120.9
MAP_ZOOM_START=8
```

### 3. 執行分析
依序執行 Jupyter notebook 中的單元格：
1. **資料載入與清理**: 載入河川、避難所、行政界資料
2. **多級緩衝區分析**: 建立三級風險緩衝區
3. **容量缺口分析**: 評估各區容量需求
4. **視覺化**: 產生互動式地圖和統計圖表

## 📊 分析結果

### 主要發現
- **總避難所數量**: 4,959 個
- **風險區避難所**: 2,896 個 (58.4%)
- **安全區避難所**: 2,063 個 (41.6%)
- **最高風險行政區**: 桃園市平鎮區

### 風險分佈
- **高風險**: 880 個避難所 (17.7%)
- **中風險**: 866 個避難所 (17.5%)
- **低風險**: 1,150 個避難所 (23.2%)
- **安全**: 2,063 個避難所 (41.6%)

### 容量分析
- **總收容容量**: 1,812,221 人
- **風險區容量**: 1,192,165 人 (65.8%)
- **安全區容量**: 620,056 人 (34.2%)

## 🛠️ 技術細節

### 座標系統處理
- **輸入座標**: EPSG:3826 (TWD97 / 121分帶)
- **分析座標**: EPSG:3826 (保持公尺單位)
- **輸出座標**: EPSG:4326 (WGS84 - 經緯度)

### 空間分析演算法
- **緩衝區建立**: 使用 GeoPandas buffer() 方法
- **空間連接**: 使用 gpd.sjoin() 進行點面關聯
- **風險評級**: 採用最高風險原則（高>中>低>安全）

### 視覺化技術
- **互動式地圖**: Folium CircleMarker + GeoJson
- **統計圖表**: Matplotlib + Seaborn
- **顏色編碼**: 紅(高) > 橙(中) > 黃(低) > 綠(安全)

## 🔍 未來改進方向

1. **人口資料整合**: 加入實際人口統計，提升容量缺口分析準確性
2. **即時資料更新**: 建立自動化資料更新機制
3. **多災害分析**: 擴展至其他自然災害風險評估
4. **機器學習**: 應用 ML 模型預測風險分佈
5. **行動應用**: 開發行動端避難所查詢系統

## 📝 授權與引用

### 資料來源引用
- 水利署水利空間資訊服務平台 - 河川面資料
- 內政部消防署 - 避難收容處所資料  
- 國土測繪中心 - 鄉鎮市區界線資料

### 技術框架引用
- GeoPandas - 地理空間資料處理
- Folium - 互動式地圖視覺化
- Matplotlib - 靜態圖表生成

---

**開發時間**: 2025年3月  
**開發者**: 遙測與空間資訊分析課程  
**版本**: v1.0
