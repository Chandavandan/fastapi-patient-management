from pydantic import BaseModel, EmailStr, computed_field
from typing import List, Dict, Optional, Annotated

class Patient(BaseModel):
    name: str
    age: int
    email: EmailStr
    weight: float
    height: float
    married: bool
    allergies: List[str]
    contact_detail: Dict[str, str]

    @computed_field
    @property
    def bmi(self) -> float:
        bmi = round((self.weight/self.height**2),2)
        return bmi


def insert_patient_data(patient: Patient):
    print(patient.name)
    print("AGE",patient.age)
    print("BMI",patient.bmi)

patient_info = {
    "name": "chandu",
    "age": 20,
    "email": "abc@gmail.com",
    "weight": 60,
    "height": 1.72,
    "married": False,
    "allergies": ["pollen", "dust"],
    "contact_detail": {
        "phone_number": "23224242"
    }
}

patient = Patient(**patient_info)

insert_patient_data(patient)