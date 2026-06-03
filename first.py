game = ["rock", "paper", "scissors"]

p1 = int(input('Player 1 (0=rock, 1=paper, 2=scissor):'))
p2 = int(input('Player 2 (0=rock, 1=paper, 2=scissor):'))



if p1==p2:
    print('Draw')

elif(p1==0 and p2==2) or (p1==1 and p2==0) or (p1==2 and p2==1):
  print('Player 1 wins')

else:
   print('Player 2 wins')