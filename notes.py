try:
    note1 = input("Enter a short note: ")
    with open("notes.txt", "w") as file:
        file.write(note1 + "\n")

    print("\nContent of file: ")
    with open("notes.txt", "r") as file:
        print(file.read())

    notes2 = input("\nEnter another note: ")
    with open("notes.txt", "a") as file:
        file.write(notes2 + "\n")

    print("\nUpdatted contented")
    with open("notes.txt","r") as file:
        print(file.read())

except FileNotFoundError:
    print("Error: File not found")
except Exception as e:
    print("An error occurred", e)