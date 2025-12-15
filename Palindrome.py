def is_palindrome(inp):
    rev_inp = ''.join(reversed(inp))
    if rev_inp == inp:
        print("The string is a palindrome.")
    else:
        print("The string is not a palindrome.")


def main():
    inp = input()
    is_palindrome(inp)

main()