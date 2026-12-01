import random

MIN_CALC = 1
MAX_CALC = 100


def calc_example():
        
    number1 = random.randint(MIN_CALC, MAX_CALC)
    number2 = random.randint(MIN_CALC, MAX_CALC)
    operations = random.choice(['+', '-', '*'])

    question = f'Question: {number1} {operations} {number2}'

    if operations == '+': 
        correct_answer = str(number1 + number2)
    elif operations == '-':
        correct_answer = str(number1 - number2)
    else:
        correct_answer = str(number1 * number2)
    return question, correct_answer
