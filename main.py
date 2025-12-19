import random

def math_wizard_quiz():
    print("🧙‍♂️ Welcome to the Math Wizard Quiz!")
    print("Type 'q' anytime to quit.\n")

    operators = ['+', '-', '*', '/', '%']

    while True:
        num1 = random.randint(1, 20)
        num2 = random.randint(1, 20)
        operator = random.choice(operators)

        # Avoid division or modulo by zero
        if operator in ['/', '%']:
            num2 = random.randint(1, 20)

        question = f"What is {num1} {operator} {num2}? "
        user_input = input(question)

        if user_input.lower() == 'q':
            print("✨ Thanks for playing! Goodbye!")
            break

        try:
            user_answer = float(user_input)

            if operator == '+':
                correct_answer = num1 + num2
            elif operator == '-':
                correct_answer = num1 - num2
            elif operator == '*':
                correct_answer = num1 * num2
            elif operator == '/':
                correct_answer = round(num1 / num2, 2)
            elif operator == '%':
                correct_answer = num1 % num2

            if round(user_answer, 2) == correct_answer:
                print("✅ Correct!\n")
            else:
                print(f"❌ Wrong! The correct answer is {correct_answer}\n")

        except ValueError:
            print("⚠️ Please enter a valid number.\n")

# Run the quiz
math_wizard_quiz()