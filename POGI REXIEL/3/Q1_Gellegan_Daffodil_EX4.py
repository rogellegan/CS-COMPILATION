def f2c(f):
    return (f - 32) * 5/9

def k2c(k):
    return k - 273.15

def check(c):
    if c < 0:
        return "Too cold"
    elif c <= 35:
        return "Safe"
    else:
        return "Too hot"

unit = input("Choose a unit (celsius, fahrenheit, kelvin): ")

if unit == "celsius":
    temp = float(input("Enter temp in celsius: "))
elif unit == "fahrenheit":
    temp = float(input("Enter temp in fahrenheit: "))
    temp = f2c(temp)
elif unit == "kelvin":
    temp = float(input("Enter temp in kelvin: "))
    temp = k2c(temp)
else:
    print("Invalid")
    exit()
print(check(temp))
    
