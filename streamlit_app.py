# streamlit_app.py
import streamlit as st
import sys
import os
from datetime import datetime

# Add the current directory to Python path
sys.path.append(os.path.dirname(__file__))

# Import from our existing file
from src.university_course_system import Student, Course, Lecturer, Registrar

class CourseRegistrationUI:
    def __init__(self):
        self.registrar = Registrar()
        self.setup_sample_data()
    
    def setup_sample_data(self):
        """Initialize with some sample data"""
        # Create sample courses
        self.course1 = Course("CS101", "Intro to Programming", 3)
        self.course2 = Course("CS201", "Data Structures", 4)
        self.course3 = Course("MATH101", "Calculus I", 4)
        
        # Create sample lecturer
        self.lecturer1 = Lecturer("L001", "Dr. Smith", "smith@uni.com", "Computer Science")
        self.lecturer1.assign_course(self.course1)
        
        # Add to registrar
        self.registrar.add_course(self.course1)
        self.registrar.add_course(self.course2)
        self.registrar.add_course(self.course3)
        self.registrar.add_lecturer(self.lecturer1)
    
    def run(self):
        st.set_page_config(page_title="University Course Registration", layout="wide")
        st.title("🎓 University Course Registration System")
        
        # Sidebar for navigation
        menu = st.sidebar.selectbox("Navigation", [
            "Student Registration", 
            "Course Management", 
            "Student Performance",
            "System Overview"
        ])
        
        if menu == "Student Registration":
            self.student_registration_page()
        elif menu == "Course Management":
            self.course_management_page()
        elif menu == "Student Performance":
            self.student_performance_page()
        elif menu == "System Overview":
            self.system_overview_page()
    
    def student_registration_page(self):
        st.header("👨‍🎓 Student Registration")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("Register New Student")
            with st.form("student_registration"):
                student_id = st.text_input("Student ID")
                name = st.text_input("Full Name")
                email = st.text_input("Email")
                phone = st.text_input("Phone (Optional)")
                
                if st.form_submit_button("Register Student"):
                    if student_id and name and email:
                        student = Student(student_id, name, email, phone)
                        self.registrar.add_student(student)
                        st.success(f"Student {name} registered successfully!")
                    else:
                        st.error("Please fill in all required fields")
        
        with col2:
            st.subheader("Course Enrollment")
            if self.registrar.students:
                student_select = st.selectbox(
                    "Select Student",
                    options=self.registrar.students,
                    format_func=lambda x: f"{x.name} ({x.person_id})"
                )
                
                course_select = st.selectbox(
                    "Select Course",
                    options=self.registrar.courses,
                    format_func=lambda x: f"{x.code}: {x.title}"
                )
                
                if st.button("Enroll Student"):
                    student_select.register_course(course_select)
                    st.success(f"Enrolled {student_select.name} in {course_select.title}")
            else:
                st.info("No students registered yet")
    
    def course_management_page(self):
        st.header("📚 Course Management")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("Available Courses")
            for course in self.registrar.courses:
                with st.expander(f"{course.code}: {course.title}"):
                    st.write(f"**Credits:** {course.credit_hours}")
                    st.write(f"**Lecturer:** {course.lecturer.name if course.lecturer else 'Not assigned'}")
                    st.write(f"**Enrolled Students:** {len(course.students)}")
                    if course.students:
                        st.write("**Students:**")
                        for student in course.students:
                            st.write(f"- {student.name}")
        
        with col2:
            st.subheader("Add New Course")
            with st.form("add_course"):
                code = st.text_input("Course Code")
                title = st.text_input("Course Title")
                credits = st.number_input("Credit Hours", min_value=1, max_value=6, value=3)
                
                if st.form_submit_button("Add Course"):
                    if code and title:
                        new_course = Course(code, title, credits)
                        self.registrar.add_course(new_course)
                        st.success(f"Course {code} added successfully!")
                    else:
                        st.error("Please fill in all required fields")
    
    def student_performance_page(self):
        st.header("📊 Student Performance")
        
        if self.registrar.students:
            student_select = st.selectbox(
                "Select Student",
                options=self.registrar.students,
                format_func=lambda x: f"{x.name} ({x.person_id})"
            )
            
            col1, col2 = st.columns(2)
            
            with col1:
                st.subheader("Academic Performance")
                gpa = student_select.calculate_gpa()
                attendance = student_select.calculate_avg_attendance()
                
                st.metric("GPA", f"{gpa:.2f}")
                st.metric("Average Attendance", f"{attendance:.1f}%")
                
                # Performance evaluation
                if gpa >= 3.5 and attendance >= 90:
                    st.success("🎉 Excellent performance!")
                elif gpa < 2.0 or attendance < 60:
                    st.error("⚠️ Warning: Poor performance")
                else:
                    st.info("📈 Satisfactory performance")
            
            with col2:
                st.subheader("Course Details")
                if student_select.courses:
                    for course in student_select.courses:
                        grade = student_select.grades.get(course.code, "No grade")
                        st.write(f"**{course.code}:** {course.title}")
                        st.write(f"Grade: {grade} | Credits: {course.credit_hours}")
                else:
                    st.info("No courses enrolled")
        else:
            st.info("No students available")
    
    def system_overview_page(self):
        st.header("🏫 System Overview")
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.metric("Total Students", len(self.registrar.students))
        with col2:
            st.metric("Total Courses", len(self.registrar.courses))
        with col3:
            st.metric("Total Lecturers", len(self.registrar.lecturers))
        
        st.subheader("Quick Actions")
        if st.button("Add Sample Student"):
            student = Student("S003", "John Doe", "john@uni.com")
            self.registrar.add_student(student)
            st.success("Added sample student John Doe!")
        
        if st.button("Show Console Report"):
            self.registrar.full_report()
            st.success("Check your console/terminal for the full report!")

if __name__ == "__main__":
    ui = CourseRegistrationUI()
    ui.run()