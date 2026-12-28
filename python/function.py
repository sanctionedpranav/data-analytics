def price(**kwargs):
    for key, value in kwargs.items():
        print(f"{key} : {value}")
    
price(
    name="Pranav",
    marks=0,
    age=47
)
    
