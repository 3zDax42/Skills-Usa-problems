import string
Run_Blank_Times = int(input())

Alphabet = string.ascii_lowercase    # one of the only reasons I know anything about the string library
Numbers = [str(_) for _ in range(9)] # List of the numbers 0 - 9

for _ in range(Run_Blank_Times):
    Sentence = input(f"Sentence to be encrypted: ").lower() # Another useful thing from the string library, Grabs the sentence
    Cipher_Shift = int(input(f"Shift the encryption should use: "))# Grabs the how much to shift the sentence
    Encrypted_Sentence = []
    for i in Sentence: # checks each letter to make sure it's either a number or letter
        if i not in Numbers:
            if i not in Alphabet: # tried to make one line didn't work for some reason...
                if i == " ": # I decided not to break on spaces, even though they arn't letters or numbers...
                    continue
                else:
                    print(f"Invalid input, try again.")
                    break # Exits the loop without encrypting anything
    else: # ___Encryption logic below___ #
        for i in Sentence:
            if i in Alphabet:
                for j in range(len(Alphabet)):
                    if i == Alphabet[j]:
                        Encrypted_Sentence.append(Alphabet[(j + Cipher_Shift) % 25])
            elif i in Numbers:
                for j in range(len(Numbers)):
                    if i == Numbers[j]:
                        Encrypted_Sentence.append(Numbers[(j + Cipher_Shift) % 10])
            elif i == " ":
                Encrypted_Sentence.append(" ")
        # Prints out the result
        for i in Encrypted_Sentence:
            print(i, end="")
        print()