from instagrapi import Client

# Credentials (keep private on your system)
USERNAME = "your_username_here"
PASSWORD = "your_password_here"

# Initialize client
cl = Client()

# Ask for 2FA code (if enabled)
verification_code = input("Enter your 2FA code from Google Authenticator: ")

# Login
cl.login(USERNAME, PASSWORD, verification_code=verification_code)
print("Logged in successfully :)")

# Get your user ID
user_id = cl.user_id_from_username(USERNAME)

# Get followers and following
followers = cl.user_followers(user_id)
following = cl.user_following(user_id)

followers_set = set([user.username for user in followers.values()])
following_set = set([user.username for user in following.values()])

# Who you follow but they don't follow you back
not_following_back = following_set - followers_set

# Who follows you but you don't follow back
not_followed_back = followers_set - following_set

# Print results
print("\nTotal Followers:", len(followers_set))
print("Total Following:", len(following_set))
print("\nNot Following Back (you follow them):", len(not_following_back))
for u in sorted(not_following_back):
    print(" -", u)

print("\nNot Followed Back (they follow you):", len(not_followed_back))
for u in sorted(not_followed_back):
    print(" -", u)
