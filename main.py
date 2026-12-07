import sys

# CHECKS if declarations are syntactically valid and have appropriate parameters
def check_declaration() -> bool:
    pass

# CHECKS if calls are syntactically valid and have appropriate parameters
# CHECKS if lambda functions ALREADY are declared 
def check_call() -> bool:
    pass

# Using both methods above, it will check if the entire code in the text file is VALID
def syntax_checker(L_syntax_file) -> bool:

    pass

def main() -> int:
    syntaxFile = open("test.txt", "r")

    # returns a list of the contents of each line of the txt file.
    # Ex: ['Hi\n', 'This is ONLY a test\n', 'for now!']
    content = syntaxFile.readlines()

    # returns the EXACT format inside a file
    content2 = syntaxFile.read()

    print(content)
    print(content2)
    syntaxFile.close()
    return 0

if __name__ == "__main__":
    sys.exit(main())