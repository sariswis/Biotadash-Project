from sqlmodel import select, and_
from persistence.database_config import get_session 
from entities.dimensions.dim_subject import Dim_Subject
from entities.fact_tables.fact_study_enrollment import Fact_Study_Enrollment

def save(subject: Dim_Subject, use_bulk_engine: bool = False) -> None:
    """
    Save a subject to the database.
    """
    with get_session(use_bulk_engine) as session:
        session.add(subject)
        session.commit()

def save_all(subjects: list[Dim_Subject], use_bulk_engine: bool = False) -> list[int]:
    """
    Save multiple subjects to the database.
    Returns a list of IDs of the saved subjects.
    """
    with get_session(use_bulk_engine) as session:
        session.add_all(subjects)
        session.commit()
        return [subject.id for subject in subjects]

def find_by_id(id: int) -> Dim_Subject | None:
    """
    Find a subject by its ID.
    Returns the subject if found, otherwise None.
    """
    with get_session() as session:
        statement = (
            select(
                Dim_Subject
            ).where(
                Dim_Subject.id == id
            ).limit(1)
        )
        return session.exec(statement).one_or_none()
    
def find_all() -> list[Dim_Subject]:
    """
    Find all subjects in the database.
    """
    with get_session() as session:
        statement = select(Dim_Subject)
        return session.exec(statement).all()

def find_id_by_id_from_study(study_id: int, id_from_study: str, use_bulk_engine: bool = False) -> int:
    """
    Find the ID of a subject based on its ID from a specific study.
    """
    with get_session(use_bulk_engine) as session:
        statement = (
            select(
                Dim_Subject.id
            ).join(
                Fact_Study_Enrollment,
                Fact_Study_Enrollment.subject_id == Dim_Subject.id
            ).where(
                and_(
                    Dim_Subject.id_from_study == id_from_study,
                    Fact_Study_Enrollment.study_id == study_id
                )
            ).limit(1)
        )
        return session.exec(statement).one()

def find_all_ids_by_study_id(study_id: int, use_bulk_engine: bool = False) -> list[int]:
    """
    Find all subject IDs associated with a specific study.
    """
    with get_session(use_bulk_engine) as session:
        statement = (
            select(
                Dim_Subject.id
            ).join(
                Fact_Study_Enrollment,
                Fact_Study_Enrollment.subject_id == Dim_Subject.id
            ).where(
                Fact_Study_Enrollment.study_id == study_id
            )
        )
        return session.exec(statement).all()