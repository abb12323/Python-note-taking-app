import re
import os
import os.path


def build_note(note_text, note_name):
    try:
        try:
            file = open(f"{note_name}.txt", "r+", encoding="utf-8")
            print("Такой файл существует")
        except IOError:
            file = open(f"{note_name}.txt", "w+", encoding="utf-8")
            print("Файл создан")
        file.write(note_text)
        print(f"Заметка {note_name} создана.")
    except:
        print("Что-то пошло не так. Попробуйте еще раз.")


def create_note():
    try:
        note_name = input("Введите название заметки: ")
        pattern = "[{0}]".format(forbidden_symbols)
        if re.search(pattern, note_name):
            print(
                "Вы ввели недопустимые символы в названии файла. Переименуйте заметку."
            )
        else:
            print("Название заметки создано.")
            note_text = input("Введите текст заметки: ")
            build_note(note_text, note_name)
    except:
        print("Что-то пошло не так. Попробуйте еще раз.")


def read_note():
    try:
        note_name_read = input("Введите название заметки, которую хотите прочитать: ")
        path = f"{note_name_read}.txt"
        if os.path.isfile(path):
            with open(f"{note_name_read}.txt", "r") as file:
                lines = file.read()
            print("Текст заметки: ", lines)
        else:
            print("Такой заметки не существует. Введите другой запрос.")
    except:
        print("Что-то пошло не так. Попробуйте еще раз.")


def edit_note():
    try:
        note_name_edit = input(
            "Введите название заметки, которую хотите отредактировать: "
        )
        path = f"{note_name_edit}.txt"
        if os.path.isfile(path):
            print("Заметка существует, вы можете ее отредактировать.")
            note_text_new = open(f"{note_name_edit}.txt", "w+")
            note_text_edit_new = input("Введите новый текст заметки: ")
            note_text_new.write(note_text_edit_new)
            print(f"Заметка {note_name_edit} обновлена.")
        else:
            print("Такой заметки не существует. Введите другой запрос.")
    except:
        print("Что-то пошло не так. Попробуйте еще раз.")


def delete_note():
    try:
        note_name_delete = input("Введите название заметки, которую хотите удалить: ")
        path = f"{note_name_delete}.txt"
        if os.path.isfile(path):
            os.remove(f"{note_name_delete}.txt")
            print("Заметка удалена!")
        else:
            print("Такой заметки не существует. Введите другой запрос.")
    except:
        print("Что-то пошло не так. Попробуйте еще раз.")


def display_notes():
    try:
        notes = [note for note in os.listdir() if note.endswith(".txt")]
        sorted_notes = sorted(notes, key=len, reverse=True)
        print(
            "Это список всех заметок в порядке от самой короткой до самой длинной: \n",
            sorted_notes,
        )
    except:
        print("Что-то пошло не так. Попробуйте еще раз.")


def display_sorted_notes():
    try:
        notes = [note for note in os.listdir() if note.endswith(".txt")]
        sorted_list = sorted(notes, key=len)
        print(
            "\nЭто список заметок в порядке от самой длинной до самой короткой: \n",
            sorted_list,
        )
    except:
        print("Что-то пошло не так. Попробуйте еще раз.")


def main():
    while True:
        action = input(
            "Нажмите цифру, чтобы выбрать действие, которое хотите выполнить с заметками: "
            "\n"
            "Введите 1, чтобы создать заметку с определенным названием и текстом."
            "\n"
            "Введите 2, чтобы вывести на экран нужную вам заметку."
            "\n"
            "Введите 3, чтобы отредактировать нужную вам заметку."
            "\n"
            "Введите 4, чтобы удалить заметку."
            "\n"
            "Введите 5, чтобы вывести все заметки в порядке от самой короткой до самой длинной."
            "\n"
            "Введите 6, чтобы вывести все заметки в порядке от самой длинной до самой короткой."
            "\n"
            "Введите n, чтобы выйти из приложения."
            "\n"
            "Что вы хотите сделать?"
        ).lower()
        allowed_symbols = "123456n"
        pattern1 = "[{0}]".format(allowed_symbols)
        if re.search(pattern1, action):
            print("Вы ввели корректный запрос. Действие сейчас выполнится.")
            if action == "1":
                create_note()
            if action == "2":
                read_note()
            if action == "3":
                edit_note()
            if action == "4":
                delete_note()
            if action == "5":
                display_notes()
            if action == "6":
                display_sorted_notes()
            if action == "n":
                break
        else:
            print(
                "Вы ввели некорректный символ. Пожалуйста, введите цифры от 1 до 6 или n."
            )

        print("Чтобы продолжить работать с заметками, нажмите y/n")
        answer = input().lower()
        if answer != "y":
            break


main()
