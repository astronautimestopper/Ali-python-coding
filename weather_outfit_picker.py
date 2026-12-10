#code to pick what to wear based on weather

temperature = int(input("What is the temperature outside in degreees celsius : "))

#deciding what to wear
if temperature < 20:

    outfit = "jacket"
    print("Its cold outside")
    print("Make sure to wear a", outfit)

else: 
 outfit = "shirt"
 print("Its ok today")
 print("You can just were a", outfit)

if temperature > 34:
   item = "water bottle"
   print("It is hot today")
   print("Make sure to take a", item)

else:
   print("You do not needed a water bottle today")

#weather check
raining = input("Is it  raining today - yer or no: ")

if raining == "yes":
   item = "umbrella"
   print("Don't forget your", item)
   print("You might make it with a hooded jacket")

else:
   print("You do not need an umbrella today")


wind_speed = int(input("What is the wind speed today?"))

if wind_speed < 15:
   print("Wind looks good today")

else:
   print("Make sure not to get blown away")

puddles = input("Was the rain earlier heavy? yes or no: ")

if puddles == "yes":
   item = "wellies"
   print("You need to where your welly boots")

else:
   print("You'll manage with normal shoes")

