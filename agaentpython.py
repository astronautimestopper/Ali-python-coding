#buld your agent
a = input("What is your agent name")
b = input("What is your favourtie gadget")

agent_number = 103
speed_rating = 7.5
mission_count = 27
height = 1.50
active_status = False
based_country = "Italy"

#printing the info
print("Welcome agent",a, ". Hear is your trusty",b)
print(agent_number, type(agent_number))
print(speed_rating, type(speed_rating))
print(mission_count, type(mission_count))
print(height, type(height))
print(active_status, type(active_status))
print(based_country, type(based_country))

#conversions to other values
height = str(height)
print("typecasting has been succesful")
speed_rating = str(speed_rating)
print("typecasting has been succesful")
mission_count = str(mission_count)
print("typecasting has been succesful")
agent_number = str(agent_number)
print("typecasting has been succesful")


first_letter =a[1:4] 
last_letter =a[-1:-3]
code_name = first_letter + last_letter
print(code_name)
print(first_letter)
print(last_letter)
reversed_gadget = b[::-1]
print(reversed_gadget)

badge_line1 = "Agent:" + code_name.upper()
badge_line2 = "ID:" + agent_number.upper()
badge_line3 = "Speed:" + speed_rating.upper()
badge_line4 = "Gadget Code:" + reversed_gadget.upper()

print(badge_line1)
print(badge_line2)
print(badge_line3)
print(badge_line4 ,end = "-super secret agency bureau-")
