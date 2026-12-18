from datetime import date


if __name__ == "__main__":
    try:
        reference_year = int(input("Отчётный год: "))
        if not 1 <= reference_year <= 9999:
            raise ValueError
    except ValueError:
        print("Ошибка года")
        raise SystemExit(1)
    contacts = []
    while True:
        parts = input("Команда: ").strip().split(maxsplit=1)
        if not parts:
            continue
        command = parts[0].casefold()
        if command == "exit" and len(parts) == 1:
            break
        if command == "help" and len(parts) == 1:
            print("add, list, select ТЕЛЕФОН, help, exit")
        elif command == "add" and len(parts) == 1:
            name = input("Фамилия и имя: ").strip()
            phone = input("Телефон: ").strip()
            fields = input("Дата ДД.ММ.ГГГГ: ").split(".")
            try:
                if len(name.split()) < 2 or len(phone) < 3:
                    raise ValueError
                if not (phone.isascii() and phone.isdecimal()):
                    raise ValueError
                if [len(x) for x in fields] != [2, 2, 4]:
                    raise ValueError
                if not all(x.isascii() and x.isdecimal() for x in fields):
                    raise ValueError
                day, month, year = map(int, fields)
                date(year, month, day)
                if year > reference_year:
                    raise ValueError
            except ValueError:
                print("Ошибка записи")
                continue
            contacts.append({"name": name, "phone": phone, "birth": [day, month, year]})
            contacts.sort(key=lambda item: tuple(reversed(item["birth"])))
        elif command == "list" and len(parts) == 1 or command == "select" and len(parts) == 2:
            if command == "select":
                phone = parts[1]
                if len(phone) < 3 or not (phone.isascii() and phone.isdecimal()):
                    print("Ошибка телефона")
                    continue
                rows = [item for item in contacts if item["phone"] == phone]
            else:
                rows = contacts
            if not rows:
                print("Совпадений нет" if contacts else "Список пуст")
            for i, item in enumerate(rows, 1):
                day, month, year = item["birth"]
                print(i, "Имя", item["name"], "Телефон", item["phone"],
                      "Дата", f"{day:02}.{month:02}.{year:04}")
        else:
            print("Ошибка команды")
