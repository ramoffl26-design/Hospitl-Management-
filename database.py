import sqlite3

class Database:
    def __init__(self, db_file="hospital.db"):
        self.connection = sqlite3.connect(db_file)
        self.cursor = self.connection.cursor()
        self.create_tables()

    def create_tables(self):
        # Patients Table
        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS Patients (
            patient_id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            age INTEGER,
            gender TEXT,
            contact TEXT,
            address TEXT
        )""")

        # Doctors Table
        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS Doctors (
            doctor_id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            specialty TEXT,
            contact TEXT
        )""")

        # Appointments Table
        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS Appointments (
            appointment_id INTEGER PRIMARY KEY AUTOINCREMENT,
            patient_id INTEGER,
            doctor_id INTEGER,
            appointment_date TEXT,
            status TEXT,
            FOREIGN KEY(patient_id) REFERENCES Patients(patient_id),
            FOREIGN KEY(doctor_id) REFERENCES Doctors(doctor_id)
        )""")

        # Bills Table
        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS Bills (
            bill_id INTEGER PRIMARY KEY AUTOINCREMENT,
            patient_id INTEGER,
            amount REAL,
            paid INTEGER DEFAULT 0,
            bill_date TEXT,
            FOREIGN KEY(patient_id) REFERENCES Patients(patient_id)
        )""")

        # Inventory Table
        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS Inventory (
            item_id INTEGER PRIMARY KEY AUTOINCREMENT,
            item_name TEXT NOT NULL,
            quantity INTEGER
        )""")

        # Beds Table
        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS Beds (
            bed_id INTEGER PRIMARY KEY AUTOINCREMENT,
            patient_id INTEGER,
            bed_number TEXT,
            admission_date TEXT,
            discharge_date TEXT,
            FOREIGN KEY(patient_id) REFERENCES Patients(patient_id)
        )""")

        self.connection.commit()

    def commit(self):
        self.connection.commit()

    def close(self):
        self.connection.close()
