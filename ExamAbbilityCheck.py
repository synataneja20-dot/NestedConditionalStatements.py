# Write a program to check whether the student can take an exam or not. Students will be allowed only in two conditions: If they have a medical cause (‘Y’ for yes and ‘N’ for no). If yes, then they will be allowed. If No, then check attendance If attendance is above 75, then allowed; otherwise, not allowed.

# take input for the student that he can attend the exam of not
medical_cause = input("Did you have a medical cause? (Y/N): ")
# Take input of the attendance
atten = int(input("Enter the attendace of the student:" ))
# check the user input predicting output accordingly
if medical_cause == "Y": # checking the condition
    print("You are allowed")
else:
    if atten>75: # checking the condition
        print("Allowed")
    else:
        print("Not Allowed")