from fastapi import APIRouter, Depends, HTTPException, BackgroundTasks, Query
from .auth.dependencies import get_current_user_is_admin
from services import database_service, user_service, env_variables_service

router = APIRouter(
    prefix="/database", 
    tags=["database"],
)

@router.post("/load-initial-data")
def load_initial_data(
        background_tasks: BackgroundTasks,
        secret: str = Query(..., description="Initial population secret token"),
    ):
    """
    Load initial data into the database when it is empty.
    Requires a secret token for security.
    """
    if secret != env_variables_service.get_db_initial_population_secret():
        raise HTTPException(403, "Invalid secret token.")

    if user_service.count_users() > 0:
        raise HTTPException(403, "Initial population only allowed when database is empty.")

    background_tasks.add_task(database_service.populate_database_isolated)
    return {"message": "Initial data loading started in background."}

@router.post("/restore")
def restore_database(
        background_tasks: BackgroundTasks,
        confirm: str = Query(..., description="Set to 'yes' to confirm the operation"),
        _: bool = Depends(get_current_user_is_admin)
    ):
    """
    Restore the database from a backup.
    """
    if confirm.lower() != "yes":
        raise HTTPException(
            status_code=400,
            detail="You must confirm the operation by setting 'confirm=yes'"
        )

    background_tasks.add_task(database_service.populate_database_isolated)
    return {"message": "Database restoration started in background."}

@router.post("/clear")
def clear_database(
        background_tasks: BackgroundTasks,
        confirm: str = Query(..., description="Set to 'yes' to confirm the operation"),
        _: bool = Depends(get_current_user_is_admin)
    ):
    """
    Clear all tables and reset all autoincremental sequences (id columns) in the database.
    """
    if confirm.lower() != "yes":
        raise HTTPException(
            status_code=400,
            detail="You must confirm the operation by setting 'confirm=yes'"
        )

    background_tasks.add_task(database_service.clear_all_tables_isolated)
    return {"message": "Database clearing started in background."}