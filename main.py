import hashlib, requests, getpass

#------------------------xxxxxxxxxxxxxxxxxxxxx------------------------#               >         template for comments xd 


#------------------------Strength levels for passwords------------------------#
LEVELS=["Very Weak", "Weak", "Fair", "Good", "Strong", "Very strong"]

#------------------------Take the user's password as a variable------------------------#
UserPassword=getpass.getpass("Enter Password: ")
#------------------------Hash it------------------------#
hash = hashlib.sha1(UserPassword.encode()).hexdigest().upper()

#------------------------Get the prefix and suffix of that because we don't wanna send someone's password entirely------------------------#
prefix = hash[:5]
suffix = hash[5:]


#------------------------Create a variable for all passwords in HIBP's api that have the same hashed prefix as our user's password------------------------#
response = requests.get(f"https://api.pwnedpasswords.com/range/{prefix}")


# Check if your hash is in the results
for line in response.text.splitlines():
    h, count = line.split(":")
    if h == suffix:
        print(f"Pwned! Seen {count} times")
        break
else:
    print("Not found in any breaches")


