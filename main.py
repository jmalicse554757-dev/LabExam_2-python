"""
Name: Joshua Malicse
Section: BSIT
Date: May 13, 2026

Program Description:
Student Class List Management System
with CRUD Operations using
OOP, File Handling, and PyQt6
"""

import sys
from PyQt6.QtWidgets import (
    QApplication, QWidget, QLabel,
    QLineEdit, QPushButton,
    QVBoxLayout, QListWidget,
    QMessageBox
)


# STUDENT CLASS
class Student:
    def __init__(self, student_id, name, course):
        self.student_id = student_id
        self.name = name
        self.course = course

    def get_data(self):
        return f"{self.student_id},{self.name},{self.course}"


# STUDENT MANAGER CLASS
class StudentManager:
    def __init__(self, filename):
        self.filename = filename

    # CREATE
    def add_student(self, student):
        with open(self.filename, "a") as file:
            file.write(student.get_data() + "\n")

    # READ
    def load_students(self):
        students = []

        try:
            with open(self.filename, "r") as file:
                for line in file:
                    students.append(line.strip())
        except FileNotFoundError:
            pass

        return students

    # UPDATE
    def update_student(self, old_data, new_data):
        students = self.load_students()

        with open(self.filename, "w") as file:
            for student in students:
                if student == old_data:
                    file.write(new_data + "\n")
                else:
                    file.write(student + "\n")

    # DELETE
    def delete_student(self, selected_data):
        students = self.load_students()

        with open(self.filename, "w") as file:
            for student in students:
                if student != selected_data:
                    file.write(student + "\n")


# GUI CLASS
class StudentGUI(QWidget):
    def __init__(self):
        super().__init__()

        self.manager = StudentManager("students.txt")

        self.setWindowTitle("Student Class List System")
        self.setGeometry(200, 200, 400, 500)

        # LABELS
        self.label_id = QLabel("Student ID:")
        self.label_name = QLabel("Student Name:")
        self.label_course = QLabel("Course/Section:")

        # INPUTS
        self.input_id = QLineEdit()
        self.input_name = QLineEdit()
        self.input_course = QLineEdit()

        # BUTTONS
        self.button_add = QPushButton("Add Student")
        self.button_load = QPushButton("Load Students")
        self.button_update = QPushButton("Update Student")
        self.button_delete = QPushButton("Delete Student")

        # LIST
        self.student_list = QListWidget()

        # LAYOUT
        layout = QVBoxLayout()

        layout.addWidget(self.label_id)
        layout.addWidget(self.input_id)

        layout.addWidget(self.label_name)
        layout.addWidget(self.input_name)

        layout.addWidget(self.label_course)
        layout.addWidget(self.input_course)

        layout.addWidget(self.button_add)
        layout.addWidget(self.button_load)
        layout.addWidget(self.button_update)
        layout.addWidget(self.button_delete)

        layout.addWidget(self.student_list)

        self.setLayout(layout)

        # BUTTON FUNCTIONS
        self.button_add.clicked.connect(self.add_student)
        self.button_load.clicked.connect(self.load_students)
        self.button_update.clicked.connect(self.update_student)
        self.button_delete.clicked.connect(self.delete_student)

        # CLICK LIST ITEM
        self.student_list.itemClicked.connect(self.display_student)

    # CREATE
    def add_student(self):
        student_id = self.input_id.text()
        name = self.input_name.text()
        course = self.input_course.text()

        if student_id == "" or name == "" or course == "":
            QMessageBox.warning(self, "Error", "Please complete all fields.")
            return

        student = Student(student_id, name, course)

        self.manager.add_student(student)

        QMessageBox.information(self, "Success", "Student added successfully.")

        self.clear_inputs()
        self.load_students()

    # READ
    def load_students(self):
        self.student_list.clear()

        students = self.manager.load_students()

        for student in students:
            self.student_list.addItem(student)

    # DISPLAY SELECTED STUDENT
    def display_student(self, item):
        data = item.text().split(",")

        self.input_id.setText(data[0])
        self.input_name.setText(data[1])
        self.input_course.setText(data[2])

    # UPDATE
    def update_student(self):
        selected_item = self.student_list.currentItem()

        if selected_item is None:
            QMessageBox.warning(self, "Error", "Please select a student.")
            return

        old_data = selected_item.text()

        student_id = self.input_id.text()
        name = self.input_name.text()
        course = self.input_course.text()

        new_data = f"{student_id},{name},{course}"

        self.manager.update_student(old_data, new_data)

        QMessageBox.information(self, "Success", "Student updated successfully.")

        self.clear_inputs()
        self.load_students()

    # DELETE
    def delete_student(self):
        selected_item = self.student_list.currentItem()

        if selected_item is None:
            QMessageBox.warning(self, "Error", "Please select a student.")
            return

        selected_data = selected_item.text()

        self.manager.delete_student(selected_data)

        QMessageBox.information(self, "Success", "Student deleted successfully.")

        self.clear_inputs()
        self.load_students()

    # CLEAR INPUTS
    def clear_inputs(self):
        self.input_id.clear()
        self.input_name.clear()
        self.input_course.clear()


# MAIN PROGRAM
app = QApplication(sys.argv)

window = StudentGUI()
window.show()

sys.exit(app.exec())