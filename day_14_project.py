import random
from ex_2 import data
from ex_1 import logo, vs
random_a = random.choice(data)
a_name = random_a["name"]
a_description = random_a["description"]
a_follower = random_a["follower_count"]
a_country = random_a["country"]
un_guessed = 0
score = 0
keep_looping = True
print(logo)
while keep_looping:
    print(f"Compare A: {a_name}, {a_description}, from {a_country}.")
    print(vs)
    random_b = random.choice(data)
    b_name = random_b["name"]
    b_description = random_b["description"]
    b_follower = random_b["follower_count"]
    b_country = random_b["country"]
    print(f"Against B: {b_name}, {b_description}, from {b_country}.")
    print(f"a = {a_follower} and b = {b_follower}")
    guess = input("Who has more follower?  ").lower()
    if guess == "a":
        guess = a_follower
        un_guessed = b_follower
    else:
        guess = b_follower
        un_guessed = a_follower
    if guess > un_guessed:
        #clear_console
        a_country = b_country
        a_follower = b_follower
        a_name = b_name
        score += 1
        print(f"You're right! Current score: {score}.")
    elif guess == un_guessed:
        a_country = b_country
        a_follower = b_follower
        a_name = b_name
    else:
        # clear_console
        keep_looping = False
        print(f"Sorry, that's wrong Your Final score: {score}.")