import cv2
from typing import Optional, Callable
from src.domain.entities.image_segment import ImageSegment
from src.domain.services.watershed_service import WatershedService
from src.infrastructure.opencv_adapter import OpenCVAdapter
from src.config.settings import settings


class SegmentationGUI:
    """Класс управления интерфейсом"""
    
    def __init__(self, image_segment: ImageSegment):
        self.image_segment = image_segment
        self.mouse_pressed = False
        self.prev_point = (-1, -1)
        self.is_running = True
        
        OpenCVAdapter.create_window(settings.WINDOW_NAME)
        OpenCVAdapter.set_mouse_callback(
            settings.WINDOW_NAME, 
            self._on_mouse_callback
        )
    
    def _on_mouse_callback(self, event, x, y, flags, param):
        """Обработчик событий мыши"""
        if event == cv2.EVENT_LBUTTONDOWN:
            self.mouse_pressed = True
            self.prev_point = (x, y)
            
        elif event == cv2.EVENT_LBUTTONUP:
            self.mouse_pressed = False
            self.prev_point = (-1, -1)
            
        elif event == cv2.EVENT_MOUSEMOVE:
            if self.mouse_pressed and self.prev_point != (-1, -1):
                pt = (x, y)
                self.image_segment.draw_line(
                    self.prev_point, 
                    pt, 
                    settings.BRUSH_SIZE
                )
                OpenCVAdapter.show_image(
                    settings.WINDOW_NAME, 
                    self.image_segment.current
                )
                self.prev_point = pt
    
    def handle_key(self, key: int) -> bool:
        """Обработка нажатий клавиш"""
        if key == 27:  # ESC
            print("👋 Выход...")
            return False
            
        elif key == ord('r'):  # R - Reset
            self.image_segment.reset()
            OpenCVAdapter.show_image(
                settings.WINDOW_NAME, 
                self.image_segment.current
            )
            print("🔄 Маркеры сброшены")
            
        elif key == 32:  # SPACE - Segment
            self._perform_segmentation()
        
        return True
    
    def _perform_segmentation(self):
        """Выполнить сегментацию"""
        print("🔄 Запуск watershed...")
        
        result = WatershedService.process(
            self.image_segment.original,
            self.image_segment.mask
        )
        
        if result is None:
            print("❌ Нарисуйте маркеры перед сегментацией!")
            return
        
        OpenCVAdapter.show_image(settings.RESULT_WINDOW_NAME, result)
        print("✨ Сегментация завершена!")
    
    def run(self):
        """Главный цикл приложения"""
        OpenCVAdapter.show_image(
            settings.WINDOW_NAME, 
            self.image_segment.current
        )
        
        print("\n📌 ИНСТРУКЦИЯ:")
        print("  🖱️ ЛКМ + Драг — рисовать маркеры")
        print("  [R] — сбросить маркеры")
        print("  [SPACE] — сегментировать")
        print("  [ESC] — выход\n")
        
        while self.is_running:
            key = OpenCVAdapter.wait_key(1)
            self.is_running = self.handle_key(key)
        
        OpenCVAdapter.destroy_all_windows()
