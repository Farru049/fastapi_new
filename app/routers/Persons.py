from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas import PersonCreate, PersonUpdate, PersonResponse
from typing import List
from app.view import Person

# ✅ Router object (not FastAPI)
router = APIRouter(
    prefix="/persons",
    tags=["Persons"]
)

# ✅ Fetch all persons
@router.get("/", response_model=List[PersonResponse])
def get_all_details(db: Session = Depends(get_db)):
    persons = db.query(Person).all()
    return persons

# ✅ Get person by ID
@router.get("/{person_id}", response_model=PersonResponse)
def get_person_by_id(person_id: int, db: Session = Depends(get_db)):
    person = db.query(Person).filter(Person.Id == person_id).first()
    if person is None:
        raise HTTPException(status_code=404, detail="Person not found")
    return person

# ✅ Create a new person
@router.post("/", response_model=PersonResponse)
def create_person(person: PersonCreate, db: Session = Depends(get_db)):
    exist_person = db.query(Person).filter(Person.Id == person.Id).first()
    if exist_person:
        raise HTTPException(status_code=400, detail="Person already exists")

    new_person = Person(Id=person.Id, Name=person.Name, Email=person.Email)
    db.add(new_person)
    db.commit()
    db.refresh(new_person)
    return new_person

# ✅ Update an existing person
@router.put("/{person_id}", response_model=PersonResponse)
def update_person(person_id: int, person: PersonUpdate, db: Session = Depends(get_db)):
    db_person = db.query(Person).filter(Person.Id == person_id).first()
    if db_person is None:
        raise HTTPException(status_code=404, detail="Person not found")

    if person.Name is not None:
        db_person.Name = person.Name
    if person.Email is not None:
        db_person.Email = person.Email

    db.commit()
    db.refresh(db_person)
    return db_person

# ✅ Delete a person
@router.delete("/{person_id}", response_model=PersonResponse)
def delete_person(person_id: int, db: Session = Depends(get_db)):
    db_person = db.query(Person).filter(Person.Id == person_id).first()
    if db_person is None:
        raise HTTPException(status_code=404, detail="Person not found")

    db.delete(db_person)
    db.commit()
    return db_person
