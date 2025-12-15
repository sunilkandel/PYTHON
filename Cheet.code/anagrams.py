def are_anagram(str1, str2):
    if sorted(str2) == sorted(str1):
        print("Its a Anagrams")
        
    else:
        print("Its not a Anagrams")

n= input("Enter a word: ")
m= input("Enter another word: ")
 
are_anagram(n, m)