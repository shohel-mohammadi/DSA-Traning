no = input("Enter mobile number: ")

if no.isdigit():
    if len(no) == 10:
        if no.startswith("6") or no.startswith("7") or no.startswith("8") or no.startswith("9"):
            print("Valid mobile number")
        else:
            print("Invalid mobile number")
    else:
        print("Mobile number must contain 10 digits")
else:
    print("Only digits are allowed")