import random
chance = [2,3,5,]
print("=" * 65)
print("               🎮 WELCOME TO RACE TO 20 🎮")
print("=" * 65)
while True :
 num = 0
 choice = input("""
 choose your preference

 📖 1. Yes, Show Instructions
 ▶  2. No, Start the Game
 🛑 3. Exit 

 Enter your choice (1/2/3): """)

 if choice == "1":
    print("""
═════════════════════════════════════════════════════════════════
                     📜 GAME INSTRUCTIONS
═════════════════════════════════════════════════════════════════

🎯 OBJECTIVE
Be the first to reach Position 20 before the AI.

🎮 HOW TO PLAY
• The cursor starts at Position 0.
• You and the AI take turns moving the cursor.
• On your turn, enter ONLY one of these numbers:
      ➜ 2
      ➜ 3
      ➜ 5

🔄 WRAP-AROUND RULE
If a move goes beyond 20, it wraps back to the beginning.

Example:
Cursor = 18
Move = 5
New Position = 3

🤖 AI TURN
After every valid move, the AI immediately makes its move.

🏆 WINNING
Reach Position 20 before the AI.

💀 LOSING
If the AI reaches Position 20 first, you lose.

⚠ IMPORTANT
• Only enter: 2, 3, or 5.
• Any other input is invalid.
• Plan your moves carefully—the AI won't go easy on you!

═════════════════════════════════════════════════════════════════
                🍀 GOOD LUCK & HAVE FUN! 🍀
═════════════════════════════════════════════════════════════════
""")
 elif choice == "2":
  print("\n🚀 Great! Let's begin the game!\n")
  while num != 20 :
    n = int(input("Enter number : "))
    move = False
    match n :
        case 2 :
            if num + 2 <= 20 :
                num += 2
                move = True
            else :
                num = num + 2 - 20
                move = True
        case 3 :
            if num + 3 <= 20 :
                num += 3
                move = True
            else :
                num = num + 3 - 20
                move = True
        case 5 :
            if num + 5 <= 20 :
                num += 5
                move = True
            else :
                num = num + 5 - 20
                move = True
        case __ :
            print( "Invalid input Try again")

    if num == 20 :
        print("Cursor on",num)
        print("You Win")
        break
    
    if move :
        if num + 2 == 20 :
            a = 2
        elif num + 3 == 20 :
            a = 3
        elif num + 5 == 20 :
            a = 5
        else :
            a = random.choice(chance)
        match a :
            case 2 :
                if num + 2 <= 20 :
                    num += 2
                else :
                    num = num + 2 - 20
            case 3 :
                if num + 3 <= 20 :
                    num += 3
                else :
                    num = num + 3 - 20
            case 5 :
                if num + 5 <= 20 :
                    num += 5
                else :
                    num = num + 5 - 20
        if num == 20 :
            print("AI move",a)
            print("Cursor on",num)
            print("You lose")
            break
        else :
            print("Your move",n)
            print("AI move",a)
            print("Cursor on",num)
            print("\n","*"*28,"\n")

 elif choice == "3":
    break
 
 else:
    print("\n⚠ Invalid choice. Starting the game...\n")
