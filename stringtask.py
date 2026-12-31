s = "Programming_Is_Fun@2026,Madam!"
# 1. Get the first word
s1=s.split("_")
print(s1[0])

# 2. Get the last 6 characters
# print(s[-6::1])

# 3. Remove the last 7 characters
# print(s[:-7:1])

# 4. Extract the second word
# print(s1[1])

# 5. Get every second character
# print(s[0::2])

# 6. Get the last 6 characters in reverse
# print(s[:-7:-1])

# 7. Reverse the word Programming
# s2 = s1[0]
# print(s2[::-1])

# 8. From index 10 go back to index 1, skipping one each
# time
# print(s[1:10:1])

# 9. Get the year without the @ and the comma
print(s[19:23])

# 10. Get the first 4 characters in reverse # ***
print(s[:4][::-1])

# 11. Take characters at index 2 to 7, then reverse them
# print(s[7:2:-1])

# 12. Get the word Madam without the !
print(s[-6:-1:1])

# 13. Take every third character, then reverse the result
# print(s[::-4])


# 14. Join @202 with the first 2 characters
print("@202"+s[:2])

# 15. Get 5 characters starting from the middle

# 16. Join the first and last 3 characters
print(s[:3] + s[-3:])