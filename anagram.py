from collections import Counter
str1=input("Enter your first word")
str2=input("Enter your second word")

if len(str1)==str(str2) and Counter(str1) == Counter(str2):
    print("it is a ANAGRAM")

else:
    print("it is not a Anagram")