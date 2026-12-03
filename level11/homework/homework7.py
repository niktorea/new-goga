# 7)შექმენი ფუნქცია check_number(number).

# ფუნქციას გადაეცემა ერთი რიცხვი.

# ფუნქციამ უნდა შეამოწმოს:
# - თუ რიცხვი დადებითია, დაბეჭდოს "Positive".
# - თუ რიცხვი უარყოფითია, დაბეჭდოს "Negative".
# - თუ რიცხვი ნულის ტოლია, დაბეჭდოს "Zero".

# გამოიძახე ფუნქცია 3 ჯერ სხვადასხვა რიცხვებით

def check_number(number):
    if number < 0 :
        print("დადებითი")
    elif number > 0 :
        print("უარყოფითი")
    else:
        print("ნული")
check_number(1)
check_number(-1)
check_number(0)