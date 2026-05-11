class Patient:
    def __init__(self, name, age, symptoms):
        self.name = name
        self.age = age
        self.symptoms = symptoms
        self.diagnosis = ""
        self.doctor = ""
        self.medicine = ""

    def display_info(self):
        print("\nPatient Name:", self.name)
        print("Age:", self.age)
        print("Symptoms:", ", ".join(self.symptoms))
        print("Diagnosis:", self.diagnosis)
        print("Doctor:", self.doctor)
        print("Medicine:", self.medicine)


class HospitalExpertSystem:
    def __init__(self):
        self.patients = []

    def add_patient(self, patient):
        self.patients.append(patient)
        self.diagnose_patient(patient)

    def diagnose_patient(self, patient):
        combined = " ".join(patient.symptoms).lower()

        if "fever" in combined and "cough" in combined:
            patient.diagnosis = "Flu"
            patient.doctor = "General Physician"
            patient.medicine = "Paracetamol"

        elif "headache" in combined or "dizziness" in combined:
            patient.diagnosis = "Migraine"
            patient.doctor = "Neurologist"
            patient.medicine = "Ibuprofen"

        elif "stomach" in combined or "nausea" in combined or "vomiting" in combined:
            patient.diagnosis = "Gastritis"
            patient.doctor = "Gastroenterologist"
            patient.medicine = "Antacid"

        elif "sore throat" in combined or "runny nose" in combined or "cold" in combined:
            patient.diagnosis = "Common Cold"
            patient.doctor = "General Physician"
            patient.medicine = "Cough Syrup"

        elif "rash" in combined or "itching" in combined:
            patient.diagnosis = "Allergic Reaction"
            patient.doctor = "Dermatologist"
            patient.medicine = "Antihistamine"

        else:
            patient.diagnosis = "Observation Required"
            patient.doctor = "General Physician"
            patient.medicine = "Further tests needed"


print("Hospital Expert System")

system = HospitalExpertSystem()

while True:
    name = input("\nEnter patient name (or type 'quit' to exit): ").strip()

    if name.lower() == "quit":
        break

    age = int(input("Enter age: "))

    symptom_line = input("Enter symptoms separated by commas: ")
    symptoms = [s.strip() for s in symptom_line.split(",") if s.strip()]

    patient = Patient(name, age, symptoms)

    system.add_patient(patient)
    patient.display_info()

print("\nExiting Hospital Expert System. Goodbye!")
