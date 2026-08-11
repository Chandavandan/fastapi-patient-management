from pydantic import BaseModel, EmailStr, AnyUrl, Field
from typing import List, Dict, Optional, Annotated

class Patient(BaseModel):
    name: Annotated[str, Field(max_length=50, title='Name of the patient', description='Give Name of the patient less than 50 characters')]
    age: int = Field(gt=0, lt=100)
    email: EmailStr
    linkedin_url: Optional[AnyUrl] = None
    weight: Annotated[float, Field(gt=0, strict=True)]
    married: Annotated[bool, Field(default=None, description='Is the patient married')]
    allergies: Annotated[Optional[List[str]], Field(default=None, max_items=5)]
    contact_detail: Dict[str, str]
    bmi: float

def insert_patient_data(patient: Patient):
    print(patient.name)
    print(patient.age)

patient_info = {
    "name": "chandu",
    "age": 20,
    "email": "abc@gmail.com",
    "linkedin_url": "http://linkedin.com",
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