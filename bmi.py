weight = float(input("Please enter your weight in kg: "))
height = float(input("Please enter your height in cm: "))

BMI = weight / (height/100)**2

print(f"This is your BMI {BMI}")

if BMI <= 18.4:
    print("You are underweight")
elif BMI <= 24.9:
    print("You are healthy")
elif BMI <= 29.9:
    print("You are oveweight")
elif BMI <= 34.9:
    print("You are severaly overweight")
elif BMI <= 39.9:
    print("You are obese")
else:
    print("You are severely obese")