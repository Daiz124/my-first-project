import os

def rename_files(folder_path, prefix="file_"):
    """
    Переименовывает все файлы в папке, добавляя префикс и номер.
    
    :param folder_path: путь к папке
    :param prefix: префикс для новых имён
    """
    # Проверяем, что папка существует
    if not os.path.isdir(folder_path):
        print(f"Папка не найдена: {folder_path}")
        return

    # Получаем список файлов (только файлы, без подпапок)
    files = [f for f in os.listdir(folder_path)
             if os.path.isfile(os.path.join(folder_path, f))]

    # Сортируем для стабильного порядка
    files.sort()

    if not files:
        print("В папке нет файлов для переименования.")
        return

    for index, filename in enumerate(files, start=1):
        old_path = os.path.join(folder_path, filename)
        ext = os.path.splitext(filename)[1]  # расширение файла
        new_name = f"{prefix}{index:03d}{ext}"
        new_path = os.path.join(folder_path, new_name)

        # Пропускаем, если имя не изменится
        if old_path == new_path:
            continue

        # Защита от перезаписи существующего файла
        if os.path.exists(new_path):
            print(f"Пропуск: {new_name} уже существует")
            continue

        os.rename(old_path, new_path)
        print(f"{filename}  ->  {new_name}")


if __name__ == "__main__":
    # Укажите путь к папке
    folder = r"C:\Users\YourName\Downloads\photos"
    rename_files(folder, prefix="image_")
