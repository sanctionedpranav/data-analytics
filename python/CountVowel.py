word = "Aditi"
count = 0

for letter in word:
    if letter.lower() in "aeiou":
        count = count + 1
print(f"{word} has: {count} vowels.")
print(word, "has:", count, "vowels.")