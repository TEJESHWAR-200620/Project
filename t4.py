# 4. Longest Substring Without Repeating Characters

text = input("Enter a string: ")

longest = ""

for i in range(len(text)):
    sub = ""

    for j in range(i, len(text)):
        if text[j] not in sub:
            sub = sub + text[j]
        else:
            break

    if len(sub) > len(longest):
        longest = sub

print("Longest Substring:", longest)
print("Length:", len(longest))