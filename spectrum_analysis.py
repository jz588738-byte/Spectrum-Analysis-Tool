import cv2
import numpy as np
import tkinter as tk
from tkinter import filedialog

root = tk.Tk()
root.withdraw()

def mouse_action(event, x, y, flags, param):
    img_copy = img.copy()
    dynamic_scale = max(img.shape[1] / 1500, 0.5)
    # 厚度也要根據圖片大小調整，大圖用厚一點
    thickness = max(int(dynamic_scale * 2), 1)

    if event == cv2.EVENT_MOUSEMOVE:
        cv2.circle(img_copy, (x, y), 5, (0, 225, 0), -1)

        b, g, r = img[y, x]
        text = f'R: {r}, G: {g}, B: {b}'
        cv2.putText(img_copy, text, (x + 15, y + 15), 
                    cv2.FONT_HERSHEY_SIMPLEX, dynamic_scale, (0, 0, 0), thickness + 3)
        cv2.putText(img_copy, text, (x + 15, y + 15), 
                    cv2.FONT_HERSHEY_SIMPLEX, dynamic_scale, (255, 255, 255), thickness)

        cv2.imshow('Spectrum Analysis', img_copy)


image_path = filedialog.askopenfilename(
    title='請選擇你的圖片',
    filetypes=[('Lmage files', '*.jpg *.png')]
)

if image_path:
    print(f'以選取檔案: {image_path}')

    raw_data = np.fromfile(image_path, dtype=np.uint8)
    img = cv2.imdecode(raw_data, cv2.IMREAD_COLOR)

    if img is not None:
        cv2.namedWindow('Spectrum Analysis', cv2.WINDOW_NORMAL)
        cv2.setWindowProperty('Spectrum Analysis', cv2.WND_PROP_ASPECT_RATIO, cv2.WINDOW_KEEPRATIO)
        cv2.setMouseCallback('Spectrum Analysis', mouse_action)
        cv2.imshow('Spectrum Analysis', img)
        cv2.waitKey(0)
        cv2.destroyAllWindows() 

else:
    print('沒有選擇圖片')
