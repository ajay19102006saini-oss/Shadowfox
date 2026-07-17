height = float(input("Enter height in meters: "))
weight = float(input("Enter weight in kilograms: "))

BMI = weight / (height ** 2)

if BMI >= 30:
    print("Obesity")
elif 29 >= BMI >= 25:
    print("Overweight")
elif 25 > BMI >= 18.5:
    print("Normal")
else:
    print("Underweight")