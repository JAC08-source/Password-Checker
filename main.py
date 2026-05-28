import hashlib, requests, getpass
#------------------------ xxxxxxxxxxxxxxxxxxxxx ------------------------#               >         template for comments xd 


#------------------------ Take the user's password as a variable ------------------------#
UserPassword=getpass.getpass("Enter Password: ")


#------------------------ Hash it for comparison to HIBP's api ------------------------#
hash = hashlib.sha1(UserPassword.encode()).hexdigest().upper() 
#encode converts the password into bytes, because sha1 works on bytes rather than strings
#hashlib.sha1 runs the sha1 hash on the password 
#hexdigest converts this hash data into a hex string
#upper makes it uppercase bcs so does hipb 


#------------------------ Get the prefix and suffix of that because we don't wanna send someone's password entirely ------------------------#
prefix = hash[:5] #part we send to hibp
suffix = hash[5:]


#------------------------ Create a variable for all passwords in HIBP's api that have the same hashed prefix (5 starting characters) as our user's password ------------------------#
response = requests.get(f"https://api.pwnedpasswords.com/range/{prefix}") 


#------------------------ Check if the password's hash is in the results from HIBP ------------------------#
for line in response.text.splitlines(): #response.text is all the data that hibp sent back, splitlines converts it into a list of individual lines to be looped through 
    parts = line.split(":") #splits the lines into 2 items from : + stores that in parts 
    h = parts[0] #the suffix of the password in the api 
    count = parts[1] #the amount of times that the password has appeared 
    if h == suffix: #compares the password we have to the database 
        print(f"Your password has been seen {count} times")
        break
else:
    print("Not found in any breaches")


