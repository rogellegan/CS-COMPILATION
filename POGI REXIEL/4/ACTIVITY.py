distance = 42.195

def calculate_time(speed_kmh):

time = distance / speed_kmh
return time

speed = float(input("Input speed: "))

finish = calculate_time(speed)

hours = int(finish)
minutes = int((finish - hours) * 60)

# Display result
print("At", speed, "km/h, it will take approximately", hours, "hours and", minutes, "minutes to finish a marathon.")

# 1. What is the purpose of the function you created?
# The function 'calculate_time' calculates how many hours it will take to finish a 42.195 km marathon based on the given speed in km/h.

# 2. Identify which variables are global and which are local in your code.
# Global variable: distance (used in the function but declared outside)
# Local variable: time (declared and used only inside the function)

# 3. Why is variable scope important?
# Variable scope helps avoid conflicts between variables, manages memory efficiently, and makes code easier to read and debug by limiting where variables can be accessed and modified.