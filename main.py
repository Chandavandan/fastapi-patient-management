from os import remove

from fastapi import FastAPI, HTTPException, Path, Query
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field, computed_field
from typing import Literal, Annotated, Optional
import json

app = FastAPI()

class Patient(BaseModel):
    id: Annotated[int, Field(..., description="ID of the patient", examples=[1])]
    first_name: Annotated[str, Field(..., description="First name of the patient")]
    last_name: Annotated[str, Field(..., description="Last name of the patient")]
    age: Annotated[int, Field(..., gt=0, lt=120, description="Age of the patient")]
    gender: Annotated[Literal['Male', 'Female', 'Others'], Field(..., description="Gender of the the patient")]
    height: Annotated[float, Field(..., gt=0, description="Height of the patient in centimeters")]
    weight: Annotated[float, Field(..., gt=0, description="Weight of the patient in kgs")]
    blood_group: Annotated[Optional[str], Field(default=None, description="Blood group of the patient")]

    @computed_field
    @property
    def bmi(self) -> float:

        bmi = round(self.weight/((self.height/100)**2), 2)
        return bmi
    
    @computed_field
    @property
    def verdict(self) -> str:
        if self.bmi < 18.5:
            return "Underweight"
        elif self.bmi < 25:
            return "Healthy"
        elif self.bmi < 30:
            return "Overweight"
        else:
            return "Obese"
        
    @computed_field
    @property
    def full_name(self) -> str:
        return f"{self.first_name} {self.last_name}"


class PatientUpdate(BaseModel):

    first_name: Annotated[Optional[str], Field(default=None, description="First name of the patient")]
    last_name: Annotated[Optional[str], Field(default=None, description="Last name of the patient")]
    age: Annotated[Optional[int], Field(default=None, gt=0, lt=120, description="Age of the patient")]
    height: Annotated[Optional[float], Field(default=None, gt=0, description="Height of the patient in centimeters")]
    weight: Annotated[Optional[float], Field(default=None, gt=0, description="Weight of the patient in kgs")]


    
def load_data():
    with open("patient.json", "r") as f:
        data = json.load(f)
    
    return data

def save_data(data):
    with open("patient.json", "w") as f:
        json.dump(data, f, indent=4)


@app.get("/")
def hello():
    return {"message": "Patient Management System"}

@app.get("/about")
def about():
    return {"message": "This is a FastAPI application for managing patient records."}

@app.get("/view")
def view():
    data = load_data()
    return data

@app.get("/view/{patient_id}")
def view_patient(patient_id: int = Path(..., description="The ID of the patient to retrieve", examples=[1])):
    data = load_data()
    for patient in data:
        if patient["id"] == patient_id:
            return patient
    raise HTTPException(status_code=404, detail=f"Patient with {patient_id} not found")

@app.get("/sort")
def sort_patients(
    sort_by: str = Query(..., description="Sort on the basis of height, weight, bmi, age and name"),
    order: str = Query('asc', description='Sort in asc or desc order')
    ):

    valid_fields = ["height", "weight", "age", "bmi", "name"]

    if sort_by not in valid_fields:
        raise HTTPException(status_code=400, detail=f"Invalid field, please select from {valid_fields}")
    
    if order not in ['asc', 'desc']:
        raise HTTPException(status_code=400, detail="Invaild order select 'asc' or 'desc'")
    
    patient = load_data()
    if sort_by == "name":
        sorted_patient = sorted(
            patient,
            key=lambda patient:patient['first_name'] + patient['last_name'],
            reverse=(order == 'desc')
        )
    else:
        sorted_patient = sorted(
            patient,
            key=lambda patient:patient[sort_by],
            reverse=(order == 'desc')
    )

    return sorted_patient

@app.get("/patient/count")
def patient_count():
    patient = load_data()
    return {
    "total_patients": len(patient)
}

@app.get("/bmi/{patient_id}")
def bmi_info(patient_id: int = Path(..., description="The ID of the the patient in the record", examples=[1])):
    data = load_data()

    for p in data:
        if p["id"] == patient_id:
            patient = Patient(**p)
            return {
                "patient id": patient.id,
                "bmi": patient.bmi,
                "verdict": patient.verdict
            }
    raise HTTPException(status_code=404, detail="ID not found")

@app.get("/patient/healthy")
def patient_healthy():
    data = load_data()
    healthy_patient = []
    for p in data:
        patient = Patient(**p)
        if 18.5 <= patient.bmi <= 24.9:
            healthy_patient.append(patient.model_dump())
    return healthy_patient


@app.post("/create")
def create_patient(patient: Patient):
    data = load_data()

    for p in data:
        if patient.id == p["id"]:
            raise HTTPException(status_code=400, detail="User ID already is existing")
    
    data.append(patient.model_dump())

    save_data(data)

    return JSONResponse(status_code=201, content={'message':'Patient created successfully'})


@app.put("/update/{patient_id}")
def update_patient(patient_id: int, patient_update: PatientUpdate):
    data = load_data()
    existing_patient_info = None
    for p in data:
        if patient_id == p["id"]:
            existing_patient_info = p
            break

    if existing_patient_info == None:
        raise HTTPException(status_code=404, detail="Patient not found")
    
    updated_patient_info = patient_update.model_dump(exclude_unset=True)

    for key, value in updated_patient_info.items():
        existing_patient_info[key] = value 

    # so for updating bmi and verdict we have to do  existing_patient_info -> pydantic object (Patient) -> updated bmi and verdict -> pydantic object -> dict

    patient = Patient(**existing_patient_info)
    existing_patient_info = patient.model_dump()

    for p in data:
        if patient_id == p['id']:
            data[data.index(p)] = existing_patient_info
            break
        
    save_data(data)
    return JSONResponse(status_code=200, content={'message': 'Patient updated'})

@app.delete("/delete/{patient_id}")
def delete_patient(patient_id: int):
    data = load_data()
    del_data = None
    for p in data:
        if patient_id == p['id']:
            del data[data.index(p)]
            del_data = 1
            break
    
    if del_data == None:
        raise HTTPException(status_code=404, detail="Patient not found")

    save_data(data)
    return JSONResponse(status_code=200, content={'message':'Patient deleted'})