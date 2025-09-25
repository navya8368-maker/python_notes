def count_vowels(word):
  vowels = "aeiou"
  count = 0
  for char in word: 
    if char in vowels:
         count += 1
    return count 
print(count_vowels(word))

str=input("enter string")
def reverse_string(s):
    return s[::-1]
print(reverse_string(str))
  