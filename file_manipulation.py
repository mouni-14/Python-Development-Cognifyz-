
 # level-2 task-5 : (file manipulation)Simple Python code to count words from a file

# Ask user for file name
filename = input("Enter file name (with .txt): ")

# Open and read the file
with open(filename, 'r') as file:
    text = file.read()

# Convert text to lowercase and split into words
words = text.lower().split()

# Create dictionary to count words
word_count = {}

for word in words:
    # Remove punctuation
    word = word.strip('.,!?()[]{}"\'')
    if word:  # Ignore empty strings
        word_count[word] = word_count.get(word, 0) + 1

# Print words and their counts in alphabetical order
for word in sorted(word_count):
    print(word, ":", word_count[word])





