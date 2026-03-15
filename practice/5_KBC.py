questions = [["which language was used to create fb ? " ,"python" , "french" , "c++" , "none" , 4] ,
            ["which language was used to create fb ? " ,"python" , "french" , "c++" , "none" , 4]  , 
            ["which language was used to create fb ? " ,"python" , "french" , "c++" , "none" , 4]  ,
            ["which language was used to create fb ? " ,"python" , "french" , "c++" , "none" , 4]  ]

levels = [ 1000 , 3000 , 5000 , 8000 , 11000 , 20000 , 40000 , 80000 , 120000 , 160000]

for i in range(len(questions)):
    question = questions[i]
    print(f"question for rs {levels[i]}")
    print(f"a. {questions[i][1]}   b. {questions[i][2]}")
    print(f"c. {questions[i][3]}   d. {questions[i][4]}")

    reply = int(input("enter your answer option "))
    if reply == questions[i][-1]:
        print(f"correct answer , you won rs {levels[i]}")
    else:
        print("wrong answer , you lose ")
        break
