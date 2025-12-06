#Driving lic list This programme checks wether you are eligible for lic or not...

details = []
ages = []
while True:
    user_name = input("Enter your Name : ")
    user_age = int(input("Enter your Age : "))
    if user_age <=0 :
        print("Invalid age!!")
    else:
        details.append(user_name)
        ages.append(user_age)
    again  = input("Do you want to fill another name (Y/N): ").lower()
    if again != "y":
        print("========= Eligiblity List ============")
        print()
        for name,age in zip(details,ages):
            if age >= 18 :
                elg ="Eligible"
            elif age <= 0:
                continue
            else:
                elg = "Not eligible"
            print(f"{name:25} : {age} :- {elg:2}")
        print()    
        print("========= End of list =================")
        break
    

#let me know what should i add more to make this a little bit more Good or advanced ..





