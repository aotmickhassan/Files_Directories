PLACEHOLDER = "[name]"

with open("./Input/Names/invited_names.txt") as names_file:
    names = names_file.readlines()
    # print(names)

with open("./Input/Letters/starting_letter.txt") as letter_file:
    letter_contents = letter_file.read()
    # print(letter_contents)
    for name in names:
        # print(name)
        stripped_name = name.strip()
        # print(new_name)
        new_letter = letter_contents.replace(PLACEHOLDER, stripped_name)
        # print(new_letter)
        with open(f"./Output/ReadyToSend/letter_for_{stripped_name}.txt", mode="w") as completed_letter:
            completed_letter.write(new_letter)

# with open("./Input/Letters/starting_letter.txt",mode="r+") as letter:
#     mail=letter.read()
#     # print(mail)
#     # mail1=letter.readlines()
#     # print(mail1)
#     invited=letter.write(replace("[name]"))


# TODO: Create a letter using starting_letter.txt
# for each name in invited_names.txt
# Replace the [name] placeholder with the actual name.
# Save the letters in the folder "ReadyToSend".

# Hint1: This method will help you: https://www.w3schools.com/python/ref_file_readlines.asp
# Hint2: This method will also help you: https://www.w3schools.com/python/ref_string_replace.asp
# Hint3: THis method will help you: https://www.w3schools.com/python/ref_string_strip.asp
