import random

easy_words = ['apple', 'banana', 'tiger', 'india', 'money', 'lion', 'train', 'fish']
medium_words = ['python', 'monkey', 'laptop', 'planet']
hard_words = ['diamond', 'elephant', 'umbrella', 'computer', 'mountain']

print("""------- WELCOME TO THE PASSWORD GUESSING GAME ----------""")
print("Choose the difficulty level (easy, medium or hard)")

level = input("Enter the difficulty: ").strip().lower()

if level == "easy" or level == 'e':
    secret = random.choice(easy_words)
elif level == "medium" or level == 'm':
    secret = random.choice(medium_words)
elif level == "hard" or level == 'h':
    secret = random.choice(hard_words)
else:
    print("Invalid Choice. Using the default difficulty level: easy")
    secret = random.choice(easy_words)


attempts = 0
print("Guess the secret password.")

while True:
    guess = input("Enter your guess: ").strip().lower()
    attempts +=1

    if guess == secret:
        if attempts == 1:
            print(f"Congrats! You have guessed the password in {attempts} attempt.")
            break
        else:
            print(f"Congrats! You have guessed the password in {attempts} attempts.")
            break

    hint = ""
    for i in range(len(secret)):
        if i < len(guess) and guess[i] == secret[i]:
            hint += guess[i]
        else:
            hint += "_"
        
    print(f"HINT: {hint}")