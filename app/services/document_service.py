from sqlalchemy.orm import Session

from app.models.document import Document 



def create_document(
        db : Session,
        filename : str,
        department : str,
        file_type: str,
        storage_key : str,

) -> Document: 

    document = Document( 
        filename=filename,
        department=department,
        file_type=file_type,
        storage_key=storage_key,

    )


    try: 
        db.add(document)
        db.commit()
        db.refresh(document)

    except Exception: 
        db.rollback()
        raise

