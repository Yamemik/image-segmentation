from src.config.settings import settings
from src.domain.entities.image_segment import ImageSegment
from src.infrastructure.image_repository import ImageRepository
from src.presentation.gui import SegmentationGUI


def main():
    """Основная функция приложения"""
    print("="*50)
    print("WATERSHED СЕГМЕНТАЦИЯ")
    print("="*50)
    
    # Выбор изображения
    print("📁 Откроется окно выбора файла...")
    file_path = ImageRepository.select_file()
    
    if not file_path:
        print("❌ Файл не выбран. Выход.")
        return
    
    print(f"✅ Загружено: {file_path}")
    
    # Загрузка и подготовка
    image = ImageRepository.load(file_path)
    if image is None:
        print("❌ Ошибка загрузки изображения!")
        return
    
    image = ImageRepository.resize(
        image, 
        settings.WINDOW_WIDTH, 
        settings.WINDOW_HEIGHT
    )
    
    # Создание сущности
    image_segment = ImageSegment.create(image)
    
    # Запуск GUI
    gui = SegmentationGUI(image_segment)
    gui.run()

if __name__ == "__main__":
    main()
    