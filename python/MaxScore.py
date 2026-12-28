scores = [67, 89, 45, 92, 78]
max = scores[0]

for score in scores:
    if score > max:
        max = score
print(f"Highest is: {max}")
