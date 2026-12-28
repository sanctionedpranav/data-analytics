temperature = ["30.5", "4.1", "2", "Err", "20"]

try:
    for temp in temperature:
        temp = float(temp)
    
    print(temp)
except ValueError as err:
    print("Got an error", err)