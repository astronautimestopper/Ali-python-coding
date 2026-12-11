#smart school
print("Welcome to smart school")
print("answer the questions and follow rthe instructions below")

print("Answer 3 quick questions and I will plan the day \n" )
day = input("What day is it?").strip().capitalize()

weather = input("hat os the weather?(rainy, cloudy, sunny or cold)").strip().lower()

homework = input("Have you done your homework?(yes or no)").strip().lower()

print(day)
print("*")

if day in ("Saturday","Sunday"):
    print("Enjoy your weekend! Make sure to do any lingering homework.")

elif day == "Monday":
   print("It Monday, first day of the week, don't forget your essentials")
elif day == "Friday":
    print("One more day till the weekend, keep pushing! Don't forget to return your library books")

elif day in ("Tuesday","Thursday"):
    print("Pay attention in class, and get those good grades!")

elif day == "Wednesday":
    print|("Halfway through the school week, lets go!")

else:
    print("I guess you can enjoy your day.")

if weather == "sunny" and homework == "yes":
    print("Ask your parents if you can go to the park.")

if weather == "cold" and homework == "yes":
    print("Stay inside and watch a movie")

if weather == "rainy" and homework == "yes":
    print("Watch the rain as it falls outside")

if weather == "cloudy" and homework == "yes":
    print("Have an ambient nature walk")

if weather == "sunny" or "cloudy" and homework == "no":
    print("Make sure your thought free before you go for some play")
    
if weather == "rainy" or "cold" and homework == "no":
    print("Do your homework then play some games!")

if not(homework == "yes"):
    print("Double check the due date.")

print("Now that you are all set, enjoy a wonderful day!")