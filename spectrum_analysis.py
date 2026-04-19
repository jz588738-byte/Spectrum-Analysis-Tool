import cv2
import numpy as np
import tkinter as tk
from tkinter import filedialog

root = tk.Tk()
root.withdraw()
#滑鼠的移動事件
def mouse_action(event, x, y, flags, param):
    global display_img, scale_ratio
    
    if event == cv2.EVENT_MOUSEMOVE:
        
        canvas = display_img.copy()  
        #計算滑鼠在原圖的座標
        real_x = int(x / scale_ratio)
        real_y = int(y / scale_ratio)

        real_x = min(real_x, img.shape[1] - 1)
        real_y = min(real_y, img.shape[0] - 1)
        

        dynamic_scale = max(display_img.shape[1] / 1500, 0.5)
        # 厚度也要根據圖片大小調整，大圖用厚一點
        thickness = max(int(dynamic_scale * 2), 1)

    
        cv2.circle(canvas, (x, y), 5, (0, 225, 0), -1)

        b, g, r = img[real_y, real_x ]
        text = f'R: {r}, G: {g}, B: {b}'
        cv2.putText(canvas, text, (x + 15, y + 15), 
                    cv2.FONT_HERSHEY_SIMPLEX, dynamic_scale, (0, 0, 0), thickness + 3)
        cv2.putText(canvas, text, (x + 15, y + 15), 
                    cv2.FONT_HERSHEY_SIMPLEX, dynamic_scale, (255, 255, 255), thickness)

        cv2.imshow('Spectrum Analysis', canvas)

#讓使用者選擇圖片
image_path = filedialog.askopenfilename(
    title='請選擇你的圖片',
    filetypes=[('Lmage files', '*.jpg *.png')]
)

if image_path:
    
    raw_data = np.fromfile(image_path, dtype=np.uint8)
    img = cv2.imdecode(raw_data, cv2.IMREAD_COLOR)

    max_height = 980

    h, w = img.shape[:2]
    #等比縮小圖片
    scale_ratio = max_height/ h if h > max_height else 1.0

    display_img = cv2.resize(img, (int(w * scale_ratio), int(h * scale_ratio)))
    
    if img is not None:
        cv2.namedWindow('Spectrum Analysis', cv2.WINDOW_AUTOSIZE)
        cv2.setMouseCallback('Spectrum Analysis', mouse_action)
        cv2.imshow('Spectrum Analysis', img)
        cv2.waitKey(0)
        cv2.destroyAllWindows() 
