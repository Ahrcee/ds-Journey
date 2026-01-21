password = "27378hjhjjkkk"

print(len(password))

if len(password) < 8:
    print("your password is too short")

#############

text = """
I have been waking up early
I have no money
I live to relive
Stay I am here with thy
"""

print(text.count("I"))

phone = "+2348181470426"
print(phone.replace("+234", "080"))

details = "968-Maria, ( D@t@ Engineer ) ;; 27y  "
print(f"name:{details[4:9].lower()} | role:{details[13:26].replace("@", "a").lower()} | age:{details[32:34]}")

print(details.isalpha())