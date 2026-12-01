import math
import random

MIN_PRIME = 1
MAX_PRIME = 100


def is_prime():

    number = random.randint(MIN_PRIME, MAX_PRIME)
    question = f'Question: {number}'

    if number < 2:
        correct_answer = 'no'
        return question, correct_answer

    for divisor in range(2, int(math.sqrt(number))):
        if number % divisor == 0:
            correct_answer = 'no'
            return question, correct_answer
        else:
            correct_answer = 'yes'
    return question, correct_answer