input_string = input()
split_string = input_string.split()
pair = []

for i in range(len(split_string)) :
    word = split_string[i]
    found = False
    for j in range(len(pair)) :
        if pair[j][0] == word :
            pair[j][1] += 1
            found = True
            break
    if not found :
        pair.append([word, 1])
