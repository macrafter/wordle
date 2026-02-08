import random

guess_left = 0

#reads common words text file with 1200ish words and assigns to list for The Chosen Word 
with open("words_common.txt") as f:
    common_words = [w.strip() for w in f]
    
#reads text file with all acceptable guesses
with open("valid_words.txt") as f:
    valid_words = [w.strip() for w in f]

while True:

  print('''-------WORDLE-------
1.Play
2.Exit''')

  strt_choice = input("Enter (1-2):")
  while(strt_choice != '1' and strt_choice != '2'):
    strt_choice = input("Invalid! Enter 1 or 2:")

  if(strt_choice == '2'):
    break
  
  target = common_words[random.randint(0, len(common_words))]
  crct_guesses = list()
  wrng_guesses = list()
  crct_pos = list()
  
  print('''--------------------------------------------------------------
Choose a difficulty setting:
1.Easy
2.Medium
3.Hard
4.Extreme''')
  
  while True:
    choice = int(input("Enter your choice (1-4):"))

    if(choice > 4 or choice < 1):
      print("Enter a number between 1 - 4")
      continue
    
    if(choice == 1):
      guess_left = 8
    elif(choice == 2):
      guess_left = 6
    elif(choice == 3):
      guess_left = 5
    elif(choice == 4):
      guess_left = 4

    break
      
  while guess_left > 0:
    print("Guesses left:", guess_left)
    guess = input("Enter your guess:").lower()
    
    if(len(guess) != 5):
      print("The word must consist of 5 letters!")
      continue
      
    if guess not in valid_words:
      print("Not in word list!")
      continue
    
    for i in range(5):
      if guess[i] in target:
        
        #Letter is present in the chosen word
        if guess[i].upper() not in crct_guesses:
            crct_guesses.append(guess[i].upper())
        
        #Letter is at the correct position
        if guess[i] == target[i] and i not in crct_pos:
          crct_pos.append(i)
          
      else:
        if guess[i].upper() not in wrng_guesses:
          wrng_guesses.append(guess[i].upper())
    
    #Prints the letters in correct positions
    print('.', end = '')
    for i in range(5):
      if(i not in crct_pos):
        print('_.', end = '')
      else:
        print(target[i].upper(), '.', sep = '', end = '')
    print()
    
    print("Correct Guesses:", end = '')
    for i in crct_guesses:
      print(i, ',', sep = '', end = ' ')
    print()
    
    print("Letters not in the word:", end = '')
    for i in wrng_guesses:
      print(i, ',', sep = '', end = ' ')
    print()

    if guess == target:
      print("The Guess was Correct!")
      print("You Win!")
      break
    
    #Border between guesses
    print("--------------------------------------------------------------")
      
    guess_left -= 1
  else:
    print("You ran out of guesses!")
    print("The word was:", target)

    
#print("__A__")
#print("Correct Guesses:T,R")
#print("Letters not in the word:P,W,G")