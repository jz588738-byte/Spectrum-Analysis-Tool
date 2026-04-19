import cv2
import numpy as np
import tkinter as tk
from tkinter import filedialog
import matplotlib.pyplot as plt

root = tk.Tk()
root.withdraw()

# 滑鼠的移動事件：即時顯示 RGB
def mouse_action(event, x, y, flags, param):
    global display_img, scale_ratio, img
    if event == cv2.EVENT_MOUSEMOVE:
        canvas = display_img.copy()  
        real_x = int(x / scale_ratio)
        real_y = int(y / scale_ratio)

        # 防呆：確保座標在原圖範圍內
        real_x = min(real_x, img.shape[1] - 1)
        real_y = min(real_y, img.shape[0] - 1)

        dynamic_scale = max(display_img.shape[1] / 1500, 0.5)
        thickness = max(int(dynamic_scale * 2), 1)

        cv2.circle(canvas, (x, y), 5, (0, 255, 0), -1)

        b, g, r = img[real_y, real_x]
        text = f'R: {r}, G: {g}, B: {b}'
        # 畫文字陰影（黑色背景）
        cv2.putText(canvas, text, (x + 15, y + 15), 
                    cv2.FONT_HERSHEY_SIMPLEX, dynamic_scale, (0, 0, 0), thickness + 3)
        # 畫白色文字
        cv2.putText(canvas, text, (x + 15, y + 15), 
                    cv2.FONT_HERSHEY_SIMPLEX, dynamic_scale, (255, 255, 255), thickness)

        cv2.imshow('Spectrum Analysis', canvas)

# 讓使用者選擇圖片
image_path = filedialog.askopenfilename(
    title='請選擇你的圖片',
    filetypes=[('Image files', '*.jpg *.png')]
)

if image_path:
    raw_data = np.fromfile(image_path, dtype=np.uint8)
    img = cv2.imdecode(raw_data, cv2.IMREAD_COLOR)

    if img is not None:
        max_height = 980
        h, w = img.shape[:2]
        scale_ratio = max_height / h if h > max_height else 1.0
        display_img = cv2.resize(img, (int(w * scale_ratio), int(h * scale_ratio)))
        
        win_name = 'Spectrum Analysis'
        cv2.namedWindow(win_name, cv2.WINDOW_AUTOSIZE)
        
        # 先啟動即時 RGB 偵測
        cv2.setMouseCallback(win_name, mouse_action)
        
        # 顯示縮放後的圖 (重要：不是 img)
        cv2.imshow(win_name, display_img)
        
        print("請在圖片上拉出光譜區域，拉完後按 Enter 鍵確認...")
        roi_coords = cv2.selectROI(win_name, display_img, showCrosshair=True, fromCenter=False)
        
        x, y, w, h = roi_coords
        
        if w > 0 and h > 0:
            # 座標轉換回原圖
            real_x, real_y = int(x / scale_ratio), int(y / scale_ratio)
            real_w, real_h = int(w / scale_ratio), int(h / scale_ratio)
            
            # 裁切原圖
            full_res_roi = img[real_y:real_y+real_h, real_x:real_x+real_w]
            cv2.imshow("Selected Data (Close to show plot)", full_res_roi)

            # --- 數據處理 ---
            b_channel, g_channel, r_channel = cv2.split(full_res_roi)
            r_profile = np.mean(r_channel, axis=1)
            g_profile = np.mean(g_channel, axis=1)
            b_profile = np.mean(b_channel, axis=1)

            # --- 繪圖 ---
            plt.figure(figsize=(10, 6))
            plt.plot(r_profile, color='red', label='Red Channel')
            plt.plot(g_profile, color='green', label='Green Channel')
            plt.plot(b_profile, color='blue', label='Blue Channel')
            #計算總強度
            gray_roi = cv2.cvtColor(full_res_roi, cv2.COLOR_BGR2GRAY)
            gray_profile = np.mean(gray_roi, axis=1)
            plt.plot(gray_profile, color='black', linestyle='--', label='Total Intensity', alpha=0.3)

            plt.title("LED Spectrum Analysis Results")
            plt.xlabel("Pixel Position (Vertical)")
            plt.ylabel("Intensity (0-255)")
            plt.legend()
            plt.grid(True)
            
            # 關鍵：這行會跳出 Matplotlib 視窗
            plt.show() 

        cv2.destroyAllWindows()