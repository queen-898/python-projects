
user_info = {
    "name" : " ",
    "email" : " ",
    "contact" : " ",
    "password" : " ",
    
}

def user_data():
    print("-" * 40)
    print(f"Welcome to DashBoard : \n Name : {user_info['name']} \n Email : {user_info['email']} \n Contact : {user_info['contact']}")

def reset_pass():

    print("\nPassword Reset")
    print("-" * 40)

    new_password = input("Enter your new password: ")
    confirm_password = input("Confirm your new password: ")

    if new_password == confirm_password:
        user_info["password"] = new_password
        print("Password successfully changed!")

        login()  

    else:
        print("Password does not match!")
        reset_pass()

    

def login():
        print("-"*40)
        print("Please try to login...")
        print("-" * 40)
        login_id = input("Enter your email/contact number to login : ")
        
        if login_id == user_info["email"] or user_info["contact"]:

            password = input("Enter your password : ")
            if password == user_info['password']:
                 user_data()
            else:
                 print("-"*40)
                 choice = input("Password is wrong. Do you want to reset is your password? (yes/ no) : ").lower()
                 print("-"*40)
                 if choice == "yes" or "y":
                
                    reset_pass()
                 else:
                    print("Password Wrong...")
        else:
            print("Invalid Email/Contact...")

def reg(name,email,contact,password):

    user_info["name"] = name
    user_info["email"] = email
    user_info["contact"] = contact
    user_info["password"] = password
    print("-"*40)
    print("Your Successfully Registered")

    login()

def main():

    print("Registration Form : ")
    print("-"*40)

    name = input("Enter your name : ")
    email = input("Enter your email id : ")
    contact = input("Enter your contact number : ")
    password = input("Enter your password : ")
    confirm_password = input ("Confirm your password : ")

   

    if password == confirm_password:
        reg(name,email,contact,password)       

    else:
        print("-"*40)
        print("Invalid Confirm Password...")

    
   

if __name__ == "__main__":
    main()