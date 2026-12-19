import os

import db

db.DB_PATH = "test_scar.db"
if os.path.exists(db.DB_PATH):
    os.remove(db.DB_PATH)

db.init_db()

n1 = db.next_scar_number()
db.add_scar(n1, "Example Bearings Co.", "Noise after run-in on 6205 bearings, 3 returns",
            part_number="BRG-6205", due_date="2026-12-31")

n2 = db.next_scar_number()
db.add_scar(n2, "Sample Castings Ltd.", "Porosity found at incoming inspection",
            part_number="HSG-1001", due_date="2026-12-10")

for s in db.list_scars():
    print(s["scar_number"], "|", s["supplier"], "|", s["status"], "| due", s["due_date"])
print("Total:", len(db.list_scars()))
print("Open only:", len(db.list_scars(status="Open")))
print("Looked up id 1:", db.get_scar(1)["supplier"])