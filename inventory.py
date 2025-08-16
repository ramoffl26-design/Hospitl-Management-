class Inventory:
    def __init__(self, db):   # ✅ fixed constructor
        self.db = db

    def add_item(self, item_name, quantity):
        sql = "INSERT INTO Inventory (item_name, quantity) VALUES (?, ?)"
        self.db.cursor.execute(sql, (item_name, quantity))
        self.db.commit()

    def update_quantity(self, item_id, quantity):
        sql = "UPDATE Inventory SET quantity=? WHERE item_id=?"
        self.db.cursor.execute(sql, (quantity, item_id))
        self.db.commit()

    def get_item(self, item_id):
        sql = "SELECT * FROM Inventory WHERE item_id=?"
        self.db.cursor.execute(sql, (item_id,))
        return self.db.cursor.fetchone()

    def delete_item(self, item_id):
        sql = "DELETE FROM Inventory WHERE item_id=?"
        self.db.cursor.execute(sql, (item_id,))
        self.db.commit()
