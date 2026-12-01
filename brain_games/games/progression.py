import random

MIN_PROGRESSION = 1
MAX_PROGRESSION = 100
MIN_STEP_PROGRESSION = 1
MAX_STEP_PROGRESSION = 10
MIN_INDEX_PROGRESSION = 0
MAX_INDEX_PROGRESSION = 9


def check_progression():
    
    start = random.randint(MIN_PROGRESSION, MAX_PROGRESSION)
    step = random.randint(MIN_STEP_PROGRESSION, MAX_STEP_PROGRESSION)
    index = random.randint(MIN_INDEX_PROGRESSION, MAX_INDEX_PROGRESSION)
    progression = []
    i = 0
    while i < 10:
        current_element = start + i * step
        progression.append(current_element)
        i += 1

    correct_answer = str(progression[index])
    progression[index] = '..'
    progression = ' '.join(map(str, progression))
    question = f'Question: {progression}'
    return question, correct_answer