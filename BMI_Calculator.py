
# BMI Calculator

name = input("Enter your name: ")

weight = int(input("Enter your weight in pounds: "))
height = int(input("Enter your height in inches: "))

BMI = (weight * 703) / (height * height)

if BMI > 0:
    if(BMI < 18.5):
        print(name + ", you are underweight. You should focus on gradually gaining weight.")
    elif(BMI <= 24.9):
        print(name + ", you are normal weight. You should maintain your current weight.")
    elif (BMI <= 29.9):
        print(name + ", you are overweight. You need to exercise more.")
    elif (BMI <= 34.9):
        print(name + ", you are obese. You need to exercise more and have a balance diet.")
    elif (BMI <= 39.9):
        print(name + ", you are severely obese. You should seek medical guidance.")
    else:
        print(name + ", you are morbidly obese. You should consult healthcare professionals.")
else:
    print("Enter valid input.")

