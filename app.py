import json
import os

FILE = "notes.json"

def load_notes():
    if not os.path.exists(FILE):
        return []
    with open(FILE, "r") as file:
        return json.load(file)

def save_notes(notes):
    with open(FILE, "w") as file:
        json.dump(notes, file, indent=4)

def add_note():
    notes = load_notes()
    text = input("Enter note: ")

    note = {
        "id": len(notes) + 1,
        "text": text
    }

    notes.append(note)
    save_notes(notes)

    print("Note added.")

def view_notes():
    notes = load_notes()

    if not notes:
        print("No notes found.")
    else:
        print("\nNotes:\n")
        for note in notes:
            print(f"{note['id']}. {note['text']}")

def search_notes():
    keyword = input("Enter keyword: ")
    notes = load_notes()

    print("\nSearch Results:\n")
    for note in notes:
        if keyword.lower() in note["text"].lower():
            print(f"{note['id']}. {note['text']}")

def delete_note():
    notes = load_notes()
    view_notes()

    try:
        note_id = int(input("\nEnter note ID to delete: "))

        notes = [note for note in notes if note["id"] != note_id]

        # Reassign IDs
        for i, note in enumerate(notes, 1):
            note["id"] = i

        save_notes(notes)
        print("Note deleted.")

    except:
        print("Invalid input.")

while True:
    print("\n1. Add Note")
    print("2. View Notes")
    print("3. Search Notes")
    print("4. Delete Note")
    print("5. Exit")

    choice = input("Choose option: ")

    if choice == "1":
        add_note()
    elif choice == "2":
        view_notes()
    elif choice == "3":
        search_notes()
    elif choice == "4":
        delete_note()
    elif choice == "5":
        print("Goodbye!")
        break
    else:
        print("Invalid choice")
