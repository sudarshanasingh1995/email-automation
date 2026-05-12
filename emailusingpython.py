import smtplib

print("Welcome to my email sender!")

# Get inputs from the user
my_email = input("Enter your email: ")
my_password = input("Enter your password: ")

receiver = input("Who do you want to send this to? ")
subject = input("Subject: ")
message = input("Message: ")

# Put subject and message together
email_text = f"Subject: {subject}\n\n{message}"

print("Sending...")

# Connect to the gmail server
server = smtplib.SMTP("smtp.gmail.com", 587)
server.starttls() # Make it secure

# Login to the account
server.login(my_email, my_password)

# Send the email
server.sendmail(my_email, receiver, email_text)

# Close the connection
server.quit()

print("Done!")
