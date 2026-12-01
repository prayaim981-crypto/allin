# Write a program that asks the user for their role ("admin", "employee", or "guest") and prints the access they get:

# admin → "Full access to all systems"
# employee → "Access to internal systems only"
# guest → "Access to public Wi-Fi only"
# anything else → "Unknown role, access denied"

# role=input("enter your role").lower()
# if role=="admin":
#     print("Full access to all systems")
# elif role=="employee":
#   print("access to internal system only")
# elif role=="guest":
#    print("access to public wifi only")
# else:
#    print("unknown role,access denied")


username=input("enter your username")
if username=="admin":
    password=input("enter your password")
    if password=="123":
        print("login succesfully")
    else:
        print("login unsuccesful")
else:
    print("enter valid username")




