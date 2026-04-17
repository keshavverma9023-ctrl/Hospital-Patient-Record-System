# Base Class
class BaseRecord:
    def __init__(self, pid):
        self.pid = pid

class Patient(BaseRecord):
    def __init__(self, pid, name, age, gender, phone):
        super().__init__(pid)
        self.name = name
        self.age = age
        self.gender = gender
        self.phone = phone

    def display(self):
        print(f"\nPatient ID: {self.pid}")
        print(f"Name: {self.name}")
        print(f"Age: {self.age}")
        print(f"Gender: {self.gender}")
        print(f"Phone: {self.phone}")

class MedicalRecord(BaseRecord):
    def __init__(self, pid, blood_group, allergies, history):
        super().__init__(pid)
        self.blood_group = blood_group
        self.allergies = allergies
        self.history = history

    def display(self):
        print("\n--- Medical Record ---")
        print(f"Blood Group: {self.blood_group}")
        print(f"Allergies: {self.allergies}")
        print(f"Medical History: {self.history}")

class Visit(BaseRecord):
    def __init__(self, pid, admission_date, discharge_date, doctor):
        super().__init__(pid)
        self.admission_date = admission_date
        self.discharge_date = discharge_date
        self.doctor = doctor

    def display(self):
        print("\n--- Visit Details ---")
        print(f"Doctor: {self.doctor}")
        print(f"Admission Date: {self.admission_date}")
        print(f"Discharge Date: {self.discharge_date}")

class Treatment(BaseRecord):
    def __init__(self, pid, diagnosis, medicines, procedures):
        super().__init__(pid)
        self.diagnosis = diagnosis
        self.medicines = medicines
        self.procedures = procedures

    def display(self):
        print("\n--- Treatment Details ---")
        print(f"Diagnosis: {self.diagnosis}")
        print(f"Medicines: {self.medicines}")
        print(f"Procedures: {self.procedures}")

class Billing(BaseRecord):
    def __init__(self, pid, consultation_fee, medicine_cost, room_charge):
        super().__init__(pid)
        self.consultation_fee = consultation_fee
        self.medicine_cost = medicine_cost
        self.room_charge = room_charge

    def total_bill(self):
        return self.consultation_fee + self.medicine_cost + self.room_charge

    def display(self):
        print("\n--- Billing Details ---")
        print(f"Consultation Fee: {self.consultation_fee}")
        print(f"Medicine Cost: {self.medicine_cost}")
        print(f"Room Charge: {self.room_charge}")
        print(f"Total Bill: {self.total_bill()}")

class HospitalSystem:
    def __init__(self):
        self.patients = {}
        self.medical_records = {}
        self.visits = {}
        self.treatments = {}
        self.bills = {}

    def add_patient(self):
        try:
            pid = input("Enter Patient ID: ")
            if pid in self.patients:
                raise ValueError("Patient ID already exists!")
            name = input("Enter Name: ")
            age = int(input("Enter Age: "))
            gender = input("Enter Gender: ")
            phone = input("Enter Phone: ")

            self.patients[pid] = Patient(pid, name, age, gender, phone)
            print("Patient added successfully!")
        except ValueError as e:
            print("Error:", e)

    def add_medical_record(self):
        try:
            pid = input("Enter Patient ID: ")
            if pid not in self.patients:
                raise Exception("Patient does not exist!")
            blood = input("Blood Group: ")
            allergies = input("Allergies: ")
            history = input("Medical History: ")

            self.medical_records[pid] = MedicalRecord(pid, blood, allergies, history)
            print("Medical record added!")

        except Exception as e:
            print("Error:", e)

    def add_visit(self):
        try:
            pid = input("Enter Patient ID: ")
            if pid not in self.patients:
                raise Exception("Patient does not exist!")
            ad = input("Admission Date: ")
            dd = input("Discharge Date: ")
            doctor = input("Doctor Name: ")

            self.visits[pid] = Visit(pid, ad, dd, doctor)
            print("Visit record added!")

        except Exception as e:
            print("Error:", e)

    def add_treatment(self):
        try:
            pid = input("Enter Patient ID: ")
            if pid not in self.patients:
                raise Exception("Patient does not exist!")
            diagnosis = input("Diagnosis: ")
            medicines = input("Medicines: ")
            procedures = input("Procedures: ")

            self.treatments[pid] = Treatment(pid, diagnosis, medicines, procedures)
            print("Treatment added!")

        except Exception as e:
            print("Error:", e)

    def add_bill(self):
        try:
            pid = input("Enter Patient ID: ")
            if pid not in self.patients:
                raise Exception("Patient does not exist!")
            c = float(input("Consultation Fee: "))
            m = float(input("Medicine Cost: "))
            r = float(input("Room Charge: "))
            if c < 0 or m < 0 or r < 0:
                raise ValueError("Costs cannot be negative!")

            self.bills[pid] = Billing(pid, c, m, r)
            print("Billing added!")

        except ValueError:
            print("Invalid input! Enter numeric values only.")
        except Exception as e:
            print("Error:", e)

    def view_patient_full_record(self):
        try:
            pid = input("Enter Patient ID: ")

            if pid not in self.patients:
                raise Exception("Patient not found!")
            self.patients[pid].display()
            if pid in self.medical_records:
                self.medical_records[pid].display()
            if pid in self.visits:
                self.visits[pid].display()
            if pid in self.treatments:
                self.treatments[pid].display()
            if pid in self.bills:
                self.bills[pid].display()

        except Exception as e:
            print("Error:", e)

def main():
    system = HospitalSystem()

    while True:
        print("\n--- Hospital Management System ---")
        print("1. Add Patient")
        print("2. Add Medical Record")
        print("3. Add Visit Record")
        print("4. Add Treatment")
        print("5. Add Billing")
        print("6. View Full Patient Record")
        print("7. Exit")
        choice = input("Enter choice: ")

        try:
            if choice == '1':
                system.add_patient()
            elif choice == '2':
                system.add_medical_record()
            elif choice == '3':
                system.add_visit()
            elif choice == '4':
                system.add_treatment()
            elif choice == '5':
                system.add_bill()
            elif choice == '6':
                system.view_patient_full_record()
            elif choice == '7':
                print("Exiting system...")
                break
            else:
                print("Invalid choice!")

        except Exception as e:
            print("Unexpected error:", e)

if __name__ == "__main__":
    main()