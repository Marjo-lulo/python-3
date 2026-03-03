def add_c(func):
    def wrapper(*args, **kwargs):
        print("You add sprinkles 🎊")
        func(*args, **kwargs)
    return wrapper
def add_1(func):
    def wrapper(*args, **kwargs):
        print("You add fudge 🍫")
        func(*args, **kwargs)
    return wrapper
@add_c
@add_1
def get_ice(fa):
    print(f"Here is your {fa} ice cream 🍦")
get_ice("chocolate")

