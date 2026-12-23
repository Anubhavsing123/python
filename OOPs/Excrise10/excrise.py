# Notebook Class with Add & Display Notes

class  Note:
    def __init__(self):
        self.note=[]
    def add_note(self, note):
        self.note.append(note)
    def show_notes(self):
        for i,j in enumerate(self.note,start=1):
            print(f"{i}.{j}")
nb = Note()
nb.add_note("Buy groceries")
nb.add_note("Read a book")
nb.add_note("Call the doctor")
nb.show_notes()
 