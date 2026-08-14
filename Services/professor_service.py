from Data.storage import professors, get_next_professor_id, save_all
from Exceptions.custom_exceptions import ProfessorNotFoundException, InvalidDataException
from Models.professor import Professor
from Schemas.professor_schema import ProfessorCreate, ProfessorUpdate


def create_professor(professor_data: ProfessorCreate) -> Professor:
    if any(professor.personnel_code == professor_data.personnel_code for professor in professors.values()):
        raise InvalidDataException("کد پرسنلی استاد تکراری است")
    
    professor = Professor(
        id = get_next_professor_id(),
        first_name = professor_data.first_name,
        last_name = professor_data.last_name,
        personnel_code = professor_data.personnel_code,
        department = professor_data.department,
    )
    professors[professor.id] = professor
    save_all()
    return professor


def get_all_professors() -> list[Professor]:
    return list(professors.values())


def get_professor_by_id(professor_id: int) -> Professor:
    professor = professors.get(professor_id)
    if professor is None:
        raise ProfessorNotFoundException("استاد پیدا نشد")
    return professor


def update_professor(professor_id: int, professor_data: ProfessorUpdate) -> Professor:
    professor = get_professor_by_id(professor_id)

    if professor_data.personnel_code is not None:
        duplicate = any(
            p.id != professor_id and p.personnel_code == professor_data.personnel_code
            for p in professors.values()
        )
        if duplicate:
            raise InvalidDataException("کد پرسنلی استاد تکراری است")
        professor.personnel_code = professor_data.personnel_code

    if professor_data.first_name is not None:
        professor.first_name = professor_data.first_name
    if professor_data.last_name is not None:
        professor.last_name = professor_data.last_name
    if professor_data.department is not None:
        professor.department = professor_data.department

    save_all()
    return professor


def delete_professor(professor_id: int) -> None:
    professor = get_professor_by_id(professor_id)

    # Remove professor from related courses before deleting.
    for course in list(professor.courses):
        if course.professor is not None and course.professor.id == professor.id:
            course.professor = None

    del professors[professor_id]
    save_all()