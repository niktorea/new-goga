# 8)შექმენი ფუნქცია check_grade(name, score).

# ფუნქციას გადაეცემა მოსწავლის სახელი და ქულა.

# ფუნქციამ უნდა შეამოწმოს ქულა და გამოიტანოს შესაბამისი შეფასება:
# - 90-100 → "Excellent"
# - 70-89 → "Good"
# - 50-69 → "Average"
# - 0-49 → "Failed"
# შედეგი უნდა გამოიყურებოდეს ასე:
# Student: Nika
# Score: 85

def check_grade(name,score):
    if score >= 90 and score <= 100 :
        print("Excellent")
    elif score >= 70 and score <= 89 :
        print("Good")
    elif score >= 50 and score <= 69 :
        print("Average")
    elif score >= 0 and score <= 49 :
        print("Failed")
check_grade("nika",85)
check_grade("wefwf",99)
check_grade("rgfec",56)
check_grade("bqwr",21)