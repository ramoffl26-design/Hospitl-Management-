class BedManagement:
    def __init__(self, db):   # ✅ corrected constructor
        self.db = db

    def assign_bed(self, patient_id, bed_number, admission_date):
        sql = "INSERT INTO Beds (patient_id, bed_number, admission_date) VALUES (?, ?, ?)"
        self.db.cursor.execute(sql, (patient_id, bed_number, admission_date))
        self.db.commit()

    def discharge_patient(self, bed_id, discharge_date):
        sql = "UPDATE Beds SET discharge_date=? WHERE bed_id=?"
        self.db.cursor.execute(sql, (discharge_date, bed_id))
        self.db.commit()

    def get_bed(self, bed_id):
        sql = "SELECT * FROM Beds WHERE bed_id=?"
        self.db.cursor.execute(sql, (bed_id,))
        return self.db.cursor.fetchone()

