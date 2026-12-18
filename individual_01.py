from string import ascii_lowercase


if __name__ == "__main__":
    universe = set(ascii_lowercase)
    a = set("ahk")
    b = set("cdhpr")
    c = set("his")
    d = set("cgjvw")
    if not (a | b | c | d) <= universe:
        print("Ошибка: символ вне универсума")
        raise SystemExit(1)
    x = (a | b) & c
    y = ((universe - a) & (universe - b)) - (c | d)
    print("X:", ", ".join(sorted(x)) or "∅")
    print("Y:", ", ".join(sorted(y)) or "∅")
