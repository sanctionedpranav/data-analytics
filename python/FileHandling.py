with open("names.txt", "r") as source:
    content = source.read()
    
with open("backup.txt", "w") as destination:
    destination.write(content)
    
print("File copied")