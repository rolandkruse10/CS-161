#1. Used variables to print pet type and name.
pet_type = input("What type of pet do you have?: ")
pet_name = input("What is your pet's name?: ")
print(f"You have a {pet_type} and their name is {pet_name}.")

#2. Used inputs to take input like name, age, and yearly savings and calculate things like how old they will be in 10 years and average monthly savings.
name = input("Enter your first name: ")
age = int(input("Enter your age: "))
savings = float(input("Enter your yearly savings: "))
amount = {savings}
formatted = f"${savings:.2f}"
print(f"Hello, {name}! You are currently {age} years old.")
print(f"You will be", age + 10, "in 10 years.")
print(f"If you save {savings} each year, in 5 years, you will have saved", savings * 5,".")
print(f"Your average monthly savings would be", savings / 12,".")

#3. I used an f-string to have Python calculate the amount of seconds in the current month.
import datetime
import calendar
def seconds_in_current_month():
    now = datetime.datetime.now()
    num_days = calendar.monthrange(now.year, now.month)[1]
    seconds_per_day = 24 * 60 * 60
    total_seconds = num_days * seconds_per_day
    return total_seconds
print(f"The current date is: {datetime.date.today()}")
print(f"Number of days in the current month: {calendar.monthrange(datetime.datetime.now().year, datetime.datetime.now().month)[1]}")
print(f"Total seconds in the current month: {seconds_in_current_month()}")

#4. I used the // operator (integer division) and the % operator (integer remainder) to calculate how many eggs someone has in a full dozen and how many they would have over.
eggs = int(input('Enter the number of eggs: '))
dozens = eggs // 12
remaining = eggs % 12
print(f"You have {dozens} dozen eggs and {remaining} left over.")