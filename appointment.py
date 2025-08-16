class Appointment:
    def __init__(self, db):   # ✅ corrected constructor
        self.db = db

    def add_appointment(self, patient_id, doctor_id, appointment_date, status="Scheduled"):
        sql = "INSERT INTO Appointments (patient_id, doctor_id, appointment_date, status) VALUES (?, ?, ?, ?)"
        self.db.cursor.execute(sql, (patient_id, doctor_id, appointment_date, status))
        self.db.commit()

    def get_appointment(self, appointment_id):
        sql = "SELECT * FROM Appointments WHERE appointment_id = ?"
        self.db.cursor.execute(sql, (appointment_id,))
        return self.db.cursor.fetchone()

    def update_appointment_status(self, appointment_id, status):
        sql = "UPDATE Appointments SET status=? WHERE appointment_id=?"
        self.db.cursor.execute(sql, (status, appointment_id))
        self.db.commit()

    def delete_appointment(self, appointment_id):
        sql = "DELETE FROM Appointments WHERE appointment_id = ?"
        self.db.cursor.execute(sql, (appointment_id,))
        self.db.commit()
