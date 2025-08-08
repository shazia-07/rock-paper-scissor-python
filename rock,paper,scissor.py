import random
def play_game():
    game_option =["rock", "paper", "scissors"]
    
    choice = int(input("1 for rock 2 for paper 3 for scissors: "))
    if choice not in range(1,4):
         print("invlid number")
         return
    print("your choice",game_option[choice -1])
    ai_choice = random.randint(1,3)
    print("ai choice",game_option[ai_choice -1])

    current_combination = [choice,ai_choice]

    winning_combination = [[1,2],[2,3],[3,2]]

    if choice == ai_choice:
        print("its draw")
    else:
        if current_combination in winning_combination: 
            print("you won")
        else:
            ("you didnt won")
play_game() 

while input("do you to play again (yes/no)").lower() == "yes":
    play_game()

print("thanks for playing")