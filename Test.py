import os
import random

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "data", "question.txt")


# ===========================================================================
# RECORD — fill this in FIRST, before any code
# ===========================================================================
# One record is one of whatever your program is a list of: one student, one
# expense, one book, one question, one task.
#
#   Our topic is Quiz app
#   One record is one Question
#   It has these fields Question type, question,(options), answer
#   In the file, one record looks like m|What is the capital of France?|paris,berlin,madrid,rome|1
#
# Example, from the worked to-do manager in examples/:
#   One record is one task. Fields: text, done.
#   In the file:   0|buy milk          (0 not done, 1 done)
#   Fields, in file order:  done, text
# ===========================================================================

SEPARATOR = "|"

# Question types saved for convinience.
SINGLE = "s"
MULTIPLE = "m"
TRUE_FALSE = "t"
TYPES = (SINGLE, MULTIPLE, TRUE_FALSE)

# The user types numbers (1-4). They are saved as letters (a-d). Maximum 4 options.
NUMBERS = "1234"
LETTERS = "abcd"

# Easy for me to fix here.
FORMAT_HELP = (
    "Enter as: type | question | answer\n"
    "Type: S = single, M = multiple, T = true/false.\n"
    "For M, add the options before the answer: M | City in Europe | Paris,New York,Berlin | 1,3 "
    f"Don't use the {SEPARATOR} symbol inside the text."
)

# How the data is stored in the list.
class Question:
    """One quiz question."""

    def __init__(self, question_type, question, answer, options=""):
        self.question_type = question_type
        self.question = question
        self.answer = answer        # For multiple it is saved as letters, like "ac".
        self.options = options      # Its like "Paris,London,Berlin". Empty unless it is multiple.

    def __str__(self):
        if self.options != "":
            return f"{self.question_type},  {self.question},  [{self.options}],  {self.answer_text()}"
        return f"{self.question_type},  {self.question},  {self.answer}"

    # Shows the options as "1) Paris".
    def options_text(self):
        output = ""
        number = 1
        for option in self.options.split(","):
            output += f"  {number}) {option.strip()}\n"
            number += 1
        return output

    # The answer the way the user sees it. letters "ac" become numbers "1,3".
    def answer_text(self):
        if self.options == "":
            return self.answer
        output = ""
        for letter in self.answer:
            output += str(LETTERS.find(letter) + 1) + ","
        return output.rstrip(",")

    # The line that gets saved in the text file.
    def to_line(self):
        if self.options != "":
            return f"{self.question_type}{SEPARATOR}{self.question}{SEPARATOR}{self.options}{SEPARATOR}{self.answer}"
        return f"{self.question_type}{SEPARATOR}{self.question}{SEPARATOR}{self.answer}"

# Turns an answer like "1,3" into the letters "ac". Letters are accepted too, because the file saves them as letters and load reads them back.
def to_letters(text, count):
    valid_numbers = NUMBERS[:count]
    valid_letters = LETTERS[:count]
    text = text.lower().replace(" ", "").replace(",", "")
    if text == "":
        return None
    for character in text:
        if character not in valid_numbers and character not in valid_letters:
            return None

    # Going through the options in order and put them in order and will remove repeats.
    result = ""
    for i in range(count):
        if valid_numbers[i] in text or valid_letters[i] in text:
            result += LETTERS[i]
    return result

# Check if the input had any error or not. If yes, return the error message. If no, return the Question.
def make_question(parts):
    parts = [p.strip() for p in parts]
    if parts[0] == "":
        return None, "Type can't be empty."
    question_type = parts[0].lower()
    if question_type not in TYPES:
        return None, "Type must be S, M or T."

    # Only multiple has options, so it has 4 parts. Single and true/false have 3.
    if question_type == MULTIPLE:
        expected = 4
    else:
        expected = 3
    if len(parts) != expected or "" in parts:
        return None, f"Please enter exactly {expected} non-empty parts.\n" + FORMAT_HELP

    text = parts[1]

    if question_type == SINGLE:
        return Question(question_type, text, parts[2]), None

    if question_type == TRUE_FALSE:
        answer = parts[2].lower()
        if answer not in ("true", "false"):
            return None, "A true/false answer must be 'true' or 'false'."
        return Question(question_type, text, answer), None

    options = parts[2].split(",")
    count = len(options)
    if count < 2 or count > len(LETTERS):
        return None, f"Give 2 to {len(LETTERS)} options, separated by commas."
    for option in options:
        if option.strip() == "":
            return None, "An option can't be empty."

    answer = to_letters(parts[3], count)
    if answer is None:
        return None, f"Answer must use the option numbers (1 to {count})."

    return Question(question_type, text, answer, parts[2]), None

# Reads the text file and returns a list of question class objects. if no questions, makes an empty list.
def load(path):
    questions = []
    try:
        with open(path, encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                question, error = make_question(line.split(SEPARATOR))
                if question != None:
                    questions.append(question)
                else:
                    print(error)
    except FileNotFoundError:
        print("No list yet — starting a new one.")
    return questions

# Prints the list of questions.
def show(records):
    print("\n\n\n")
    print("The questions you have so far:")
    if not records:
        return "No questions yet."
    output = ""
    count = 1
    for record in records:
        output += f"{count}. {record}\n"
        count += 1
    return output

# Adds a new question to the list. Uses make_question to check.
def add(records, fields):
    question, error = make_question(fields)
    if question is None:
        return error
    records.append(question)
    return f"Record added: {question.question}"

# Saves the list back to the text file.
def save(path, records):
    with open(path, "w", encoding="utf-8") as f:
        for record in records:
            f.write(record.to_line() + "\n")
    return "You have saved the records."

# Asks every question in a random order and returns a score.
def quiz(records):
    if not records:
        return "No questions yet."

    # Shuffle a copy, so the saved list keeps its order.
    order = records[:]
    random.shuffle(order)

    score = 0
    number = 0
    for question in order:
        number += 1
        print(f"\nQuestion {number}: {question.question}")
        if question.question_type == TRUE_FALSE:
            print("  (true or false)")
        elif question.question_type == MULTIPLE:
            print(question.options_text(), end="")
            print("  (choose all that apply, e.g. a,b,c  1,3)")

        # Keep asking until the answer is valid.
        count = len(question.options.split(","))
        while True:
            user_answer = input("Your answer: ").strip().lower()
            if question.question_type == TRUE_FALSE:
                if user_answer == "true" or user_answer == "false":
                    break
            elif question.question_type == MULTIPLE:
                user_answer = to_letters(user_answer, count)
                if user_answer is not None:
                    break
            else:
                if user_answer != "":
                    break
            print("Invalid answer, try again.")

        if user_answer == question.answer.lower():
            print("Correct!")
            score += 1
        else:
            print(f"Incorrect. The correct answer is: {question.answer_text()}")

    return f"\nYou got {score} out of {len(records)}."

# Menu.
MENU = """
0  Quiz
1  show everything
2  add one
3  save and quit"""

# Used to handle the menu choice.
def handle(records, choice, value):
    if choice == "0":
        return quiz(records)
    elif choice == "1":
        return show(records)
    elif choice == "2":
        result = add(records, value)
        return result
    elif choice == "3":
        return None
    else:
        return "Choose 0, 1, 2 or 3."

# Main function.
def main():
    records = load(DATA)
    while True:
        print(MENU)
        choice = input("> ").strip()
        value = ""
        if choice == "2":
            print(FORMAT_HELP)
            value = input("The new one: ").split(SEPARATOR)
        out = handle(records, choice, value)
        if out is None:
            break
        print(out)
        #input("\nPress enter to continue.")
    print(save(DATA, records))

# Runs the main program.
if __name__ == "__main__":
    main()