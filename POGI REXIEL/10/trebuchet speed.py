import math

def trebuchet():
    yes = int(input("Enter launch angle (degrees): "))
    yesno = int(input("Enter maximum distance (meters): "))
    g = 9.8
    launch_speed = (math.sqrt((yesno*g)/(math.sin((math.radians(yes))*2))))
    formatted_number = "%.2f" % launch_speed
    
    return formatted_number






print("Required launch speed: ", trebuchet(), "m/s")