from pydantic import BaseModel, EmailStr, Field
from typing import List, Dict, Optional, Annotated

class Patient(BaseModel):
    name: str
    age: int
    email: EmailStr
    weight: float
    married: bool
    allergies: List[str]
    contact_detail: Dict[str, str]
    bmi: float

def insert_patient_data(patient: Patient):
    print(patient.name)
    print(patient.age)

patient_info = {
    "name": "chandu",
    "age": 20,
    "email": "abc@gmail.com",
    "weight": 60,
    "married": False,
    "allergies": ["pollen", "dust"],
    "contact_detail": {
        "phone_number": "23224242"
    },
    "bmi": 21.4
}

patient = Patient(**patient_info)

insert_patient_data(patient)