import cv2
import numpy as np
from typing import Optional, List


class WatershedService:
    """Сервис сегментации изображений"""
    
    @staticmethod
    def find_contours(mask: np.ndarray) -> List:
        """Найти контуры на маске"""
        contours, hierarchy = cv2.findContours(
            mask,
            cv2.RETR_TREE,
            cv2.CHAIN_APPROX_SIMPLE
        )
        return contours, hierarchy
    
    @staticmethod
    def create_markers(contours: List, hierarchy, 
                       width: int, height: int) -> np.ndarray:
        """Создать маркеры для watershed"""
        markers = np.zeros((height, width), dtype=np.int32)
        for i, contour in enumerate(contours, 1):
            cv2.drawContours(markers, [contour], -1, i, 2, 
                           cv2.LINE_8, hierarchy, 0)
        return markers
    
    @staticmethod
    def generate_colors(count: int) -> List[np.ndarray]:
        """Сгенерировать случайные цвета для сегментов"""
        np.random.seed(42)
        return [np.random.randint(0, 255, 3, dtype=np.uint8) 
                for _ in range(count)]
    
    @staticmethod
    def segment(image: np.ndarray, markers: np.ndarray, 
                colors: List[np.ndarray]) -> np.ndarray:
        """Выполнить сегментацию watershed"""
        img_gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        wmarkers = cv2.watershed(image.copy(), markers)
        
        result = np.zeros_like(image)
        for i in range(image.shape[0]):
            for j in range(image.shape[1]):
                index = wmarkers[i, j]
                if index == -1:
                    result[i, j] = [255, 255, 255]
                elif index > 0:
                    gray_value = np.array([img_gray[i, j]] * 3, dtype=np.float32)
                    result[i, j] = (0.5 * colors[index-1] + 
                                   0.5 * gray_value).astype(np.uint8)
                else:
                    result[i, j] = image[i, j]
        
        return result
    
    @classmethod
    def process(cls, image: np.ndarray, mask: np.ndarray) -> Optional[np.ndarray]:
        """Полный процесс сегментации"""
        contours, hierarchy = cls.find_contours(mask)
        
        if len(contours) == 0:
            return None
        
        markers = cls.create_markers(contours, hierarchy, 
                                     mask.shape[1], mask.shape[0])
        colors = cls.generate_colors(len(contours))
        result = cls.segment(image, markers, colors)
        
        return result
