words = ["Python", "data", "Model", "fit", "Predict", "numpy", "AI",
         "Machine", "Learning", "Science", "Algorithm", "Code",
         "Computer", "Analysis", "Technology"]

long_words = [word.lower() for word in words if len(word) > 4]

vowel_counts = {
    word.lower(): sum(1 for char in word.lower() if char in "aeiou")
    for word in words
}

pairs = [(i, j) for i in range(1, 5) for j in range(1, 5) if i < j]

print("Long words:", long_words)
print("Vowel counts:", vowel_counts)
print("Pairs:", pairs)