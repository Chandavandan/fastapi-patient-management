from pydantic import BaseModel, EmailStr, Field, model_validator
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

    @model_validator(mode='after')
    def validate_emergency_contact(self):
        if self.age > 60 and 'emergency' not in self.contact_detail:
            raise ValueError("Patient age greater than 60, should have emergency number")
        return self

def insert_patient_data(patient: Patient):
    print(patient.name)
    print(patient.age)

patient_info = {
    "name": "chandu",
    "age": 70,
    "email": "abc@gmail.com",
    "weight": 60,
    "married": False,
    "allergies": ["pollen", "dust"],
    "contact_detail": {
        "phone_number": "23224242",
        "emergency": "9999999999"
    },
    "bmi": 21.4
}

patient = Patient(**patient_info)

insert_patient_data(patient)