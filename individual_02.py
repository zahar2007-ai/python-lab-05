if __name__ == "__main__":
    try:
        n = int(input("Количество записей: "))
        if n < 0:
            raise ValueError
    except ValueError:
        print("Ошибка количества")
        raise SystemExit(1)
    stock = {}
    for _ in range(n):
        product = input("Товар: ").strip()
        try:
            quantity = int(input("Количество: "))
            if not product or quantity < 0:
                raise ValueError
        except ValueError:
            print("Ошибка записи")
            continue
        stock[product] = stock.get(product, 0) + quantity
    try:
        k = int(input("Порог: "))
        if k < 0:
            raise ValueError
    except ValueError:
        print("Ошибка порога")
        raise SystemExit(1)
    selected = {key: value for key, value in stock.items() if value < k}
    print("Остатки:", dict(sorted(stock.items())))
    print("Ниже порога:", dict(sorted(selected.items())))
    if not selected:
        print("Совпадений нет")
    if stock:
        maximum = max(stock.values())
        leaders = sorted(key for key, value in stock.items() if value == maximum)
        print("Максимум:", maximum, leaders)
    else:
        print("Нет данных")
