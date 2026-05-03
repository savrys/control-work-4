import os

# Структура проекта
structure = {
    "app": ["routers"],
    "tests": [],
    "alembic": ["versions"]
}

# Создаем папки
for folder, subfolders in structure.items():
    os.makedirs(folder, exist_ok=True)
    for subfolder in subfolders:
        os.makedirs(os.path.join(folder, subfolder), exist_ok=True)

print("✅ Структура папок создана")
