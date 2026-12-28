import random

target = random.randint(1, 20)
guess = 0

while guess != target:
    guess = int(input("Enter your number: "))
    
    if target > guess:
        print("Too low!")
    else: 
        print("Too high!")
    
print("Correct guess.")