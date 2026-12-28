age = 25

match age:
    case x if x < 13:
        print("Child")
    case x if x <= 19:
        print("Teenager")
    case _:
        print("Adult")
    
        