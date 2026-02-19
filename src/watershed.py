# -*- coding: utf-8 -*-
"""
WATERSHED СЕГМЕНТАЦИЯ - ИСПРАВЛЕННАЯ ВЕРСИЯ
"""

import cv2
import numpy as np
import tkinter as tk
from tkinter import filedialog

# Глобальные переменные
mouse_pressed = False
prev_point = (-1, -1)
mask = None
img = None
img_copy = None

def rgb_random():
    return np.random.randint(0, 255, size=3, dtype=np.uint8)

def on_mouse_callback(event, x, y, flags, param):
    """Обработчик событий мыши"""
    global mouse_pressed, prev_point, mask, img
    
    if event == cv2.EVENT_LBUTTONDOWN:
        mouse_pressed = True
        prev_point = (x, y)
        
    elif event == cv2.EVENT_LBUTTONUP:
        mouse_pressed = False
        prev_point = (-1, -1)
        
    elif event == cv2.EVENT_MOUSEMOVE:
        if mouse_pressed and prev_point != (-1, -1):
            pt = (x, y)
            cv2.line(mask, prev_point, pt, 255, 5, cv2.LINE_8)
            cv2.line(img, prev_point, pt, (255, 255, 255), 5, cv2.LINE_8)
            cv2.imshow("img", img)
            prev_point = pt

def segment_image():
    """Запуск алгоритма сегментации"""
    global img, img_copy, mask
    
    print("🔄 Запуск watershed...")
    
    contours, hierarchy = cv2.findContours(
        mask, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE
    )
    
    if len(contours) == 0:
        print("❌ Нарисуйте маркеры перед сегментацией!")
        return
    
    print(f"✅ Найдено контуров: {len(contours)}")
    
    markers = np.zeros((img.shape[0], img.shape[1]), dtype=np.int32)
    color = 1
    
    for i in range(len(contours)):
        cv2.drawContours(markers, contours, i, color, 2, cv2.LINE_8, hierarchy, 0)
        color += 1
    
    img_gray = cv2.cvtColor(img_copy, cv2.COLOR_BGR2GRAY)
    color_tab = [rgb_random() for _ in range(len(contours))]
    
    wmarkers = cv2.watershed(img_copy.copy(), markers)
    
    wshed = np.zeros_like(img)
    for i in range(img.shape[0]):
        for j in range(img.shape[1]):
            index = wmarkers[i, j]
            if index == -1:
                wshed[i, j] = [255, 255, 255]
            elif index > 0:
                # ✅ ИСПРАВЛЕНИЕ: используем np.array вместо списка
                gray_value = np.array([img_gray[i, j]] * 3, dtype=np.float32)
                wshed[i, j] = (0.5 * color_tab[index-1] + 0.5 * gray_value).astype(np.uint8)
            else:
                wshed[i, j] = img[i, j]
    
    cv2.imshow('Result', wshed)
    print("✨ Сегментация завершена!")

def select_image():
    """Открытие диалога выбора файла"""
    root = tk.Tk()
    root.withdraw()
    root.attributes('-topmost', True)
    
    file_path = filedialog.askopenfilename(
        title="Выберите изображение",
        filetypes=[
            ("Изображения", "*.jpg *.jpeg *.png *.bmp *.tif *.tiff"),
            ("Все файлы", "*.*")
        ]
    )
    
    root.destroy()
    return file_path

# ============================================================
# ОСНОВНАЯ ПРОГРАММА
# ============================================================

print("="*50)
print("WATERSHED СЕГМЕНТАЦИЯ")
print("="*50)

print("📁 Откроется окно выбора файла...")
filename = select_image()

if not filename:
    print("❌ Файл не выбран. Выход.")
    exit()

print(f"✅ Загружено: {filename}")

img = cv2.imread(filename)
if img is None:
    print("❌ Ошибка загрузки изображения!")
    exit()

img = cv2.resize(img, (600, 400))
img_copy = np.copy(img)
mask = np.zeros(shape=(img.shape[0], img.shape[1]), dtype=np.uint8)

cv2.imshow('img', img)
cv2.setMouseCallback("img", on_mouse_callback)

print("\n📌 ИНСТРУКЦИЯ:")
print("  🖱️ ЛКМ + Драг — рисовать маркеры")
print("  [R] — сбросить маркеры")
print("  [SPACE] — сегментировать")
print("  [ESC] — выход\n")

while True:
    c = cv2.waitKey(1) & 0xFF
    
    if c == 27:  # ESC
        print("👋 Выход...")
        break
        
    elif c == ord('r'):  # R - Reset
        mask = np.zeros(shape=(img.shape[0], img.shape[1]), dtype=np.uint8)
        img = np.copy(img_copy)
        cv2.imshow('img', img)
        print("🔄 Маркеры сброшены")
        
    elif c == 32:  # SPACE - Segment
        segment_image()

cv2.destroyAllWindows()
