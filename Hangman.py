import random

print("Welcome to Hangman!")
print("You will have 6 attempts to guess the word correctly. Good luck!")

play_again = "yes"

while play_again == "yes":

    attempts = 6

    secret_word = random.choice([
       "apple", "banana", "house", "water", "chair", "table", "phone", "computer",
"school", "pencil", "car", "train", "plane", "boat", "tree", "flower",
"river", "mountain", "sun", "moon", "star", "cloud", "rain", "snow",
"wind", "book", "paper", "door", "window", "kitchen", "bedroom", "bathroom",
"garage", "garden", "office", "street", "bridge", "park", "bottle",
"backpack", "jacket", "shoes", "shirt", "socks", "wallet", "glasses", "keys",
"mirror", "blanket", "pillow", "lamp", "clock", "camera", "laptop",
"keyboard", "mouse", "dog", "cat", "horse", "cow", "sheep", "goat",
"lion", "tiger", "elephant", "giraffe", "zebra", "monkey", "panda",
"bear", "wolf", "fox", "dolphin", "shark", "whale", "eagle", "owl",
"penguin", "frog", "snake", "turtle", "pizza", "burger", "sandwich",
"pasta", "rice", "bread", "cheese", "soup", "salad", "cake", "cookie",
"chocolate", "noodles", "sausage", "yogurt", "icecream", "pancake",
"run", "walk", "jump", "swim", "climb", "fly", "dance", "sing", "read",
"write", "think", "speak", "listen", "draw", "build", "cook", "clean",
"drive", "sleep", "laugh", "adventure", "mystery", "pyramid", "volcano",
"asteroid", "galaxy", "eclipse", "circuit", "algorithm", "developer",
"function", "variable", "network", "database", "browser", "invisible",
"dangerous", "curious", "ancient", "magical", "electric", "frozen", "chaotic"
    ])

    secret_word_encoded = ["_"] * len(secret_word)

    while "_" in secret_word_encoded and attempts > 0:

        print("\nGuess the word: " + " ".join(secret_word_encoded))
        print(f"Attempts left: {attempts}")

        guess = input("Guess a letter: ").lower()

        if guess in secret_word:
            for i in range(len(secret_word)):
                if secret_word[i] == guess:
                    secret_word_encoded[i] = guess
        else:
            attempts -= 1

    if "_" not in secret_word_encoded:
        print("\nYou won! The word was:", secret_word)
    else:
        print("\nGame Over! The word was:", secret_word)

    play_again = input("Do you want to play again? (yes/no): ").lower()
    if play_again != "yes":
        print("Thank you for playing Hangman! Goodbye!")
        break

