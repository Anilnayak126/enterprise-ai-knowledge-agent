
from app.core.database import SessionLocal
from app.services.document_service import create_document


def main():
    db = SessionLocal()

    try:
        document = create_document(
            db=db,
            filename="employee_handbook.pdf",
            department="HR",
            file_type="pdf",
            storage_key="documents/hr/employee_handbook.pdf",
        )

        print("Document created successfully!")
        print("Document ID:", document.id)
        print("Filename:", document.filename)
        print("Department:", document.department)
        print("Status:", document.status)
        print("Created at:", document.created_at)

    finally:
        db.close()


if __name__ == "__main__":
    main()
