import json
import hashlib
from pathlib import Path
user_file=Path(__file__).with_name("users.json")
print(" Users file location:", user_file.resolve)
if user_file.exists():
    with open(user_file, "r") as file:
        user_crindentials=json.load(file)
else:
    user_crindentials =[]        
def save_user():
    with open (user_file, "w") as file :
        json.dump (user_crindentials, file , indent=4)         
print ("welcom to k.winds login/sign-up lab")
while True:    
    counter=0
    menu= input ("  1: sign-up \n  2: login \n  3: fprget password \n  4: change password \n  5: log out \n ")
    if menu == ("1"):
        for u in range (1):
            def hash_password (password):
                return hashlib.sha256(password.encode()).hexdigest()
            name=input ("enter your name\n")
            while True:
                phone=input (" enter your number \n")
                if not phone.isdigit():
                    print ("invalid number. only digits are allowed.")
                    continue
                if len(phone) !=11:
                    print ("invalid number. phone number must be exactly 12 digits. ")
                    continue
            
                break    
            password=input ("create your password\n")
            private_code = input ("enter your private code. eg what's your favorite color\n") 
            hashed_private_code=hash_password(private_code)
            if any(u["phone"]== phone for u in user_crindentials):
                print ("an account with this number already exists")
            else:

                print ("account created ")
                user_crindentials.append({"name": name, "phone": phone, "private_code": hashed_private_code, "password": hash_password(password)})
                save_user()
    elif menu == ("2"):
            
            while counter <3:
                name= input ("enter your name \n")
                password= input ("enter your password\n")
                found =False
                for u in user_crindentials:
                    if u["name"]== name and u["password"] ==hash_password(password):
                        found = True
                        print(" login successful \n")
                        break
                if found:
                    break    
                else :
                    counter +=1
                    print("invalid username or password ")   
                    print("try again", counter)
                    
    elif menu == ("3"):
        name = input ("enter your name\n")
        matched_user= None
        for u in user_crindentials:
            if u ["name"] == name:
                matched_user=u
                break
        if matched_user is not None:
            private_code= input ("enter your private code\n")
            if matched_user["private_code"]== hashed_private_code:
                print ("successful login")
            else :
                print ("invalid private code")
        else:
            print (name, "can not be found")
            phone = input ("enter your number\n")
            private_code= input ("enter your privat code\n")

            recovery_user= None
            for u in user_crindentials:
                if u ["phone"] == phone and u ["private_code"]== hashed_private_code:
                    recovery_user=u
                    break        
            if recovery_user is not None:
                print ("successful login")
            else:
                print ("no accout found")
    elif menu == ("4"):
        phone = input (" enter the number associated with the account\n")
        account = None

        for u in user_crindentials:
            if u ["phone"] == phone:
               account= u
               break
        if account is None:
            print ("no account found with this number")

        else :
            private_code= input("enter your private code \n")
            if account ["private_code"] == hashed_private_code:
                print ("private code verified successful")

                new_password = input ("enter your new password\n")
                account ["password"] = hash_password ( new_password)
                save_user()
                print("password chnge successful")
            else:
                print ("incorrect private code ")

    elif  menu == ("5"):
        log_out = print ( name ,"do you want to log out ")
        log_out=input (" yes or no \n")
        if log_out == ("yes"):
            print ("successful loged out")
            
        elif  log_out == ("no"):
              print ("still loged in ")
        else:
            print ("invalid option ")      


        
            
                  




                




                    






        

