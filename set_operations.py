from string import ascii_lowercase


if __name__ == "__main__":
    universe = set(ascii_lowercase)
    a = set("bcho")
    b = set("dfgovy")
    c = set("dejk")
    d = set("abfg")
    x = (a & b) | c
    y = (a - d) | ((universe - c) - (universe - b))
    print("X:", ", ".join(sorted(x)) or "∅")
    print("Y:", ", ".join(sorted(y)) or "∅")
