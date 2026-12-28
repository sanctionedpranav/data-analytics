def plus_one(digit):
    for i in range(len(digit) - 1, -1, -1):
        if digit[i] == 9:
            digit[i] = 0
        else: 
            digit[i] += 1
            return digit
        
    new_array = [0] * (len(digit) + 1)
    new_array[0] = 1
    
    return new_array


digit = [9,9,9]
print(plus_one(digit))