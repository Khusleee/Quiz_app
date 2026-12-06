# -*- coding: utf-8 -*-
"""Week 13 · The skeleton every one of the seventeen project topics fits.

COPY THIS FILE into your group's folder and rename it. It is the starting
point for Week 14 — not an exercise, a beginning.

Every topic on the list is the same four jobs with different words:

    load   read the file into a list of dictionaries
    show   print that list so a person can read it
    add    put one more thing in the list
    save   write the whole list back out

Grade management, expense tracker, lost and found, contact book, gym log,
vocabulary cards, study room booking, canteen dish ratings, second-hand
books, playlist, exam countdown, reading log, movie watchlist, quiz app,
attendance register, library system, text mini game — all of them. Your own
idea too, if I said yes to it. Only the words change.

HOW TO USE IT
    1.  Run it:  python3 project_skeleton.py
        It tells you which of the four jobs is still unwritten.
    2.  Decide what ONE RECORD is for your topic, and write it in the
        RECORD comment below. Do that before you write any code.
    3.  Write load, then show. Run it. Then add, then save.
    4.  When all four are written, the menu at the bottom works and you have
        a program. Everything after that is extra features.

WHO WRITES WHAT
    Four jobs, two to five people. One person per job is the cleanest split
    there is: you each own a function, and nobody edits anybody else's.
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
# Rename this to your own topic's file - the one named in box 2 of your
# proposal (data/grades.txt, data/expenses.txt, data/words.txt ...).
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

SEPARATOR = "|"          # what goes between the fields in the file


def load(path):
    """Read the file into a list of dictionaries.

    Week 10. Use `with open(path, encoding="utf-8") as f:` and loop over f.
    The encoding matters: without it, a file with Chinese in it fails to
    read on a Windows machine. Every line still
    carries its "\\n", so .strip() it. Skip blank lines. Split on SEPARATOR.
    Anything that should be a number needs int().
    A missing file is NOT an error — return an empty list.
    """
    list = []
    try:
        with open(path, encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if line == "":
                    continue
                seperated = line.lower().split(SEPARATOR)
                record = {
                    "Question type": seperated[0],
                    "question": seperated[1],
                    "answer": seperated[2]
                }
                list.append(record)
    except FileNotFoundError:
        print("No list yet — starting a new one.")
    return list         


def show(records):
    """Return the list as text a person can read — one line per record.

    Weeks 3 and 4. Build a list of lines with a loop, then "\\n".join() it.
    Return the text; do not print it. (Week 3: return is not print.)
    """
    lines = []
    for record in records:
        line = " ".join([f"{record['Question type']}", f"{record['question']}", f"{record['answer']}"])
        lines.append(line)
    return "\n".join(lines)         


def add(records, fields):
    """Add one record, built from `fields`, and return a message.

    Week 5. records.append({...}). Remember that .append() changes the list
    in place and returns None — do not write records = records.append(...).
    """
    
    match fields[0].lower():
        case "single":
            fields[0] = 0
        case "multiple":
            fields[0] = 1
        case "true/false":
            fields[0] = 2
    record = {
        "Question type": fields[0],
        "question": fields[1],
        "answer": fields[2]
    }
    records.append(record)
    return f"Record added: {record['question']}"         


def save(path, records):
    """Write the whole list back out, one record per line.

    Week 10. open(path, "w", encoding="utf-8") empties the file first, which
    is what you want
    here: you are writing all of it, not adding to it. write() adds no "\\n",
    so put one in yourself.
    """
    with open(path, "w", encoding="utf-8") as f:
        for record in records:
            line = f"{record['Question type']}{SEPARATOR}{record['question']}{SEPARATOR}{record['answer']}\n"
            f.write(line)
    return "you have saved the records"         


# ===========================================================================
# The menu. This part is written for you — it is the same in every topic.
# ===========================================================================
MENU = """
1  show everything
2  add one
3  save and quit"""


def handle(records, choice, value):
    """One menu choice. Returns what to print, or None to quit."""
    if choice == "1":
        return show(records)
    elif choice == "2":
        return add(records, value)
    elif choice == "3":
        return None
    else:
        return "Choose 1, 2 or 3."


def main():
    records = load(DATA)
    if records is None:
        records = []
    while True:
        print(MENU)
        choice = input("> ").strip()
        value = ""
        if choice == "2":
            value = input("The new one: ").strip().split(SEPARATOR)
        out = handle(records, choice, value)
        if out is None:
            break
        print(out)
        input("\npress enter to continue.")
    save(DATA, records)
    print("Saved.")


if __name__ == "__main__":
    main()
