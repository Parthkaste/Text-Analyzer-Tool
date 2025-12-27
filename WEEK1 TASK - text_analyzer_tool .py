from collections import Counter

text =  """Text analysis is important. It helps understand data.
Text analyzer tools are useful in NLP applications."""

text = text.lower()
text = text.replace(".", "").replace(",", "")
words = text.split()
stopwords = ["is", "it", "in", "are", "the", "and", "to"]

clean_words = []
for word in words:
    if word not in stopwords:
        clean_words.append(word)

word_count = len(clean_words)
frequency = Counter(clean_words)
top_5 = frequency.most_common(5)
sentences = text.split(".")
sentence_lengths = []

for s in sentences:
    if s.strip() != "":
        sentence_lengths.append(len(s.split()))

print("Total Words:", word_count)
print("Top 5 Frequent Words:", top_5)
print("Sentence Lengths:", sentence_lengths)

file = open("output.txt", "w")
file.write("Total Words: " + str(word_count) + "\n")
file.write("Top 5 Words: " + str(top_5) + "\n")
file.write("Sentence Lengths: " + str(sentence_lengths))
file.close()

print("Results saved in output.txt")
