# Write a program to calculate the electricity bill. The bill is calculated by checking the number of units consumed. Suppose the user is consuming less than 50 units. The per-unit cost will be 2.60, and the tax on that bill will be 25. If a user is consuming more than 50 but less than 100. Then the per-unit cost will be 3.25, and the tax on that bill will be 35 If the user is coming more than 100 and less than 200. Then the per-unit cost will be 5.26, and the tax will be 45 And above 200, the cost of the unit is 8.45, and the tax is 75.

# Take input of the number of units consumed from the user
units = int(input("Please enter the number of units you have consumed: "))

# check conditions of the units consumed
# Calculate the amount and surcharge accordingly
# surcharge is the tax value

# Check for units less than 50
if(units < 50):
    amount = units * 2.60
    surcharge = 25
# Check for units less than 100
elif(units <= 100):
    amount = 130 + ((units - 50) * 3.25)
    surcharge = 35
# check for less than or equal to 200
elif(units <= 200):
    amount = 130 + 162.5 + ((units - 100) * 5.26)
    surcharge = 45
# Check for all the cases other mentioned
else:
    amount = 130 + 162.5 + 526 + ((units - 200) * 8.45)
    surcharge = 75
# calculate and display the total electricity bill
# total amount = amount + surcharge
total = amount + surcharge
print("\n Electricity Bill = %.2f" %total)