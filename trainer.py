import random
from morse import MORSE_CODE


def start_training():
    score = 0
    total_questions = 5

    characters = list(MORSE_CODE.keys())

    print("\n===== MORSE CODE TRAINING =====")
    print("Find the Morse code for the given character.")
    print("Example: A = .-")

    for question in range(total_questions):
        character = random.choice(characters)
        correct_answer = MORSE_CODE[character]

        print(f"\nQuestion {question + 1}/{total_questions}")
        print(f"What is the Morse code for: {character}?")

        answer = input("Your answer: ").strip()

        if answer == correct_answer:
            print("Correct!")
            score += 1
        else:
            print("Wrong!")
            print("Correct answer:", correct_answer)

    print("\n===== TRAINING RESULT =====")
    print(f"Your score: {score}/{total_questions}")

    if score == total_questions:
        print("Excellent! Perfect score!")
    elif score >= 3:
        print("Good job! Keep practicing.")
    else:
        print("Keep studying. You can improve!")