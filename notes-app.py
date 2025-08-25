import re
import os

def build_note(note_text, note_name):
    """Создает или перезаписывает заметку с заданным именем."""
    try:
        filename = f"{note_name}.txt"
        # Используем менеджер контекста для автоматического закрытия файла
        with open(filename, "w", encoding="utf-8") as file:
            file.write(note_text)
        print(f"Заметка {note_name} создана или обновлена.")
    except Exception as e:
        print(f"Произошла ошибка при создании заметки: {e}")

def create_note():
    """Создает новую заметку после проверки имени."""
    try:
        note_name = input("Введите название заметки: ")
        # Предположим, что недопустимые символы — это любые, кроме букв, цифр и пробелов
        forbidden_symbols = r"[^a-zA-Z0-9\s]"
        if re.search(forbidden_symbols, note_name):
            print("Вы ввели недопустимые символы в названии файла. Переименуйте заметку.")
            return
        print("Название заметки принято.")
        note_text = input("Введите текст заметки: ")
        build_note(note_text, note_name)
    except Exception as e:
        print(f"Ошибка при создании заметки: {e}")

def read_note():
    """Читает содержимое заметки по имени."""
    try:
        note_name_read = input("Введите название заметки, которую хотите прочитать: ")
        filename = f"{note_name_read}.txt"
        if os.path.isfile(filename):
            with open(filename, "r", encoding="utf-8") as file:
                lines = file.read()
            print("Текст заметки:\n", lines)
        else:
            print("Такой заметки не существует.")
    except Exception as e:
        print(f"Ошибка при чтении заметки: {e}")

def edit_note():
    """Редактирует существующую заметку."""
    try:
        note_name_edit = input("Введите название заметки, которую хотите отредактировать: ")
        filename = f"{note_name_edit}.txt"
        if os.path.isfile(filename):
            with open(filename, "w", encoding="utf-8") as file:
                note_text_new = input("Введите новый текст заметки: ")
                file.write(note_text_new)
            print(f"Заметка {note_name_edit} обновлена.")
        else:
            print("Такой заметки не существует.")
    except Exception as e:
        print(f"Ошибка при редактировании заметки: {e}")

def delete_note():
    """Удаляет выбранную заметку."""
    try:
        note_name_delete = input("Введите название заметки, которую хотите удалить: ")
        filename = f"{note_name_delete}.txt"
        if os.path.isfile(filename):
            os.remove(filename)
            print("Заметка удалена!")
        else:
            print("Такой заметки не существует.")
    except Exception as e:
        print(f"Ошибка при удалении заметки: {e}")

def display_notes():
    """Выводит список всех заметок от самой короткой до самой длинной."""
    try:
        notes = [note for note in os.listdir() if note.endswith(".txt")]
        sorted_notes = sorted(notes, key=len)
        print(
            "Это список всех заметок от самой короткой до самой длинной:\n",
            sorted_notes,
        )
    except Exception as e:
        print(f"Ошибка при отображении списка: {e}")

def display_sorted_notes():
    """Выводит список всех заметок от самой длинной до самой короткой."""
    try:
        notes = [note for note in os.listdir() if note.endswith(".txt")]
        sorted_list = sorted(notes, key=len, reverse=True)
        print(
            "Это список всех заметок от самой длинной до самой короткой:\n",
            sorted_list,
        )
    except Exception as e:
        print(f"Ошибка при отображении отсортированного списка: {e}")

def main():
    allowed_commands = ["1", "2", "3", "4", "5", "6", "n"]
    
    while True:
        action = input(
            "Нажмите цифру для выбора действия:\n"
            "1 - Создать заметку\n"
            "2 - Прочитать заметку\n"
            "3 - Отредактировать заметку\n"
            "4 - Удалить заметку\n"
            "5 - Показать все заметки (от коротких к длинным)\n"
            "6 - Показать все заметки (от длинных к коротким)\n"
            "n - Выйти\n"
            "Ваш выбор: "
        ).lower()

        if action in allowed_commands:
            if action == "1":
                create_note()
            elif action == "2":
                read_note()
            elif action == "3":
                edit_note()
            elif action == "4":
                delete_note()
            elif action == "5":
                display_notes()
            elif action == "6":
                display_sorted_notes()
            elif action == "n":
                print("Выход из программы.")
                break
            
            # Спрашиваем продолжение работы
            answer = input("Чтобы продолжить работу с заметками, введите y/n: ").lower()
            if answer != 'y':
                print("Завершение работы.")
                break
        else:
            print(
                "Некорректный ввод. Пожалуйста, выберите число от 1 до 6 или n."
            )

if __name__ == "__main__":
    main()