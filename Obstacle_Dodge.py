import random
import time

m = chr(0x1f6b6) #🚶‍➡️
s = chr(0x1f6a7) #🚧
s1 = f"{s}|  |  "
s2 = f"  |{s}|  "
s3 = f"  |  |{s}"
Obstacles = [s1,s2,s3]
score = 0
pm = f"  |{m}|  "
pl = f"{m}|  |  "
pr = f"  |  |{m}"
position = pm
chance = 1
start = time.time()

print("=" * 55)
print("        🎮 WELCOME TO OBSTACLE DODGE! 🚶")
print("=" * 55)
print()

while True :
 choice = int(input("""
 choose your preference

 📖 1. Yes, Show Instructions
 ▶  2. No, Start the Game
 🛑 3. Exit 
2
 Enter your choice (1/2/3): """))

 if choice == 1:
    print()
    print("=" * 55)
    print("             📜 GAME INSTRUCTIONS")
    print("=" * 55)
    print()
    print("🎯 OBJECTIVE")
    print("Avoid the 🚧 obstacles and survive as long as you can!")
    print()
    print("🎮 CONTROLS")
    print("  4  ➜  Move Left  ⬅️")
    print("  8  ➜  Stay in the Middle  ⬆️")
    print("  6  ➜  Move Right ➡️")
    print()
    print("🛣️ HOW TO PLAY")
    print("• 🚶 represents YOU.")
    print("• 🚧 appears in one of the three lanes every turn.")
    print("• Enter the correct move to dodge the obstacle.")
    print("• Hitting a 🚧 ends the game immediately!")
    print("• Every successful dodge earns ⭐ 1 point.")
    print()
    print("⏱️ TIME LIMIT")
    print("You have only 30 seconds to score as many points as possible!")
    print()
    print("🏆 CHALLENGE")
    print("Stay alert, trust your reflexes, and aim for the highest score!")
    print()
 elif choice == 2:
    print("\n🚀 Great! Let's jump straight into the game.")
    while chance > 0 :
       problem = random.choice(Obstacles)
       print(problem)
    #print("  |  |  ")
       print(position)
       move = int(input("Your move: "))
       if time.time() - start >= 30:
        print("\n⏰ Time's Up!")
        print("Your score is",score)
        break

       if position == pm :
          match move :
               case 4 :
                    position = pl
               case 6 :
                    position = pr
               case 8 :
                    position = pm
               case __ :
                    print("invalid move. try again")

       elif position == pr :
          match move :
               case 4 :
                    position = pm
               case 8 :
                    position = pr
               case __ :
                    print("invalid move. try again")

       else :
          match move :
               case 8 :
                    position = pl
               case 6 :
                    position = pm
               case __ :
                    print("invalid move. try again")

       man = position.find(m)
       caution = problem.find(s)

       if man == caution :
          print("\nOops! you lose...")
          print("Your score is",score)
          chance -=1
       else :
          score += 1
 elif choice == 3:
    break
 else :
     print("\n⚠ Invalid choice. Starting the game...\n")


