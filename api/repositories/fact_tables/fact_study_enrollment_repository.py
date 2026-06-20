from persistence.database_config import get_session 
from entities.fact_tables.fact_study_enrollment import Fact_Study_Enrollment

def save(study_enrollment: Fact_Study_Enrollment, use_bulk_engine: bool = False) -> None:
    """
    Save a study enrollment record to the database.
    """
    with get_session(use_bulk_engine) as session:
        session.add(study_enrollment)
        session.commit()

def save_all(study_enrollments: list[Fact_Study_Enrollment], use_bulk_engine: bool = False) -> None:
    """
    Save multiple study enrollment records to the database.
    """
    with get_session(use_bulk_engine) as session:
        session.add_all(study_enrollments)
        session.commit()

def upsert_all(study_enrollments: list[Fact_Study_Enrollment], use_bulk_engine: bool = False) -> None:
    """
    Insert or update study enrollment records to the database.
    """
    with get_session(use_bulk_engine) as session:
        for enrollment in study_enrollments:
            existing = session.get(
                Fact_Study_Enrollment,
                (enrollment.subject_id, enrollment.study_id)  # Composite PK
            )
            if existing:
                existing.richness = enrollment.richness
                existing.shannon_index = enrollment.shannon_index
                existing.simpson_index = enrollment.simpson_index
            else:
                session.add(enrollment)
        session.commit()
