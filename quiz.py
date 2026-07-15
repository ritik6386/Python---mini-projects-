quiz= {
    "question1": {
        "question": "What is the capital of Norway",
        "answer": "Oslo"
    },
    "question2": {
        "question": "What is the currency of Australia",
        "answer": "dollar"
    },
    "question3": {
        "question": "Longest bone present in human body",
        "answer": "femur"
    },
    "question4": {
        "question": "Name of the first satellite successfully launched into space",
        "answer": "Sputnik 1"
    },
    "question5": {
        "question": "Name of nuclear project under which USA developed world's first atomic bomb during world war 2",
        "answer": "manhattan"
    },
    "question6": {
        "question": "Deepest trench in the world",
        "answer": "Mariana"
    },
    "question7": {
        "question": "Busiest strait in the world",
        "answer": "Malacca"
    },
    "question8": {
        "question": "First foreign invader who invaded  India ",
        "answer": "Darius 1 "
    },
    "question9": {
        "question": "Who wrote the famous novel of game of thrones",
        "answer": "George R.R Martin"
    },
    "question10": {
        "question": "In which does john nash got noble prize in 1994 for developing matheatics of gae=me theory",
        "answer": "economics"
    }
}
Score =0
for key, value in quiz.items():
    print(value['question'])
    answer = input("Answer: ")
    if answer.lower()==value['answer'].lower():
        print("correct")
        Score+=1
    else:
        print("wrong")
        print("The correct answer is :", value['answer'])
    print("Your score is :", str(Score))
print("Your final score is :", str(Score))
print("Your percentage is :", str((Score/10)*100), "%")