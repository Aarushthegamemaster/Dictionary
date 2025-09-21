test_dict = {"Codingal": 1, "is": 2,"best": 2, "for" : 2, "coding" : 3}
user_input = str(input("Choose a word from the quote, Codingal is best for coding:"))
if user_input in test_dict:
    print("The frequency of", user_input, "is", {test_dict[user_input]})
else:
    print("This word is not in the dictionary")