filename = "students_questions.txt"


# Функція безпечного запису рядків у кінець файлу 
def safe_append(text: str):
    try:
        with open(filename, "a", encoding="utf-8") as file:
            file.write(text + "\n")
    except FileNotFoundError:
        print("Помилка: файл не знайдено.")
    except IOError:
        print("Помилка введення/виведення при роботі з файлом.")


# Створення текстового файлу та первинний запис
try:
    with open(filename, "w", encoding="utf-8") as file:
        file.write("Прізвище: Коваленко\n")
        file.write("Питання: Що таке список (list) у Python та як його створити?\n\n")
except IOError:
    print("Помилка при створенні текстового файлу.")


# Послідовне доповнення файлу новими відповідями та питаннями
safe_append("Відповідь: Список (list) — це змінювана колекція елементів у Python. "
            "Його можна створити за допомогою квадратних дужок, наприклад: my_list = [1, 2, 3].")
safe_append("Нове питання: Що таке кортеж (tuple) і чим він відрізняється від списку?\n")

safe_append("Відповідь: Кортеж (tuple) — це незмінювана послідовність. "
            "На відміну від списків, елементи кортежу не можна змінити після створення.")
safe_append("Нове питання: Для чого використовується конструкція try-except у Python?\n")

print("Програма виконана. Дані записано у файл:", filename)
