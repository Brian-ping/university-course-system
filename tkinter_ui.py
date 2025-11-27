# tkinter_ui.py
import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
import sys
import os
from datetime import datetime

# Add the src directory to Python path
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from university_course_system import Student, Course, Lecturer, Registrar

class CourseRegistrationApp:
    def __init__(self, root):
        self.root = root
        self.root.title("University Course Registration System")
        self.root.geometry("800x600")
        
        self.registrar = Registrar()
        self.setup_sample_data()
        self.create_widgets()
    
    def setup_sample_data(self):
        """Initialize with sample data"""
        self.course1 = Course("CS101", "Intro to Programming", 3)
        self.course2 = Course("CS201", "Data Structures", 4)
        
        self.lecturer1 = Lecturer("L001", "Dr. Smith", "smith@uni.com", "CS")
        self.lecturer1.assign_course(self.course1)
        
        self.registrar.add_course(self.course1)
        self.registrar.add_course(self.course2)
        self.registrar.add_lecturer(self.lecturer1)
    
    def create_widgets(self):
        # Create notebook for tabs
        notebook = ttk.Notebook(self.root)
        notebook.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Student Registration Tab
        student_frame = ttk.Frame(notebook)
        notebook.add(student_frame, text="Student Registration")
        self.create_student_tab(student_frame)
        
        # Course Management Tab
        course_frame = ttk.Frame(notebook)
        notebook.add(course_frame, text="Course Management")
        self.create_course_tab(course_frame)
        
        # Performance Tab
        performance_frame = ttk.Frame(notebook)
        notebook.add(performance_frame, text="Student Performance")
        self.create_performance_tab(performance_frame)
    
    def create_student_tab(self, parent):
        # Student registration form
        ttk.Label(parent, text="Register New Student", font=('Arial', 12, 'bold')).grid(row=0, column=0, columnspan=2, pady=10)
        
        ttk.Label(parent, text="Student ID:").grid(row=1, column=0, sticky='w', padx=5, pady=5)
        self.student_id = ttk.Entry(parent)
        self.student_id.grid(row=1, column=1, padx=5, pady=5)
        
        ttk.Label(parent, text="Name:").grid(row=2, column=0, sticky='w', padx=5, pady=5)
        self.student_name = ttk.Entry(parent)
        self.student_name.grid(row=2, column=1, padx=5, pady=5)
        
        ttk.Label(parent, text="Email:").grid(row=3, column=0, sticky='w', padx=5, pady=5)
        self.student_email = ttk.Entry(parent)
        self.student_email.grid(row=3, column=1, padx=5, pady=5)
        
        ttk.Button(parent, text="Register Student", command=self.register_student).grid(row=4, column=0, columnspan=2, pady=10)
        
        # Course enrollment
        ttk.Label(parent, text="Course Enrollment", font=('Arial', 12, 'bold')).grid(row=5, column=0, columnspan=2, pady=10)
        
        ttk.Label(parent, text="Select Student:").grid(row=6, column=0, sticky='w', padx=5, pady=5)
        self.student_var = tk.StringVar()
        self.student_combo = ttk.Combobox(parent, textvariable=self.student_var, state="readonly")
        self.student_combo.grid(row=6, column=1, padx=5, pady=5)
        
        ttk.Label(parent, text="Select Course:").grid(row=7, column=0, sticky='w', padx=5, pady=5)
        self.course_var = tk.StringVar()
        self.course_combo = ttk.Combobox(parent, textvariable=self.course_var, state="readonly")
        self.course_combo.grid(row=7, column=1, padx=5, pady=5)
        
        ttk.Button(parent, text="Enroll Student", command=self.enroll_student).grid(row=8, column=0, columnspan=2, pady=10)
        
        self.update_comboboxes()
    
    def create_course_tab(self, parent):
        # Course list
        ttk.Label(parent, text="Available Courses", font=('Arial', 12, 'bold')).grid(row=0, column=0, pady=10)
        
        self.course_tree = ttk.Treeview(parent, columns=('Code', 'Title', 'Credits', 'Lecturer', 'Students'), show='headings')
        self.course_tree.heading('Code', text='Code')
        self.course_tree.heading('Title', text='Title')
        self.course_tree.heading('Credits', text='Credits')
        self.course_tree.heading('Lecturer', text='Lecturer')
        self.course_tree.heading('Students', text='Students')
        self.course_tree.grid(row=1, column=0, padx=5, pady=5, sticky='nsew')
        
        # Add course form
        ttk.Label(parent, text="Add New Course", font=('Arial', 12, 'bold')).grid(row=0, column=1, pady=10)
        
        ttk.Label(parent, text="Course Code:").grid(row=1, column=1, sticky='w', padx=5, pady=5)
        self.course_code = ttk.Entry(parent)
        self.course_code.grid(row=1, column=2, padx=5, pady=5)
        
        ttk.Label(parent, text="Course Title:").grid(row=2, column=1, sticky='w', padx=5, pady=5)
        self.course_title = ttk.Entry(parent)
        self.course_title.grid(row=2, column=2, padx=5, pady=5)
        
        ttk.Label(parent, text="Credit Hours:").grid(row=3, column=1, sticky='w', padx=5, pady=5)
        self.course_credits = ttk.Spinbox(parent, from_=1, to=6, width=5)
        self.course_credits.grid(row=3, column=2, padx=5, pady=5)
        
        ttk.Button(parent, text="Add Course", command=self.add_course).grid(row=4, column=1, columnspan=2, pady=10)
        
        parent.columnconfigure(0, weight=1)
        parent.columnconfigure(1, weight=1)
        parent.columnconfigure(2, weight=1)
        
        self.update_course_tree()
    
    def create_performance_tab(self, parent):
        ttk.Label(parent, text="Student Performance", font=('Arial', 12, 'bold')).grid(row=0, column=0, pady=10)
        
        ttk.Label(parent, text="Select Student:").grid(row=1, column=0, sticky='w', padx=5, pady=5)
        self.performance_student_var = tk.StringVar()
        self.performance_student_combo = ttk.Combobox(parent, textvariable=self.performance_student_var, state="readonly")
        self.performance_student_combo.grid(row=1, column=1, padx=5, pady=5)
        
        ttk.Button(parent, text="Show Performance", command=self.show_performance).grid(row=2, column=0, columnspan=2, pady=10)
        
        self.performance_text = scrolledtext.ScrolledText(parent, width=60, height=20)
        self.performance_text.grid(row=3, column=0, columnspan=2, padx=5, pady=5)
        
        self.update_performance_combobox()
    
    def register_student(self):
        student_id = self.student_id.get()
        name = self.student_name.get()
        email = self.student_email.get()
        
        if student_id and name and email:
            student = Student(student_id, name, email)
            self.registrar.add_student(student)
            messagebox.showinfo("Success", f"Student {name} registered successfully!")
            self.update_comboboxes()
            self.update_performance_combobox()
        else:
            messagebox.showerror("Error", "Please fill in all required fields")
    
    def enroll_student(self):
        student_name = self.student_var.get()
        course_name = self.course_var.get()
        
        if student_name and course_name:
            student = next((s for s in self.registrar.students if f"{s.name} ({s.person_id})" == student_name), None)
            course = next((c for c in self.registrar.courses if f"{c.code}: {c.title}" == course_name), None)
            
            if student and course:
                student.register_course(course)
                messagebox.showinfo("Success", f"Enrolled {student.name} in {course.title}")
                self.update_course_tree()
            else:
                messagebox.showerror("Error", "Student or course not found")
        else:
            messagebox.showerror("Error", "Please select both student and course")
    
    def add_course(self):
        code = self.course_code.get()
        title = self.course_title.get()
        credits = self.course_credits.get()
        
        if code and title and credits:
            course = Course(code, title, int(credits))
            self.registrar.add_course(course)
            messagebox.showinfo("Success", f"Course {code} added successfully!")
            self.update_comboboxes()
            self.update_course_tree()
        else:
            messagebox.showerror("Error", "Please fill in all fields")
    
    def show_performance(self):
        student_name = self.performance_student_var.get()
        if student_name:
            student = next((s for s in self.registrar.students if f"{s.name} ({s.person_id})" == student_name), None)
            if student:
                gpa = student.calculate_gpa()
                attendance = student.calculate_avg_attendance()
                
                performance_text = f"Performance Report for {student.name}\n"
                performance_text += f"Student ID: {student.person_id}\n"
                performance_text += f"Email: {student.email}\n"
                performance_text += f"GPA: {gpa:.2f}\n"
                performance_text += f"Average Attendance: {attendance:.1f}%\n\n"
                
                performance_text += "Course Details:\n"
                for course in student.courses:
                    grade = student.grades.get(course.code, "No grade")
                    performance_text += f"- {course.code}: {course.title} | Grade: {grade} | Credits: {course.credit_hours}\n"
                
                self.performance_text.delete(1.0, tk.END)
                self.performance_text.insert(1.0, performance_text)
    
    def update_comboboxes(self):
        # Update student combobox
        student_values = [f"{s.name} ({s.person_id})" for s in self.registrar.students]
        self.student_combo['values'] = student_values
        
        # Update course combobox
        course_values = [f"{c.code}: {c.title}" for c in self.registrar.courses]
        self.course_combo['values'] = course_values
    
    def update_performance_combobox(self):
        student_values = [f"{s.name} ({s.person_id})" for s in self.registrar.students]
        self.performance_student_combo['values'] = student_values
    
    def update_course_tree(self):
        # Clear existing items
        for item in self.course_tree.get_children():
            self.course_tree.delete(item)
        
        # Add courses
        for course in self.registrar.courses:
            lecturer_name = course.lecturer.name if course.lecturer else "Not assigned"
            self.course_tree.insert('', 'end', values=(
                course.code, 
                course.title, 
                course.credit_hours, 
                lecturer_name, 
                len(course.students)
            ))

if __name__ == "__main__":
    root = tk.Tk()
    app = CourseRegistrationApp(root)
    root.mainloop()