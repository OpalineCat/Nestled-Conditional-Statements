attendence = int(input("Enter your attendence"))
medical_cause = input("Do you have a medical cause - Y/N") 

if medical_cause.upper() == 'Y':
    print("You are allowed")
else :
    if attendence>=75 :
        print("You are allowed")
    else :
        print("You are not allowed")
        