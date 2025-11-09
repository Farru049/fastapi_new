from sqlalchemy import Integer, String, create_engine, Column
from sqlalchemy.orm import declarative_base, sessionmaker

base = declarative_base()

class Person(base):
    __tablename__ = "Details"
    Id = Column("Id", Integer, primary_key=True)
    Name = Column("Name", String)
    Email = Column("email", String)

    def __init__(self,id,name,email=None):
        self.Id = id
        self.Name = name
        self.Email = email

    def __repr__(self):
        return f"Person(ID: {self.Id}, Name: {self.Name})"

class Department(base):
    __tablename__ = "Departments"
    Id = Column("Id",Integer,primary_key=True,index = True)
    Name = Column("Name",String,nullable=False)
    Manager_Id = Column("Manager_Id",Integer,nullable=False)
    Role = Column("Role",String,nullable=False)

    def __init__(self,id,name,manager_id = None,role=None):
        self.Id = id
        self.Name = name
        self.Manager_Id = manager_id
        self.Role = role

    def __repr__(self):
        return f"Department(ID: {self.Id}, Name: {self.Name})"
    
class Review(base):
    __tablename__ = "Feedback"
    Id = Column("Id",Integer,primary_key=True,index = True)
    Description = Column("desc",String,nullable=False)
        
    def __init__(self,id,desc=None):
        self.Id = id
        self.Description = desc

    def __repr__(self):
        return f"Review(ID : {self.Id},Description: {self.Description})"

