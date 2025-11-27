# university_course_system.py
from datetime import datetime
from typing import List, Dict, Any

class Person:
    """Base class for all persons in the system."""
    
    def __init__(self, person_id: str, name: str, email: str, phone: str = None):
        self.person_id = person_id
        self.name = name
        self.email = email
        self.phone = phone
        self.role = None

    def display_info(self) -> None:
        """Display basic contact information."""
        print(f"ID: {self.person_id}, Name: {self.name}, Email: {self.email}, Phone: {self.phone}")

    def update_contact(self, email: str, phone: str) -> None:
        """Update email and phone number."""
        self.email = email
        self.phone = phone
        print(f"{self.name}'s contact updated.")


class Student(Person):
    """Represents a student with registration and performance tracking."""
    
    def __init__(self, student_id: str, name: str, email: str, phone: str = None):
        super().__init__(student_id, name, email, phone)
        self.role = "Student"
        self.courses: List['Course'] = []
        self.grades: Dict[str, str] = {}
        self.attendance: Dict[str, List[bool]] = {}
        self.last_login = datetime.now()

    def register_course(self, course: 'Course') -> None:
        """Register student for a course (one-directional)."""
        if course.code not in [c.code for c in self.courses]:
            self.courses.append(course)
            course.enroll_student(self)  # Course handles its own list
            print(f"{self.name} registered for {course.title}")
        else:
            print(f"{self.name} already registered for {course.title}")

    def calculate_gpa(self) -> float:
        """Calculate GPA using a grade-to-point mapping."""
        grade_points = {"A": 4, "B": 3, "C": 2, "D": 1, "E": 0}
        if not self.grades:
            return 0.0
        total_points = sum(grade_points.get(grade, 0) for grade in self.grades.values())
        return round(total_points / len(self.grades), 2)

    def calculate_avg_attendance(self) -> float:
        """Calculate average attendance percentage across all courses."""
        if not self.attendance:
            return 0.0
        total_rate = 0
        valid_courses = 0
        for records in self.attendance.values():
            if records:
                attended = sum(1 for r in records if r)
                total_rate += (attended / len(records)) * 100
                valid_courses += 1
        return total_rate / valid_courses if valid_courses > 0 else 0.0

    def evaluate_performance(self) -> float:
        """Evaluate and print performance summary; return GPA."""
        gpa = self.calculate_gpa()
        avg_attendance = self.calculate_avg_attendance()
        print(f"GPA: {gpa}, Attendance: {avg_attendance:.1f}%")
        if gpa >= 3.5 and avg_attendance >= 90:
            print("Excellent performance!")
        elif gpa < 2.0 or avg_attendance < 60:
            print("Warning: Poor performance")
        return gpa


class Course:
    """Represents a university course."""
    
    def __init__(self, code: str, title: str, credit_hours: int, lecturer: 'Lecturer' = None):
        self.code = code
        self.title = title
        self.credit_hours = credit_hours
        self.lecturer = lecturer
        self.students: List[Student] = []

    def enroll_student(self, student: Student) -> None:
        """Enroll a student in this course (called by Student)."""
        if student not in self.students:
            self.students.append(student)
            print(f"{student.name} added to {self.title}")

    def display_details(self) -> None:
        """Display course details and enrolled students."""
        lecturer_name = self.lecturer.name if self.lecturer else 'TBA'
        print(f"{self.code}: {self.title}, Credits: {self.credit_hours}, Lecturer: {lecturer_name}")
        print("Enrolled students:")
        for s in self.students:
            print(f"- {s.name}")
        print()


class Lecturer(Person):
    """Represents a university lecturer."""
    
    def __init__(self, staff_id: str, name: str, email: str, department: str):
        super().__init__(staff_id, name, email)
        self.role = "Lecturer"
        self.department = department
        self.courses: List[Course] = []

    def assign_course(self, course: Course) -> None:
        """Assign lecturer to a course."""
        if course not in self.courses:
            self.courses.append(course)
            course.lecturer = self
            print(f"{self.name} assigned to {course.title}")

    def submit_grades(self, students: List[Student], course_code: str, grade: str) -> None:
        """Submit the same grade for multiple students in a course."""
        for s in students:
            s.grades[course_code] = grade
            print(f"Assigned grade {grade} to {s.name} for {course_code}")

    def print_summary(self) -> None:
        """Print lecturer's teaching summary."""
        print(f"Lecturer: {self.name}")
        for c in self.courses:
            print(f"Teaching: {c.title} ({len(c.students)} students)")
        print()


class Registrar:
    """Central registry managing students, courses, and lecturers."""
    
    def __init__(self):
        self.students: List[Student] = []
        self.courses: List[Course] = []
        self.lecturers: List[Lecturer] = []

    def add_student(self, student: Student) -> None:
        self.students.append(student)
        print(f"Added student {student.name}")

    def add_course(self, course: Course) -> None:
        self.courses.append(course)

    def add_lecturer(self, lecturer: Lecturer) -> None:
        self.lecturers.append(lecturer)

    def _report_courses(self) -> None:
        """Internal: Report all courses."""
        for c in self.courses:
            c.display_details()

    def _report_lecturers(self) -> None:
        """Internal: Report all lecturers."""
        for l in self.lecturers:
            l.print_summary()

    def _report_students(self) -> None:
        """Internal: Report student performance."""
        for s in self.students:
            s.evaluate_performance()

    def full_report(self) -> None:
        """Generate complete university report."""
        print("=== Full University Report ===")
        self._report_courses()
        self._report_lecturers()
        self._report_students()


def main() -> None:
    """Demonstrate the refactored system."""
    reg = Registrar()

    # Create courses
    c1 = Course("CS101", "Intro to Programming", 3)
    c2 = Course("CS201", "Data Structures", 4)
    reg.add_course(c1)
    reg.add_course(c2)

    # Create lecturer
    l1 = Lecturer("L001", "Dr. Smith", "smith@uni.com", "CS")
    reg.add_lecturer(l1)
    l1.assign_course(c1)

    # Create students
    s1 = Student("S001", "Alice", "alice@uni.com")
    s2 = Student("S002", "Bob", "bob@uni.com")
    reg.add_student(s1)
    reg.add_student(s2)

    # Register students (drives enrollment)
    s1.register_course(c1)
    s2.register_course(c1)

    # Submit grades
    l1.submit_grades([s1, s2], "CS101", "A")

    # Record attendance
    s1.attendance["CS101"] = [True, True, False, True]
    s2.attendance["CS101"] = [True, False, True, False]

    # Generate full report
    reg.full_report()


if __name__ == "__main__":
    main()