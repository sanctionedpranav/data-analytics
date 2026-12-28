correct_pass = "password"
attempt = 0
max_attempt = 3

while attempt < max_attempt:
    entry = input("Enter your password: ").lower()
    
    if entry == correct_pass:
        print("You have been logged in!")
        break
    
    attempt += 1
else: 
    print("Account locked.")