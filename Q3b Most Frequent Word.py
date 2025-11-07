def findMostFrequentFollower(input_list, target_word):
    followed_words = {}                          
    target_word = target_word.lower()            
    
    for i in range(len(input_list) - 1):
        if input_list[i].lower() == target_word:
            next_word = input_list[i + 1].lower()
            followed_words[next_word] = followed_words.get(next_word, 0) + 1

    if not followed_words:
        return None

    max_count = max(followed_words.values())
    most_frequent = None

    
    for i in range(len(input_list) - 1, -1, -1):
        word = input_list[i].lower()
        if word in followed_words and followed_words[word] == max_count:
            most_frequent = word
            break

    return most_frequent

a1 = ["This", "is", "the", "way", "The", "way", "is", "shut", "The", "door", "is", "the", "end"]

target = input("Enter a word: ")

result = findMostFrequentFollower(a1, target)

if result is None:
    print("There is no word that follows the target word in the list.")
else:
    print("The most frequent word that follows", target, "is:", result)
