#1.
name = input ("Please enter your name: ")
print ('Hello ' + name)

#2. print(x+5) is saying that 5 is an integer, which means Python doesn't know how to add x and 5 together.
age = int(input ('Please enter your age: '))
print ("You will be", age+5, "in 5 years.")

#3.
years = int(input ("How many years should I add to your age?: "))
new_age = age + years
print("In ", str(years), " years, you will be", new_age)

#4.
hours = float(input ("How many hours do you work a week, approximately?: "))
wage = float(input ("How much is your hourly wage (do not include the $): "))
weekly_pay = hours * wage
annual_pay = weekly_pay * 12

#5.
print("Your gross pay for a week is $", str(weekly_pay))
print("Your estimated annual gross pay will be $", annual_pay)
if annual_pay <= 11600:
    tax_rate = 0.10
elif annual_pay <= 47150:
    tax_rate = 0.12
elif annual_pay <= 100525:
    tax_rate = 0.22
elif annual_pay <= 191950:
    tax_rate = 0.24
elif annual_pay <= 243725:
    tax_rate = 0.32
elif annual_pay <= 609350:
    tax_rate = 0.35
else:
    tax_rate = 0.37
tax_amount = annual_pay * tax_rate
after_tax = annual_pay - tax_amount
print("Your yearly gross income is $ ", str(annual_pay), "and your income after taxes is $ ", str(after_tax))