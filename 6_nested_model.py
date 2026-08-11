from pydantic import BaseModel

class Adderess(BaseModel):
    state: str
    city: str
    pincode: int

class Patient(BaseModel):

    name: str
    gender: str = 'male'
    age: int
    address: Adderess

address1_info = {'state':'karnataka', 'city':'turuvekere', 'pincode': 572227}
address1 = Adderess(**address1_info)

patient_info = {'name':'void', 'age':21, 'address':address1}
patient1 = Patient(**patient_info)

print(patient1)
print(patient1.address.city)
print(patient1.address.pincode)
print(patient1.address)

# nested models are automatically validated
# Better organization of related data(eg: vitals, address, insurance )
# Reusability: use vitals in multiple models (eg: Patient, MedicalRecord)   
# Readability 



# Serialization

temp = patient1.model_dump()  # exporting models to dict
print(temp)
print(type(temp))

temp = patient1.model_dump(include=['name', 'age'])
print(temp)
print(type(temp))

temp = patient1.model_dump(exclude=['name', 'age'])
print(temp)
print(type(temp))

temp = patient1.model_dump(exclude={'address':{'state'}})
print(temp)
print(type(temp))

temp = patient1.model_dump(exclude_unset=True)
print(temp)
print(type(temp))

temp2 = patient1.model_dump_json()
print(temp2)
print(type(temp2))