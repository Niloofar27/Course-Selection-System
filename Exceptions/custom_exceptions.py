class CourseSelectionException(Exception):
    """Base Exception For Course Selection System"""


class ProfessorAlreadyAssignedException(CourseSelectionException):
    pass

class CourseAlreadySelectedException(CourseSelectionException):
    pass

class CourseNotSelectedException(CourseSelectionException):
    pass

class CourseAlreadySelectedException(CourseSelectionException):
    pass

class CourseFullException(CourseSelectionException):
    pass

class CourseNotSelectedException(CourseSelectionException):
    pass

class ProfessorAlreadyAssignedException(CourseSelectionException):
    pass

class InvalidDataException(CourseSelectionException):
    pass

class StudentNotFoundException(CourseSelectionException):
    pass

class ProfessorNotFoundException(CourseSelectionException):
    pass

class CourseNotFoundException(CourseSelectionException):
    pass