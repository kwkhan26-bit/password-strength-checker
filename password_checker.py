#Password Strength Checker

# Evaluates a password based on length and character composition.
# Classifies passwords as weak, medium, or strong and provides
# feedback on missing requirements.

def check(password):
    lower1=False
    upper1=False
    digit1=False
    symbol1=False
    
    for x in password:
        if 'A'<= x <= 'Z':
            upper1=True
        elif 'a'<= x <= 'z':
            lower1=True
        elif '0' <= x <= '9':
            digit1=True
        else:
            symbol1=True
    
    score=0
    if len(password)>=8:
        score+=1
    else:
        print("Password must be atleast 8 characters long.")
    if upper1:
        score+=1
    else:
        print("Password should have atleast one uppercase letter.")
    if lower1:
        score+=1
    else:
        print("Password should have atleast one lowercase letter.")
    if digit1:
        score+=1
    else:
        print("Password should have atleast one digit")
    if symbol1:
        score+=1
    else:
        print("Password should have atleast one symbol")
        
    print()
    
    if score<=2:
        print("Your password is weak")
    elif score<=4:
        print("Your password is of medium strength")
    else:
        print("Your password is strong")
        
        

def main():
    while True:
        password= input("Please enter you password (or type 'exit' to quit): ")
        if password=='exit':
            break
        else:
            check(password)
    
    
main()
    
