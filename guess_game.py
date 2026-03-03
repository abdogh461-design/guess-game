import random
W = random.randint(1,100)
turns = 0
if turns <10:
  while True :
    N = float(input('enter your guess here: '))
    if W == N:
        print('Congratulations you are the winner')
        print(f"it took you {turns} turns to find the right number")
        break
    elif N > W:
        print('Your guess is too high, try again')
        turns += 1
    elif N < W:
        print('Your guess is too low, try again')
        turns += 1
else:
   print("hahahah loser")
    