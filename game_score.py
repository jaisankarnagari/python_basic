# Input Collection: Prompt the user to enter the player's name and store it as a string
# Numeric Input Processing: Accept the number of games played and convert it to an integer data type
# Score Data Entry: Collect the total score achieved and store it as an integer
# Computation: Calculate the average score per game using division

payer_name = input("Enter Player's name:")

nof_games_played = int(input("Enter the number of games played:"))

score1=int(input("Enter score1:"))
score2=int(input("Enter score2:"))
score3=int(input("Enter score3:"))

total_score = score1 + score2 + score3
avg_score = total_score/3

print(f"Player:{payer_name}")
print(f"Games Played:{nof_games_played}")
print(f"Total Score:{total_score}")
print(f"Average Score:{avg_score}")