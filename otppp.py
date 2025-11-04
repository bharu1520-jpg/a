from twilio.rest import Client
import random

# Step 1: Generate a random 6-digit OTP
otp = str(random.randint(100000, 999999))

# Step 2: Twilio credentials (replace with your actual credentials)
account_sid = 'your_account_sid'
auth_token = 'your_auth_token'
twilio_number = '+1234567890'  # Your Twilio phone number
friend_number = '+91xxxxxxxxxx'  # Your friend's phone number

# Step 3: Send the OTP via SMS
client = Client(account_sid, auth_token)

message = client.messages.create(
    body=f"Your OTP is: {otp}",
    from_=twilio_number,
    to=friend_number
)

print(f"OTP sent successfully! SID: {message.sid}")