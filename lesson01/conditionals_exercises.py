##Grade Scorer
"""
score = int(input("What is your test score? "))
grade = ""

if score > 100 or score < 0:
    grade = "Invalid score"
elif score >= 90:
    grade = "A"
elif score >= 80:
    grade = "B"
elif score >= 70:
    grade = "C"
elif score >= 60:
    grade = "D"
elif score < 60:
    grade = "F"

print(grade)
"""

##Leap Year?
"""
year = int(input("What is the year you want to test? "))
leap_year = False
if year % 4 == 0:
    if year % 100 == 0 and year % 400 != 0:
        leap_year = False
    if year % 100 == 0 and year % 400 == 0:
        leap_year = True
    if year % 100 != 0:
        leap_year = True
print(leap_year)
"""

##Port Check
"""
port = int(input("What is the port you want to check? "))
category = "invalid"
if port >= 1 and port <= 1023:
    category = "well-known"
elif port > 1023 and port <= 49151:
    category = "registered"
elif port > 49151 and port <= 65535:
    category = "dynamic"
print(category)
"""

##Temperature Feel
"""
temp = int(input("What's the current temperature? "))
humidity = int(input("What's the current humidity in %? "))
if temp > 30 and humidity > 70:
    print("Muggy")
elif temp > 30 and humidity <= 70:
    print("Hot")
else: print("Fine")
"""

##Password check
password = input("What password do you want to use? ")
rating = ""

if len(password) < 8:
    rating = "weak"
elif len(password) >= 8 and len(password) <= 11:
    rating = "medium"
elif len(password) >= 12 and password != password.lower() and ("1" or "2" or "3" or "4" or "5" or "6" or "7" or "8" or "9" or "0") in password:
    rating = "strong"

print(rating)