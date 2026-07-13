import random
print("welcome to rock, paper, scissors!! \n")
rock = '''
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
'''

paper = '''
    _______
---'   ____)____
          ______)
          _______)
         _______)
---.__________)
'''

scissors = '''
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
'''

#Write your code below this line 👇
user_choice=int(input("what will you choose? 0 for rock, 1 for paper, 2 for scissors \n"))
if user_choice==0:
  print(rock)

if user_choice==1:
  print(paper)
  
if user_choice==2:
  print(scissors)

lst=[rock,paper,scissors]
length=len(lst)
computer_choice=random.randint(0,length-1)
print(lst[computer_choice])

if user_choice==computer_choice:
  print("draw!")

if user_choice>computer_choice and computer_choice !=0:
  print("You win!")
  
if user_choice==0 and computer_choice==2:
  print("You win!")

elif user_choice<computer_choice:
  print("you Lose!")

if computer_choice==0 and user_choice==2:
  print("you lose!")
