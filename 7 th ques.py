#takes tha user weight and calculates thA BMI
weight = int(input("enter your weight "))
if  weight < 50:
    print("under weight")
elif 50-80:
    print("normal weight")
elif  80<weight:
    print("over weight")
