if __name__ == "__main__":
    try:
        n = int(input("Количество записей: "))
        if n < 0:
            raise ValueError
    except ValueError:
        print("Ошибка количества")
        raise SystemExit(1)
    data = {}
    for _ in range(n):
        raw = input("Ключ: ")
        value = input("Значение: ").strip()
        try:
            key = int(raw)
        except ValueError:
            print("Ошибка ключа")
            continue
        if not value or key in data or value in data.values():
            print("Пустое значение или повтор")
            continue
        data[key] = value
    inverse = {value: key for key, value in data.items()}
    print(data)
    print(inverse)
