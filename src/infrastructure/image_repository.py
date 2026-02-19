import cv2
import numpy as np
import tkinter as tk
from tkinter import filedialog
from typing import Optional
from pathlib import Path


class ImageRepository:
    """Репозиторий для работы с изображениями"""
    
    @staticmethod
    def load(path: str) -> Optional[np.ndarray]:
        """Загрузить изображение из файла"""
        image = cv2.imread(path)
        return image if image is not None else None
    
    @staticmethod
    def resize(image: np.ndarray, width: int, height: int) -> np.ndarray:
        """Изменить размер изображения"""
        return cv2.resize(image, (width, height))
    
    @staticmethod
    def save(path: str, image: np.ndarray) -> bool:
        """Сохранить изображение в файл"""
        try:
            cv2.imwrite(path, image)
            return True
        except Exception:
            return False
    
    @staticmethod
    def select_file() -> Optional[str]:
        """Открыть диалог выбора файла"""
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
        return file_path if file_path else None
