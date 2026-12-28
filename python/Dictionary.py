lockers = [
    {
        "id" : "L101",
        "zone" : "A"
    },
    {
        "id" : "L102",
        "zone" : "B"
    },
]

new_id = input("Enter Locker Id: ")

isExist = False

for locker in lockers:
    if locker["id"] == new_id:
        isExist = True
        
if isExist:
    print("Locker is already assigned.")
else: 
    print("Locker is Available.")
    

