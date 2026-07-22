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

while chance > 0 :
    problem = random.choice(Obstacles)
    print(problem)
    print(position)
    move = int(input("Your move: "))
    if time.time() - start >= 120:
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
          chance -=1
    else :
          score += 1

print("Your score is",score)
