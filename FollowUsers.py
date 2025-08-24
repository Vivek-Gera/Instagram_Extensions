from instagrapi import Client
import time
import random
import os

# Credentials (keep private on your system)
USERNAME = "your_username_here"
PASSWORD = "your_password_here"

# File to track followed accounts
FOLLOWED_FILE = "followed.txt"

# Load already-followed usernames from file
def load_followed():
    if os.path.exists(FOLLOWED_FILE):
        with open(FOLLOWED_FILE, "r") as f:
            return set(line.strip() for line in f.readlines())
    return set()

# Save a new username to file
def save_followed(username):
    with open(FOLLOWED_FILE, "a") as f:
        f.write(username + "\n")

# Initialize client
cl = Client()

# Ask for Google Authenticator 2FA code
verification_code = input("Enter your 2FA code from Google Authenticator: ")

# Login
cl.login(USERNAME, PASSWORD, verification_code=verification_code)
print("Logged in successfully :)")

# Target account
target_username = "username of the public profile"
target_user_id = cl.user_id_from_username(target_username)

# Get followers (adjust amount as needed)
followers = cl.user_followers(target_user_id, amount=200)  # safer to start small

print(f"Found {len(followers)} followers of {target_username}")

# Load history of already-followed users
already_followed = load_followed()

# Loop and follow only new accounts
for user_id, user_info in followers.items():
    if user_info.username in already_followed:
        print(f"Skipping (already followed): {user_info.username}")
        continue
    try:
        cl.user_follow(user_id)
        print(f"Followed: {user_info.username} :)")
        save_followed(user_info.username)
        time.sleep(random.randint(40, 90))  # random delay
    except Exception as e:
        print(f"Error with {user_info.username}: {e}")
