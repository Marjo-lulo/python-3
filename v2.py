#exception
try:
    nu = int(input("Enter a number: "))
    n = 1 /nu
    print(f"1 / {nu} = {n}")
except ZeroDivisionError:
    print("You can't divide by zero IDIOT!!")
except ValueError:
    print("Enter only numbers please!")
except Exception:
    print("Something went wrong!")
finally:
    print("Goodbye!")