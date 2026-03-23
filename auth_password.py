password = "helloYehia"

for a in range(3):
    psw = input("Enter you password")
    b = 2
    if(psw == password):
        print("Access Granted")
        break
    else:
        print("Access Denied!", b-a)
        continue
print("Try again...")