def load_notes(filename):
    with open(filename, "r", encoding="utf-8") as file:
        result = {}
        for line in file:
            line = line.strip()
            line = line.split("|")
            key = line[0]
            item = line[1]
            result[key] = item

    return result

    
def find_note(notes, name):
    for note in notes:
        if note == name:
            return notes[note]

    return None

def add_note(notes, name, text):
    notes[name] = text

def update_note(notes, name, new_text):
    notes[name] = new_text


def delete_note(notes, name):
    del notes[name]

def count_notes(notes):
    count = 0
    for note in notes:
        count += 1

    return count

def get_note_names(notes):
    nts = []
    for key, item in notes.items():
        nts.append(key)

    return nts

def search_notes(notes, word):
    result = []
    for note in notes:
        if word in note.lower():
            result.append(note)

    return result
            

def get_note_texts(notes):
    result = []
    for _, item in notes.items():
        result.append(item)

    return result

def save_notes(notes, filename):
    with open(filename, "w", encoding="utf-8") as file:
        for key, item in notes.items():
            line = (f"{key}|{item}\n")

            file.write(line)


notes = load_notes("notes.txt")

add_note(notes, "Git", "Вивчити команди Git")
update_note(notes, "Python", "Повторити функції та файли")
delete_note(notes, "Rust")
print(count_notes(notes))
print(get_note_names(notes))
save_notes(notes, "notes.txt")
