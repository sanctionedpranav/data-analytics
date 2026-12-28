data = ([10, 20],)

try:
    data[0] += [30]
except Exception as e:
    print("Error!", e)

print(data)