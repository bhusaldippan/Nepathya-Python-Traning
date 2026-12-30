credit_card = input("Enter your credit card Number : ")
if len(credit_card) != 16:
    print("Credit Card Number must be 16 digit")
else :
    credit_card.strip()
    hide = "*" * 12 + credit_card[-4:]
    print("Orginal Credit Card Number : ", credit_card)
    print("Masked Credit Card Number : ", hide)
