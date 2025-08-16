class Patient:
    def __init__(self, db):
        self.db = db

    def add_patient(self, name, age, gender, contact, address):
        sql = "INSERT INTO Patients (name, age, gender, contact, address) VALUES (?, ?, ?, ?, ?)"
        self.db.cursor.execute(sql, (name, age, gender, contact, address))
        self.db.commit()

    def get_patient(self, patient_id):
        sql = "SELECT * FROM Patients WHERE patient_id = ?"
        self.db.cursor.execute(sql, (patient_id,))
        return self.db.cursor.fetchone()

    def update_patient(self, patient_id, name, age, gender, contact, address):
        sql = """UPDATE Patients SET name=?, age=?, gender=?, contact=?, address=? WHERE patient_id=?"""
        self.db.cursor.execute(sql, (name, age, gender, contact, address, patient_id))
        self.db.commit()

    def delete_patient(self, patient_id):
        sql = "DELETE FROM Patients WHERE patient_id = ?"
        self.db.cursor.execute(sql, (patient_id,))
        self.db.commit()
