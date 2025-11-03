# subject + Action + Place

import random

subject =[
    "Sharukh Khan",
    "Virat Kohli",
    "Nirmala Tai",
    "Mesarrati Car",
    "Prime Minister Moody",
    "Auto Rishkaw Driver From New Delhi"
]

action = [
    "launches",
    "kills",
    "crashes",
    "launches- Missile",
    "Announces",
    "Fires"
]

place = [
    "India",
    "Germany",
    "USA",
    "China",
    "Japan",
    "Russia"
]

while True:
    subject_name=random.choice(subject)
    action_name=random.choice(action)
    place_name=random.choice(place)
    print(f"Breaking News: {subject_name} {action_name} {place_name}",end="\n\n")
    user_input=input("Do you want to continue? (y/n): ")
    user_input=user_input.lower().strip()
    if user_input=="n":
        break

print(f"Thank you for using Fake News Headline Generator. Have a nice day!")
