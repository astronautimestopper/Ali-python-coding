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
'''
4) Convert values into text.
   a) Use `str()` to convert numbers into strings.
   b) Convert the Boolean value into text.
   c) Print the converted values and their new data types.

5) Create a secret code name.
   a) Use slicing to get the first three letters of the name.
   b) Use negative indexing to get the last letter.
   c) Join both parts to create the code name.

6) Reverse the gadget name.
   a) Use slicing with `[::-1]` to reverse the gadget text.
   b) Print the reversed gadget name.

7) Build the badge message.
   a) Create separate lines for the agent badge.
   b) Use string concatenation to join text and variables.
   c) Use `.upper()` to make important badge text uppercase.

8) Print the secret agent badge.
   a) Print a badge heading.
   b) Print all badge lines one by one.
   c) Print a closing line to complete the badge.
'''