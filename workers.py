if __name__ == "__main__":
    try:
        reference_year = int(input("Отчётный год: "))
        if not 1 <= reference_year <= 9999:
            raise ValueError
    except ValueError:
        print("Ошибка года")
        raise SystemExit(1)
    workers = []
    while True:
        parts = input("Команда: ").strip().split()
        if not parts:
            continue
        command = parts[0].casefold()
        if command == "exit" and len(parts) == 1:
            break
        if command == "help" and len(parts) == 1:
            print("add, list, select N, help, exit")
        elif command == "add" and len(parts) == 1:
            name = input("Фамилия и инициалы: ").strip()
            post = input("Должность: ").strip()
            try:
                year = int(input("Год приёма: "))
                if not name or not post or not 1 <= year <= reference_year:
                    raise ValueError
            except ValueError:
                print("Ошибка записи")
                continue
            workers.append({"name": name, "post": post, "year": year})
            workers.sort(key=lambda item: item["name"].casefold())
        elif command == "list" and len(parts) == 1:
            if not workers:
                print("Список пуст")
            for i, worker in enumerate(workers, 1):
                print(i, worker["name"], worker["post"], worker["year"])
        elif command == "select" and len(parts) == 2:
            try:
                period = int(parts[1])
                if period < 0:
                    raise ValueError
            except ValueError:
                print("Ошибка стажа")
                continue
            found = False
            for worker in workers:
                experience = reference_year - worker["year"]
                match_found = experience > period
                if match_found:
                    print(worker["name"], experience)
                    found = True
            if not found:
                print("Совпадений нет")
        else:
            print("Ошибка команды")
