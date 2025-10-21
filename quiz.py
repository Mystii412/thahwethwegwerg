
questions = (
"Which Python collection is ordered and changeable?",

"Which collection is unordered and does not allow duplicates?",

"Which collection is ordered and unchangeable?",

"What type of collection is made up of other collections?",

"Which collection type is fastest but unchangeable?"
)

options = (

("A. Set", "B. Tuple", "C. List", "D. Dictionary"),

("A. List", "B. Tuple", "C. Set", "D. Dictionary"),

("A. Tuple", "B. List", "C. Set", "D. Dictionary"),

("A. Nested list", "B. 2D collection", "C. Loop", "D. Function"),

("A. Tuple", "B. List", "C. Set", "D. 2D List")

)

answers = ("C", "C", "A", "B", "A")

def ask_question(question, option, answer):
    
    print(question)
    opt = 0
    while opt < len(option):
        print(option[opt])
        opt+= 1
    player = input("Enter A, B, C or D : ").upper()
    if player == answer:
        print('Correct!')
        return player,True
    else:
        print(f'Incorrect. The answer was {answer}')
        return player,False

def print_results(correct, answers, guesses):
    for answer in answers:
        print(answer,end = ' ')
    print()
    for guess in guesses:
        print(guess, end = ' ')    
    print()
    print(f'{correct / len(answers) * 100}%')



def main():
    player_answers = []
    question = 1
    correct = 0
    while question-1 < len(questions):
        print(f"Question {question}")
        guess, right = ask_question(questions[question-1], options[question-1], answers[question-1])
        player_answers.append(guess)
        if right:
            correct += 1
        else: 
            pass
        question += 1
    print_results(correct, answers, player_answers)

if __name__ == '__main__':
    main()