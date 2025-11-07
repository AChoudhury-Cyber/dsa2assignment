def findMostFrequentWord(inputList1, inputList2):
    unique_words = []
    counts = []

    for word in inputList1:
        if word not in inputList2:
            if word in unique_words:
                index = unique_words.index(word)
                counts[index] = counts[index] + 1
            else:
                unique_words.append(word)
                counts.append(1)

    highest_count = -1
    most_frequent = None

    for i in range(len(unique_words)):
        if counts[i] > highest_count:
            highest_count = counts[i]
            most_frequent = unique_words[i]

    return most_frequent

a1 = ["apple", "banana", "apple", "orange", "banana", "apple", "mango", "mango"]
a2 = ["banana"]

print(findMostFrequentWord(a1, a2))
