import random

# List of words to guess
words = ["python", "programming", "developer", "computer", "hangman", "science"]

# Pick a random word
word = random.choice(words)

# Create a hint (show first, last, and one random middle letter)
def create_hint(word):
    if len(word) <= 2:
        return word  # no hint if too short
    
    middle_index = random.randint(1, len(word)-2)
    hint = ""
    for i, char in enumerate(word):
        if i == 0 or i == len(word)-1 or i == middle_index:
            hint += char
        else:
            hint += "_"
    return hint

hint = create_hint(word)

print("Guess the word:")
print(hint)

# User input
guess = input("Enter your guess: ").strip().lower()

# Check answer
if guess == word:
    print("🎉 Correct! The word is:", word)
else:
    print("❌ Wrong! The word was:", word)
