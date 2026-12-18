if __name__ == "__main__":
    try:
        n = int(input("Количество записей: "))
        if n < 0:
            raise ValueError
    except ValueError:
        print("Ошибка количества")
        raise SystemExit(1)
    school = {}
    for operation in ["Ввод"] * n + ["Изменить", "Добавить", "Удалить"]:
        label = input(f"{operation} класс: ").strip()
        if operation == "Удалить":
            if label in school:
                del school[label]
            else:
                print("Класс не найден")
            continue
        try:
            pupils = int(input("Число учащихся: "))
            if not label or pupils < 0:
                raise ValueError
        except ValueError:
            print("Ошибка записи")
            continue
        if operation == "Изменить" and label not in school:
            print("Класс не найден")
        elif operation != "Изменить" and label in school:
            print("Класс уже есть")
        else:
            school[label] = pupils
    print(dict(sorted(school.items())))
    print("Всего:", sum(school.values()))
