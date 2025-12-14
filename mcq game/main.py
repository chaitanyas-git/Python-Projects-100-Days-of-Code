class Questions:
    def __init__(self, prompt, answer):
        self.prompt = prompt
        self.answer = answer


question_prompts = [
    "Colour of apples : \n (a) Red \n (b) Orange \n (c) Yellow",
    "Colour of Banana : \n (a) Yellow \n (b) Red \n (c) Blue",
    "Colour of sky : \n (a) Yellow \n (b) Blue \n (c) Red"
]

questions = [
        Questions(question_prompts[0], 'a'),
        Questions(question_prompts[1], 'a'),
        Questions(question_prompts[2], 'b')
]

def run(questions):
    score = 0
    for question in questions:
        q = question.prompt
        print(q)    
        answer = input("Enter your Answer : ")
        if answer == question.answer:
            score += 1
    print("You got ", score, "/", len(question_prompts), "correct.")
run(questions)

'''class run(Questions):
    questions = [
        Questions(question_prompts[0], 'a'),
        Questions(question_prompts[1], 'b'),
        Questions(question_prompts[2], 'c')
    ]

    def runmcq(self):
        score = 0
        for question in self.questions:
            answer = input(question.prompt)
            if answer == question.answer:
                score += 1
        print("You got ", score, "/", len(question_prompts), "correct.")


obj = run()
obj.runmcq()'''
