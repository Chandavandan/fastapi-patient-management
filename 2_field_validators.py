from pydantic import BaseModel, EmailStr, AnyUrl, Field, field_validator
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

    @field_validator('email', mode='after')  #mode='after' is default, this is validated after type coercion
    @classmethod
    def validate_email(cls, email):
        valid_domains = ['hdfc.com', 'icici.com']

        domain_name = email.split('@')[-1]

        if domain_name not in valid_domains:
            raise ValueError("Not a valid email")
        return email
    
    @field_validator('name')
    @classmethod
    def transfom_name(cls, name):
        return name.upper()
    
    @field_validator('age')
    @classmethod
    def valid_age(cls, age, mode='before'):
        if 0< age < 90:
            return age
        else:
            raise ValueError("Age should be between 0 and 90")


def insert_patient_data(patient: Patient):
    print(patient.name)
    print(patient.email)
    print(patient.age)

patient_info = {
    "name": "chandu",
    "age": 20,
    "email": "abc@hdfc.com",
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