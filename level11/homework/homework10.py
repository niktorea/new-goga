# 10)შექმენი ფუნქცია check_temperature(temp).

# ფუნქციას გადაეცემა ტემპერატურა.
# - თუ ტემპერატურა 30-ზე მეტია, დაბეჭდოს "Hot weather".
# - თუ ტემპერატურა 15-დან 30-მდეა, დაბეჭდოს "Warm weather".
# - სხვა შემთხვევაში დაბეჭდოს "Cold weather".


def check_temperature(temp):
    if temp > 30 :
        print("hot weather")
    elif temp >= 15 and temp <= 30: 
        print("warm waether")
    else:
        print("cold weather")
check_temperature(12)