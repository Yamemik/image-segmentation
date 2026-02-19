import numpy as np
from dataclasses import dataclass, field


@dataclass
class ImageSegment:
    """Сущность изображения с маской маркеров"""
    original: np.ndarray
    current: np.ndarray
    mask: np.ndarray
    width: int
    height: int
    
    @classmethod
    def create(cls, image: np.ndarray) -> 'ImageSegment':
        height, width = image.shape[:2]
        mask = np.zeros((height, width), dtype=np.uint8)
        return cls(
            original=image.copy(),
            current=image.copy(),
            mask=mask,
            width=width,
            height=height
        )
    
    def reset(self):
        """Сбросить изображение и маску"""
        self.current = self.original.copy()
        self.mask = np.zeros((self.height, self.width), dtype=np.uint8)
    
    def draw_line(self, pt1: tuple, pt2: tuple, brush_size: int = 5):
        """Нарисовать линию на маске и текущем изображении"""
        import cv2
        cv2.line(self.mask, pt1, pt2, 255, brush_size, cv2.LINE_8)
        cv2.line(self.current, pt1, pt2, (255, 255, 255), brush_size, cv2.LINE_8)
        