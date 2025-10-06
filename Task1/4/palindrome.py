def palindrome(s):
    return f"{s} is palindrome" if s==s[::-1] else "it is not palindrome"
s=input("enter the string: ")    
print(palindrome(s))    