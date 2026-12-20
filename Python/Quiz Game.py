def new_game():
   guesses=[]
   correct_guesses=0
   question_num=1

   for key in questions:
       print("_____________________")
       print("Q. "+str(question_num))
       print(key)

       for i in options[question_num-1]:
         print(i)
       guess=input("A, B, C or D?: ").upper()
       guesses.append(guess)

       correct_guesses += check_answer(questions.get(key), guess)
       question_num+=1

   display_score(correct_guesses, guesses)



def check_answer(answer, guess):
   if answer == guess:
     print("You're correct!")
     return 1
   else:
     print("You're wrong!")
     return 0

def display_score(correct_guesses, guesses):
  print("_____________________")
  print("RESULTS")
  print("_____________________")

  print("Answers: ", end = " ")
  for i in questions:
     print(questions.get(i),end=" ")
  print()

  print("Guesses: ", end=" ")
  for i in guesses:
     print(i, end=" ")
  print()
  print()
  score=correct_guesses/len(questions)*100
  print("Your score is "+str(score))



def play_again():
  response=input("Do you want to play again(yes/no)?").lower()
  if response=="yes":
     return True
  else: return False

questions = {"1+1=?: ": "A",
            "2+2=?: ": "A",
            "3+3=?: ": "B",
            "4+4=?: ": "B",
            "5+5=?: ": "C"
            }

options = [["A. 2", "B. 2.1", "C. 2.2", "D. 2.3"],
          ["A. 4", "B. 4.1", "C. 4.2", "D. 4.3"],
        ["A. 6.2", "B. 6", "C. 6.1", "D. 6.3"],
          ["A. 8.2", "B. 8.1", "C. 8", "D. 8.3"],
           ["A. 10.2", "B. 10.1", "C. 10", "D. 10.3"]]


new_game()
while play_again():
   new_game()
print("OKAY bye!")