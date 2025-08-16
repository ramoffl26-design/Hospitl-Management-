
from database import Database
from patient import Patient
from doctor import Doctor
from appointment import Appointment
from billing import Billing
from inventory import Inventory
from bed_management import BedManagement

def main():
    db = Database()

    # Instantiate modules
    patient_module = Patient(db)
    doctor_module = Doctor(db)
    appointment_module = Appointment(db)
    billing_module = Billing(db)
    inventory_module = Inventory(db)
    bed_module = BedManagement(db)

    # Example operations
    patient_module.add_patient("John Doe", 30, "Male", "1234567890", "123 Elm Street")
    doctor_module.add_doctor("Dr. Smith", "Cardiology", "0987654321")
    appointment_module.add_appointment(1, 1, "2025-08-20 10:00")
    billing_module.add_bill(1, 500.0, "2025-08-20")
    inventory_module.add_item("Paracetamol", 100)
    bed_module.assign_bed(1, "B-101", "2025-08-15")

    # Fetch data
    print("Patient Info:", patient_module.get_patient(1))
    print("Doctor Info:", doctor_module.get_doctor(1))
    print("Appointment Info:", appointment_module.get_appointment(1))
    print("Bill Info:", billing_module.get_bill(1))
    print("Bed Info:", bed_module.get_bed(1))

    db.close()

if __name__ == "__main__":
    main()
