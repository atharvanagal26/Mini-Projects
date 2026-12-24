for _ in range(2):
    word = input("Word : ").lower()
    ok = word == word[::-1]
    print(word," -> ",ok)