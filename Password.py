
def main():
    while True:
        sNameAG = input("Enter your name: ")
        sInitialsAG = ''
        bUpperCaseAG = False
        bLowerCaseAG = False
        iNumbAG = False
        sSpecialAG = False
        sRepeatAG = ""
        sPasswordAG = input("Enter your desired password: ")
        # Creates the initials variable to save for later
        for sNameAG in sNameAG.split():
            sInitialsAG += sNameAG[0]

        # breaks back up to the input
        if len(sPasswordAG) < 8 or len(sPasswordAG) > 12:
            print("Password must be between 8 and 12 characters")
            continue
        # these loops will check if the password starts with pass or Pass
        if sPasswordAG[0] == "p" or sPasswordAG[0] == "P":
            if sPasswordAG[1] == "a":
                if sPasswordAG[2] == "s":
                    if sPasswordAG[3] == "s":
                        print("Password cannot start with Pass or pass")
                        continue

        # These two loops will check for an upper case letter in every character, returning a false if there isn't one
        for sCharacter in sPasswordAG:
            if sCharacter.isupper():
                bUpperCaseAG = True
                break
        if bUpperCaseAG == False:
            print("Password must contain an upper case")
            continue
        # these loops will mirror the previous loops and they will check if there is a lowercase letter included
        for sCharacter in sPasswordAG:
            if sCharacter.islower():
                bLowerCaseAG = True
                break
        if bLowerCaseAG == False:
            print("Password must contain a lower case")
            continue
        # Makes sure the password has one number
        for sCharacter in sPasswordAG:
            if sCharacter.isnumeric():
                iNumbAG = True
                break
        if iNumbAG == False:
            print("Password must contain a number")
            continue

        # this loop will check if ! @ # $ % ^ are in the password
        for sCharacter in sPasswordAG:
            if sCharacter == "!" or sCharacter == "@" or sCharacter == "#" or sCharacter == "$" or sCharacter == "%" or sCharacter == "^":
                sSpecialAG = True
                break
        if sSpecialAG == False:
            print("Password must contain one of these special characters, !, @, #, $, %, ^")
            continue
        # This will make sure that no variation of your initials are used in the password
        if sInitialsAG.lower() in sPasswordAG.lower():
            print("Password cannot include your initials.")
            continue
        # This will keep track of any repeat characters
        for sCharacter in sPasswordAG:
            if sCharacter not in sRepeatAG:
                nTotal = sPasswordAG.count(sCharacter)

                if nTotalAG > 1:
                    print(sCharacter, ":", nTotal, "times")

                sRepeatAG += sCharacter

        print("Password is valid and OK to use.")
        break

main()
