paragraph = input("Enter a paragraph: ")

# Convert to lowercase and remove punctuation
paragraph = paragraph.lower()
clean = ""
for ch in paragraph:
    if ch.isalnum() or ch == " ":
        clean = clean + ch

words = clean.split()

# Build the frequency dictionary
freq = {}
for w in words:
    if w in freq:
        freq[w] = freq[w] + 1
    else:
        freq[w] = 1

print("\nWord frequency dictionary:")
for w in freq:
    print(w, ":", freq[w])

# Most frequently occurring word
most_word = ""
most_count = 0
for w in freq:
    if freq[w] > most_count:
        most_count = freq[w]
        most_word = w

# Longest word
longest = ""
for w in freq:
    if len(w) > len(longest):
        longest = w

print("\nMost frequent word :", most_word, "(appears", most_count, "times)")
print("Longest word       :", longest, "(", len(longest), "letters )") 