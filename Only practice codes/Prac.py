#Check character is vowel or consonant

chr = 'e'

if chr.lower() in 'aeiou':
    print("Vowel")
elif chr.isalpha():
    print("Consonant")
else:
    print("Not an alphabet character")