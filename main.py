import sys
import string
from typing import TextIO
from collections import deque


TERMINALS = {
    "auto",
    "=",
    "->",
    "+",
    "-",
    "*",
    "/",
    ",",
    "(,)",
    ";"
}
# CHECKS if declarations are syntactically valid and have appropriate parameters
def check_declaration(dec_line) -> bool:
    found_left = False
    found_right = False
    # to check if each letter matches a keyword in TERMINALS
    terminal_stack = deque()
    dict = {"left_count" : 0, "right_count" : 0, "commas" : 0, "symbols" : 0}

    # booleans determine if it is in the right place
    syntax_dict = {TERMINALS[0] : True,
        TERMINALS[1] : False,
        TERMINALS[2] : False,
        TERMINALS[3] : False,
        TERMINALS[4] : False,
        TERMINALS[5] : False,
        TERMINALS[6] : False,
        TERMINALS[7] : False,
        TERMINALS[8] : False,
        TERMINALS[9] : False,
        "var_name" : False}
    UPPERCASE_SET = string.ascii_uppercase
    LOWERCASE_SET = string.ascii_lowercase
    ALPHABET += UPPERCASE_SET+LOWERCASE_SET

    for char in dec_line:
        if not found_left and char in ALPHABET:
            pass
        elif char == " ":
            dict["symbols"] = 0
            if syntax_dict["auto"] and not syntax_dict["="]:
                syntax_dict["var_name"] = True
            if syntax_dict["var_name"]:
                syntax_dict["="] = True
            
        else: 
            return False
        # if char is a letter symbol in ALPHABET
        if found_left and char in ALPHABET: 
            dict["symbols"] += 1
        #Checks for left parenthesis to indicate start of parameter list
        elif char == "(":
            found_left = True
            dict["left_count"] += 1
            # Check if there is more than one left parenthesis (INVALID SYNTAX)
            if dict.get("left_count") > 1:
                return False
            # checks valid parameter symbols
        # if next char is a comma OR right parenthesis, meaning symbol string is finished
        else:
            if char == ",":
                dict["commas"] += 1
                # Check if there is consecutive commas (INVALID SYNTAX) 
                if dict.get("commas") > dict.get("symbols"):
                    return False
            else:
                found_left = False
                found_right = True
                dict["right_count"] += 1
                # Check if there is more than one right parenthesis (INVALID SYNTAX)
                if dict.get("right_count") > 1:
                    return False
    return True

# CHECKS if calls are syntactically valid and have appropriate parameters
# CHECKS if lambda functions ALREADY are declared 
def check_call() -> bool:
    pass

# Using both methods above, it will check if the entire code in the text file is VALID
def syntax_checker(L_syntax_file: TextIO) -> bool:
    file_array = L_syntax_file.readlines()

    for line in file_array:

        # checks if keyword 'auto' is the VERY FIRST word in the line
        # (i.e. if a lambda function is being declared)
        if line.index("auto") == 0:
            check_declaration(line)

    # temporary
    return True

def main() -> int:
    syntaxFile = open("test.txt", "r")

    #syntax_checker()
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