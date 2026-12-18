if __name__ == "__main__":
    vowels = set("аеёиоуыэюя")
    text = input().lower()
    seen = set()
    count = 0
    for char in text:
        if char in vowels:
            count += 1
            seen.add(char)
    print(count, sorted(seen))
