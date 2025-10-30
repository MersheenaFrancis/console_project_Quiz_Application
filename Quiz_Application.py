import time
import threading
from Questions import Funny,Music,Sports



def timed_input(prompt, timeout=10):

    answer = [None]

    def ask():
        answer[0] = input(prompt).upper()

    thread = threading.Thread(target=ask)
    thread.start()
    thread.join(timeout)  # wait 'timeout' seconds

    if thread.is_alive():
        print("\n⏰ Time's up!")
        thread.join()
        return None
    return answer[0]



print(" "*50+"Welcome to Quiz Game .... Enjoy with questions and Answers 🙋🏾‍♂️😊")
n=1
while n:
    user_name = input("Enter the User Name : ")
    print(f"{f'Hi 👋 {user_name} Welcome to Quiz Game':^150}")
    score = 0
    category = int(input("Choose \n 1) Funny Riddles \n 2) Sports & game Questions \n 3)Music and Sounds Questions \n 4)Exit "))
    quiz_start = time.time()
    match category:
        case 1:
            quiz = Funny
        case 2:
            quiz = Sports
        case 3:
            quiz = Music
        case 4:
            print("Exit")
        case _:
            print("Enjoy the day Forever with words")

    for i, q in enumerate(quiz, start=1):
        print(f"{i}.{q["question"]}\n")
        for j in q["options"]:
            print(j)
        print("\n")
        answer = timed_input("Enter the Options(A/B/C/D) : ",timeout=10)
        if answer is None:
            print(f"Time Out 😥- correct answer is {q["Answer"]} ")
        elif answer == q["Answer"]:
            print(f"You Have Correctly Answered ✅-  {q["Answer"]} ")
            score += 1
        else:
            print(f"Your Answer is Wrong ❌\n The Correct answer is {q["Answer"]}")
        print("\n")



    quiz_end = time.time()
    total_time = quiz_end-quiz_start



    print(" "*61+"Quiz Completed Successfully")
    print(f"{f'Your Final Score is 🫠{score} / 10':^150}")
    print(f"{f'Total Time you have taken to complete is ⏱️ {total_time:.2f}Seconds':^150}")

    if score >=8:
        print(" "*50+"Exellent Guess 😁❤️")
    elif score >5 :
        print(" "*50+"Very Good Keep it up 😀😀")
    elif score >3:
        print(" "*50+"Good Try Much Harder 😉😉 ")
    else:
        print(" "*60+"Sorry Better Luck Next time 😥😓😫")

    print("\n")
    n = int(input(" press 1 To Continue  or 0 to exit the game :"))
    if(n==0):
        break
    else:
        print("Lets Play this game again 😀!")
        print("\n")






