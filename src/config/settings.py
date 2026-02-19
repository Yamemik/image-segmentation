from dataclasses import dataclass


@dataclass
class AppSettings:
    WINDOW_WIDTH: int = 600
    WINDOW_HEIGHT: int = 400
    BRUSH_SIZE: int = 5
    WINDOW_NAME: str = "img"
    RESULT_WINDOW_NAME: str = "Result"

settings = AppSettings()
