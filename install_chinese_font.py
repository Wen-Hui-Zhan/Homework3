#!/usr/bin/env python3
"""
下載和安裝中文字體
"""

import os
import requests
import matplotlib.pyplot as plt
import matplotlib.font_manager as fm

def download_chinese_font():
    """下載中文字體"""
    try:
        # 使用 Google Fonts 的 Noto Sans CJK TC
        font_url = "https://fonts.gstatic.com/s/notosanstc/v36/-n-Fs2NZQPNBxhF-8qR1aHq5Qf8A1y.woff2"
        font_path = os.path.join(os.getcwd(), "NotoSansCJKTC-Regular.woff2")
        
        print("下載中文字體...")
        response = requests.get(font_url, stream=True)
        response.raise_for_status()
        
        with open(font_path, 'wb') as f:
            for chunk in response.iter_content(chunk_size=8192):
                f.write(chunk)
        
        print(f"字體已下載至: {font_path}")
        return font_path
        
    except Exception as e:
        print(f"下載字體失敗: {e}")
        return None

def install_font(font_path):
    """安裝字體到 matplotlib"""
    try:
        # 添加字體到 matplotlib
        fm.fontManager.addfont(font_path)
        
        # 設定字體
        font_prop = fm.FontProperties(fname=font_path)
        plt.rcParams['font.family'] = font_prop.get_name()
        plt.rcParams['axes.unicode_minus'] = False
        
        # 測試字體
        fig, ax = plt.subplots(figsize=(1, 1))
        ax.text(0.5, 0.5, '中文測試', fontproperties=font_prop, fontsize=20)
        plt.close(fig)
        
        print("✓ 中文字體安裝成功")
        return True
        
    except Exception as e:
        print(f"安裝字體失敗: {e}")
        return False

if __name__ == "__main__":
    font_path = download_chinese_font()
    if font_path:
        install_font(font_path)
