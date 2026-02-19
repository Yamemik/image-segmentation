import cv2
from typing import Callable

import numpy as np


class OpenCVAdapter:
    """Адаптер для работы с OpenCV"""
    
    @staticmethod
    def create_window(name: str):
        """Создать окно"""
        cv2.namedWindow(name, cv2.WINDOW_NORMAL)
    
    @staticmethod
    def show_image(name: str, image: np.ndarray):
        """Отобразить изображение"""
        cv2.imshow(name, image)
    
    @staticmethod
    def set_mouse_callback(window_name: str, callback: Callable):
        """Установить обработчик мыши"""
        cv2.setMouseCallback(window_name, callback)
    
    @staticmethod
    def wait_key(delay: int = 1) -> int:
        """Ждать нажатие клавиши"""
        return cv2.waitKey(delay) & 0xFF
    
    @staticmethod
    def destroy_all_windows():
        """Закрыть все окна"""
        cv2.destroyAllWindows()
    
    @staticmethod
    def destroy_window(name: str):
        """Закрыть конкретное окно"""
        cv2.destroyWindow(name)
    