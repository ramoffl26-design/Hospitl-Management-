class Billing:
    def __init__(self, db):   # ✅ corrected constructor
        self.db = db

    def add_bill(self, patient_id, amount, bill_date):
        sql = "INSERT INTO Bills (patient_id, amount, bill_date) VALUES (?, ?, ?)"
        self.db.cursor.execute(sql, (patient_id, amount, bill_date))
        self.db.commit()

    def pay_bill(self, bill_id):
        sql = "UPDATE Bills SET paid=1 WHERE bill_id=?"
        self.db.cursor.execute(sql, (bill_id,))
        self.db.commit()

    def get_bill(self, bill_id):
        sql = "SELECT * FROM Bills WHERE bill_id=?"
        self.db.cursor.execute(sql, (bill_id,))
        return self.db.cursor.fetchone()

