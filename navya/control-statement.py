score = 78 
if score >90:
    grade = "A"
elif score >80: #else-if
    grade ="B" 
elif score >70:
    grade ="C"  
elif score >60:
    grade ="D" 
else:
    grade = "F" 
print("the IF-ELIF-ELIF statement") 
print(f"A score of {score} gets a grade of {grade}")  
print(f"A score of"+str(score)+" gets a grade of "+grade+".\n")
      
## 4.Nested IF-ELSE Statements
num =78
if num>0:
    if num >25:
        if num >50:
            if num >75:
                print("The Nested IF-ELSE Statements")
                print(f"{num} is greater than 75.\n") 
        else:
            print("The Nested IF-ELSE Statements")
            print(f"{num} is not greater than 50.\n")
    else:
        print("The Nested IF-ELSE Statements")
        print(f"{num} is not greater than 25.\n")
else:
    print ("The Nested IF-ELSE Statements")
    print(f"{num}is not greater than 0.\n")             
                
                                     