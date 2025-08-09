import random
"""

from ex_2 import data
from ex_1 import vs, logo
import os
score = 0
a = random.choice(data)
ansewr = True
print(logo)
while ansewr:
   # if score > 0:
      #  print(f"You're right! current score: {score}")
    print(f'Compare A: {a["name"]}, {a["description"]}, from{a["country"]}.')
    print(vs)
    b = random.choice(data)
    print(f'Compare B: {b["name"]}, {b["description"]}, from{b["country"]}.')
    user_answer = input("Who has more followers? type 'A' or 'B': ").lower()
    os.system('clear')
    if ((user_answer == 'a') and (a["follower_count"] > b["follower_count"])) or ((user_answer == 'b') and (b["follower_count"] > a["follower_count"])):
        score += 1
        print(f"You're right! current score: {score}")
        a = b
    else:
        ansewr = False
        print(f"sorry that's wrong final_score: {score}")
        """
row1 = ["⬜", "⬜", "⬜"]
row2 = ["⬜", "⬜", "⬜"]
row3 = ["⬜", "⬜", "⬜"]
mmap = [row1, row2, row3]
print(f" {row1}\n {row2}\n {row3}")
a = input("Where do you want to put the treasure? "
          "Navigate by Specifying the column, & row\nlike "
          "(column2,row3) would be entered as 23 \n")
b = int(a[0]) - 1
c = int(a[1]) - 1
d = mmap[c]
d[b] = " X"
print(f" {row1}\n {row2}\n {row3}")












