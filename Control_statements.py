score =78
if score > 90:
    grade = "A"
elif score > 80:
    grade = "B"
elif score > 70:
    grade = "c"
elif score > 60:
    grade = "D"
else:
    grade = "F"
    print("THA IF-ELIF-ELSE STATEMENT")
    print(f"A score of {grade}.") # f-string or formetted or formatted string
    print(f"A score of"+"str(score)"+ "gets a grade of "+ "grade.\n")




# # 4. Nested IF-ELSE Statements
num = 78
if num >0:
    if num >25:
        if num >50:
            if num > 75:                
                    print("tha nested IF-ELSE statement")
                    print(f" {num} is not greater than 75.\n")
            else:
                print("tha nested IF-ELSE statement")
                print(f"{num} is greater than 75.\n")
        else:
            print("tha nested IF-ELSE statement")
            print(f"{num} is greater than 50.\n")
    else:
        print("tha nested IF-ELSE statement")
        print(f"{num} is greater than 25.\n")
else:
    print("tha nested IF-ELSE statement")
    print(f"{num} is greater than 15.\n")       



