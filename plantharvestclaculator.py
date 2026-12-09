#this is to manage the amount of plants harvested
field1 = 34
field2 = 85
field3 = 23
field4 = 27
field5 = 54

total = field1 + field2 + field3 + field4 + field5
average  = total / 5
print("Total harvest: ", total ,"kg")
print("Total average: ", average ,"kg") 

#price
price_per_kg = 15
earnings_total = total * price_per_kg
print("Total earnings are: £" ,earnings_total )

#modulus part
#modulus(%) floor division(//)
bags = total // 25
leftover = total % 25
print("Full bags of grain: ", bags)
print("Leftover grain: ", leftover)

#calculating the benefits
last_year = 501
print("Better Results ? = ", total > last_year)
print("Consistent Results ? = ", total == last_year)
print("Bad harvest ? = ",total >= last_year )

#more crops = more money
total += 30
print("After bonus crops:", total)

total-= 20
print("After reserve is taken: " ,total)

tax = total-30/100
print("After Taxes: ", tax)

#final bags
bags = total // 25
print("Final bags packed: ", bags)