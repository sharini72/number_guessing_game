questions=("What is the capital of India?:",
          "Which language is used to create web page structure?:",
          "What is the extension of a Python file?:",
          "Which planet is known as the Red Planet?:",
          "How many days are there in a leap year?:",
          "Which symbol is used for comments in Python?:",
          "Which HTML tag is used to create a hyperlink:",
          "Which animal is known as the King of the Jungle?:")

options=(("A) Mumbai","B) Chennai","C) New Delhi","D) Kolkata"),
         ("A) Python","B) HTML","C) C","D) Java"),
         ("A) .java","B) .html","C) .py","D) .cpp"),
         ("A) Earth","B) Venus","C) Mars","D) Jupiter"),
         ("A) 365","B) 366","C) 364","D) 360"),
         ("A) //","B) #","C) &","D) %"),
         ("A) <p>","B) <a>","C) <h1>","D) <img>"),
         ("A) Tiger","B) Lion","C) Elephant","D) Leopard"))




answers=("C","B","C","C","B","B","B","B")
quesses=[]
score=0
question_num=0

for question in questions:
    print("---------------------------------------------")
    print(question)
    for option in options[question_num]:
        print(option)

    guess = input("Enter (A,B,C,D):").upper()
    quesses.append(guess)
    if guess ==  answers[question_num]:
        score +=1
        print("CORRECT")
    else:
        print("WRONG!")
        print(f"{answers[question_num]} is correct answer")
    question_num+=1

score = int(score / len(questions) * 100)
print(f"Your score is : {score}%")
