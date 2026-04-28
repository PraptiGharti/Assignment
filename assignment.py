""" 
Using Methods:
upper(), lower(), title()
capitalize(), swapcase()

"""
# To display the name in proper title format

user_name = "rahUl DahaL"
print(user_name.title())

# Take a password input 'Pass@123' and convert it for comparison

user_password = "Pass@123"
new = user_password.lower()
print(new. islower())

# Display "spider-man no way home" in title case on ticket

movie_name = 'spider-man no way home'
print(movie_name.title())

# Take input 'annual sports day' and display in all capital letters

heading = "annual sports day"
print(heading.upper()) 

# Takes the sentence 'hELLO wORLD'and swap every letter's case

text = "hELLO wORLD"
print(text.swapcase())

"""
Using Methods: find(), index(), count(),
startswith(), endswith()

"""
# To find the first position where the word 'error' in log message

log_message = "System error detected, error coded 404"
print(log_message.find("error"))

# WAP to check whether entered email ends with
# '@gmail.com'
email = "user12@gmail.com"
print(email.endswith("@gmail.com"))

# To count how many times word'free' appears in the message

message = "Get free stuff, free gifts and free coupons now!"
count = message.count("free")
print(count)

# To check whether a website link starts with "https"

link = "https://www.abcde.com"
print(link.startswith("https"))

# Using 'in' operator check whether keyword 'Python' is present or not

resume_text = "I have experience in Python, Java, and SQL."
if "Python" in resume_text:
    print("Found")
else:
    print("Not found")


# To find the word "FAILED" in the message

bank_msg = "Transaction FAILED due to low balance"
print(bank_msg.index("FAILED"))

# To check whether the file is pdf and print the result

file_name = "budget_report.pdf"
if file_name.endswith("pdf"):
    print("File is pdf")
else:
    print("File is not pdf")


# To check whethr phone number starts with Nepal country code and print the result

phone_number = '+977-9841123111'
if phone_number.startswith("+977"):
    print("Nepal country code")
else:
    print("Not Nepal country code")


# To check whether the URL belongs to government website and print the result

URL = "https://www.moha.gov.np/"         
if ".gov" in URL:
    print("It belongs to government website")
else:
    print("It doesn't belong")


"""
Using Methods: replace(), strip(), lstrip()
rstrip()
"""
# To remove extra space from cusromer feedback

feedback = " Great service!"
print(feedback.strip())

# To replace word 'hate' with '****'

chat = "I hate this, hate it completely"
print(chat.replace("hate", "****"))

# To remove leading slashes

filename = "///student_records.pdf"
print(filename.lstrip("/"))

# To clean the right side using rstrip() and remove symbol

price = "Price: $120.33 "
#removing trailing space
clean = price.rstrip() 
#removing symbol
clean = clean.replace("$","")
print(clean)

# To remove all dashes from number using replace()

ph_number = "+977 984-123-4567"
print(ph_number.replace("-",""))

"""
Using methods: split(), join()
"""

# To split student data into individual fields and display each on new line

student_data = "Aarav,22,Kathmanndu,Computer Science"
fields = student_data.split(",")

for field in fields:
    print(field)


# To join with #prefix

hashtags = "Python, Coding, Nepal, Tech"
data = "#".join(hashtags.split(", "))
print("#" + data)

# To split and count the total number of passengers

passenger_names = "Ram, Shyam, Hari, Sita"
name = passenger_names.split(",")
count = len(name)
print(count)

# To join the sentence with a space to form a proper sentence

words = ['The', 'flight', 'departs', 'at', '6AM']
form = " ".join(words)
print(form)

"""
Using Methods:isdigit(), isalpha(), isalnum(), isspace(),
isupper(), islower()
"""
# To check whether entered age contains only digits

age = "25abc"
print(age.isdigit())

# To check that username contains only letters and numbers, no special characters

user_name = "Amy@123"
if user_name.isalnum():
    print("Valid username")
else:
    print("Invalid username")


# To check that the student's name contain alphabets only

field_name = "Jack"
print(field_name.isalpha())

# To check whether the user's PIN is all uppercase letters

user_PIN = "ApET"
if user_PIN.isupper():
    print("Verified")
else:
    print("Not verified")


# To check whether the user enterd only spaces

blank_field = "     "
print(blank_field.isspace())