import json
import os


# A. Represent the player
class Player:
    def __init__(self, name, age):
        self.name = name
        self.age = age
        self.score = 0  # every new player starts at 0


# B. Represent and check a question
class Question:
    def __init__(self, prompt, answer):
        self.prompt = prompt
        self.answer = answer

    def is_correct(self, reply):
        # ignore capitals and spaces at the start or end
        return reply.strip().lower() == self.answer.strip().lower()


# C. Load questions from a file
def load_questions(filename):
    # find the file in the same folder as this script
    folder = os.path.dirname(__file__)
    path = os.path.join(folder, filename)

    with open(path) as file:
        records = json.load(file)  # a list of dictionaries

    questions = []
    for record in records:
        questions.append(Question(record["prompt"], record["answer"]))
    return questions


# D. Run the quiz and display the score
def play(player, questions):
    player.score = 0  # start each round at 0

    for question in questions:
        reply = input(question.prompt + " ")
        if question.is_correct(reply):
            print("Correct!")
            player.score += 1
        else:
            print("Wrong! The answer was", question.answer)

    print(f"{player.name}, you scored {player.score} out of {len(questions)}.")


# Start the program
name = input("What is your name? ")
age = int(input("How old are you? "))
player = Player(name, age)

questions = load_questions("questions.json")

play(player, questions)

# E. Play again with the same player to check the score resets
again = input("Play again? (yes/no) ")
if again.strip().lower() == "yes":
    play(player, questions)
