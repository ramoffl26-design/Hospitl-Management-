class Doctor:
    def __init__(self, db):   # ✅ corrected constructor
        self.db = db

    def add_doctor(self, name, specialty, contact):
        sql = "INSERT INTO Doctors (name, specialty, contact) VALUES (?, ?, ?)"
        self.db.cursor.execute(sql, (name, specialty, contact))
        self.db.commit()

    def get_doctor(self, doctor_id):
        sql = "SELECT * FROM Doctors WHERE doctor_id = ?"
        self.db.cursor.execute(sql, (doctor_id,))
        return self.db.cursor.fetchone()

    def update_doctor(self, doctor_id, name, specialty, contact):
        sql = """UPDATE Doctors SET name=?, specialty=?, contact=? WHERE doctor_id=?"""
        self.db.cursor.execute(sql, (name, specialty, contact, doctor_id))
        self.db.commit()

    def delete_doctor(self, doctor_id):
        sql = "DELETE FROM Doctors WHERE doctor_id = ?"
        self.db.cursor.execute(sql, (doctor_id,))
        self.db.commit()

