temprature = [10, 14.5, "Err", 20.7, 30]


for element in temprature:
    try:
        converted = float(element)
        print(converted)
        
    except ValueError:
        print("Value can not be converted")
    
