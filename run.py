import sys
from pathlib import Path


# Добавить корень проекта в sys.path
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

# Импортировать и запустить main
from src.main import main

if __name__ == "__main__":
    main()