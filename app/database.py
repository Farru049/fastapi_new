from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.view import base, Person, Department, Review

engine = create_engine("sqlite:///mydb.db",echo = True)
base.metadata.create_all(bind = engine)

SessionLocal = sessionmaker(autocommit = False,autoflush=False,bind=engine)

# Dependency function for FastAPI
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

if __name__ == "__main__":
    session = SessionLocal()
    session.rollback()

    results = session.query(Person).all()
    print(f"Person Records: {len(results)}")
    for r in results:
        print(f"Id: {r.Id},Name: {r.Name},Email: {r.Email}")

    dept_results = session.query(Department).all()
    print(f"Department records: {len(dept_results)}")
    for r in dept_results:
        print(f"Id: {r.Id},name: {r.Name},Manager_Id: {r.Manager_Id},Role: {r.Role}")

    review_results = session.query(Review).all()
    print(f"review records: {len(review_results)}")
    for r in review_results:
        print(f"Id: {r.Id},Description: {r.Description}")

    session.close()










