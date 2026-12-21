import unittest
from unittest.mock import patch, MagicMock
import sqlite3

import python_project


class TestStudentSystem(unittest.TestCase):

    @patch('python_project.messagebox.showwarning')
    @patch('python_project.gender_combobox')
    @patch('python_project.phonenumber_entry')
    @patch('python_project.birth_entry')
    @patch('python_project.address_entry')
    @patch('python_project.full_name_entry')
    def test_enter_student_empty_fields(self, mock_name, mock_addr, mock_birth, mock_phone, mock_gen, mock_msg):
        mock_name.get.return_value = ""
        mock_addr.get.return_value = ""
        mock_birth.get.return_value = ""
        mock_phone.get.return_value = ""
        mock_gen.get.return_value = ""

        python_project.enter_student_data()
        mock_msg.assert_called_with("Error", "All fields are required.")

    @patch('python_project.messagebox.showwarning')
    @patch('python_project.full_name_entry')
    @patch('python_project.address_entry')
    @patch('python_project.birth_entry')
    @patch('python_project.phonenumber_entry')
    @patch('python_project.gender_combobox')
    def test_enter_student_invalid_name(self, mock_gen, mock_phone, mock_birth, mock_addr, mock_name, mock_msg):
        mock_name.get.return_value = "Ahmed123"
        mock_addr.get.return_value = "Cairo"
        mock_birth.get.return_value = "2000-01-01"
        mock_phone.get.return_value = "01000000000"
        mock_gen.get.return_value = "Male"
        
        python_project.enter_student_data()
        mock_msg.assert_called_with("Error", "Name must contain only characters and spaces.")

    @patch('python_project.messagebox.showwarning')
    @patch('python_project.full_name_entry')
    @patch('python_project.address_entry')
    @patch('python_project.birth_entry')
    @patch('python_project.phonenumber_entry')
    @patch('python_project.gender_combobox')
    def test_enter_student_invalid_phone(self, mock_gen, mock_phone, mock_birth, mock_addr, mock_name, mock_msg):
        mock_name.get.return_value = "Ahmed Ali"
        mock_addr.get.return_value = "Cairo"
        mock_birth.get.return_value = "2000-01-01"
        mock_phone.get.return_value = "0100abc0000"
        mock_gen.get.return_value = "Male"
        
        python_project.enter_student_data()
        mock_msg.assert_called_with("Error", "Phone number must contain only numbers.")

    @patch('python_project.messagebox.showwarning')
    @patch('python_project.full_name_entry')
    @patch('python_project.address_entry')
    @patch('python_project.birth_entry')
    @patch('python_project.phonenumber_entry')
    @patch('python_project.gender_combobox')
    def test_enter_student_multiple_errors(self, mock_gen, mock_phone, mock_birth, mock_addr, mock_name, mock_msg):
        mock_name.get.return_value = "Ahmed123"
        mock_addr.get.return_value = "Cairo"
        mock_birth.get.return_value = "2000-01-01"
        mock_phone.get.return_value = "abc"
        mock_gen.get.return_value = "Male"
        
        python_project.enter_student_data()
        expected_error = "Name must contain only characters and spaces.\nPhone number must contain only numbers."
        mock_msg.assert_called_with("Error", expected_error)

    @patch('python_project.sqlite3.connect')
    @patch('python_project.messagebox.showwarning')
    @patch('python_project.full_name_entry')
    @patch('python_project.address_entry')
    @patch('python_project.birth_entry')
    @patch('python_project.phonenumber_entry')
    @patch('python_project.gender_combobox')
    def test_enter_student_success(self, mock_gen, mock_phone, mock_birth, mock_addr, mock_name, mock_msg, mock_sql):
        mock_name.get.return_value = "Sara Mohamed"
        mock_addr.get.return_value = "Giza"
        mock_birth.get.return_value = "2001-05-10"
        mock_phone.get.return_value = "01111111111"
        mock_gen.get.return_value = "Female"

        python_project.enter_student_data()
        mock_msg.assert_called_with("Success", "Student 'Sara Mohamed' added successfully!")

    @patch('python_project.messagebox.showwarning')
    @patch('python_project.ID_entry')
    def test_search_empty_id(self, mock_id, mock_msg):
        mock_id.get.return_value = "   "
        python_project.search_student()
        mock_msg.assert_called_with("Warning", "Please enter Student ID first!")

    @patch('python_project.messagebox.showwarning')
    @patch('python_project.ID_entry')
    def test_search_non_numeric_id(self, mock_id, mock_msg):
        mock_id.get.return_value = "abc"
        python_project.search_student()
        mock_msg.assert_called_with("Warning", "ID must be a number!")

    @patch('python_project.result_box')
    @patch('python_project.sqlite3.connect')
    @patch('python_project.messagebox.showwarning')
    @patch('python_project.ID_entry')
    def test_search_student_not_found(self, mock_id, mock_msg, mock_sql, mock_box):
        mock_id.get.return_value = "99"
        mock_conn = MagicMock()
        mock_sql.return_value = mock_conn
        mock_conn.cursor.return_value.fetchone.return_value = None

        python_project.search_student()
        mock_msg.assert_called_with("Not Found", "Student with this ID does not exist!")

    @patch('python_project.result_box')
    @patch('python_project.sqlite3.connect')
    @patch('python_project.ID_entry')
    def test_search_student_success(self, mock_id, mock_sql, mock_box):
        mock_id.get.return_value = "1"
        mock_conn = MagicMock()
        mock_sql.return_value = mock_conn
        mock_conn.cursor.return_value.fetchone.return_value = (1, "Ali", "Cairo", "2000-01-01", "0100", "Male")

        python_project.search_student()
        mock_box.config.assert_called()

    @patch('python_project.messagebox.showerror')
    @patch('python_project.sqlite3.connect')
    @patch('python_project.ID_entry')
    def test_search_database_error(self, mock_id, mock_sql, mock_msg):
        mock_id.get.return_value = "1"
        mock_sql.side_effect = sqlite3.Error("Connection Failed")

        python_project.search_student()
        mock_msg.assert_called_with("Database Error", "Error: Connection Failed")

    @patch('python_project.messagebox.showwarning')
    @patch('python_project.ID_entry')
    def test_delete_empty_id(self, mock_id, mock_msg):
        mock_id.get.return_value = ""
        python_project.delete()
        mock_msg.assert_called_with("Warning", "Please enter Student ID first!")

    @patch('python_project.messagebox.showwarning')
    @patch('python_project.ID_entry')
    def test_delete_non_numeric_id(self, mock_id, mock_msg):
        mock_id.get.return_value = "xyz"
        python_project.delete()
        mock_msg.assert_called_with("Warning", "ID must be a number!")

    @patch('python_project.result_box')
    @patch('python_project.sqlite3.connect')
    @patch('python_project.messagebox.showwarning')
    @patch('python_project.ID_entry')
    def test_delete_student_not_found(self, mock_id, mock_msg, mock_sql, mock_box):
        mock_id.get.return_value = "50"
        mock_conn = MagicMock()
        mock_sql.return_value = mock_conn
        mock_conn.cursor.return_value.fetchone.return_value = None

        python_project.delete()
        mock_msg.assert_called_with("Not Found", "Student with this ID does not exist!")

    @patch('python_project.messagebox.showinfo')
    @patch('python_project.messagebox.askyesno')
    @patch('python_project.sqlite3.connect')
    @patch('python_project.ID_entry')
    def test_delete_cancelled_by_user(self, mock_id, mock_sql, mock_ask, mock_info):
        mock_id.get.return_value = "1"
        mock_conn = MagicMock()
        mock_sql.return_value = mock_conn
        mock_conn.cursor.return_value.fetchone.return_value = (1, "Ali", "Cairo", "2000-01-01", "0100", "Male")
        mock_ask.return_value = False

        python_project.delete()
        mock_info.assert_called_with("Cancelled", "Delete operation cancelled.")

    @patch('python_project.result_box')
    @patch('python_project.messagebox.showinfo')
    @patch('python_project.messagebox.askyesno')
    @patch('python_project.sqlite3.connect')
    @patch('python_project.ID_entry')
    def test_delete_success(self, mock_id, mock_sql, mock_ask, mock_info, mock_box):
        mock_id.get.return_value = "1"
        mock_conn = MagicMock()
        mock_sql.return_value = mock_conn
        mock_conn.cursor.return_value.fetchone.return_value = (1, "Ali", "Cairo", "2000-01-01", "0100", "Male")
        mock_ask.return_value = True

        python_project.delete()
        mock_info.assert_called_with("Success", " Student with ID 1 deleted")
        mock_box.config.assert_called_with(text="")

    @patch('python_project.messagebox.showerror')
    @patch('python_project.sqlite3.connect')
    @patch('python_project.ID_entry')
    def test_delete_database_error(self, mock_id, mock_sql, mock_msg):
        mock_id.get.return_value = "1"
        mock_sql.side_effect = sqlite3.Error("Database Locked")

        python_project.delete()
        mock_msg.assert_called_with("Database Error", "Error: Database Locked")

    @patch('python_project.messagebox.showwarning')
    @patch('python_project.full_name_entry')
    @patch('python_project.address_entry')
    @patch('python_project.birth_entry')
    @patch('python_project.phonenumber_entry')
    @patch('python_project.gender_combobox')
    def test_enter_student_name_with_spaces(self, mock_gen, mock_phone, mock_birth, mock_addr, mock_name, mock_msg):
        mock_name.get.return_value = "Mohamed Ahmed Ali Hassan"
        mock_addr.get.return_value = "Alex"
        mock_birth.get.return_value = "1999-12-12"
        mock_phone.get.return_value = "01234567890"
        mock_gen.get.return_value = "Male"
        
        python_project.enter_student_data()
        if mock_msg.called:
            self.assertNotEqual(mock_msg.call_args[0][1], "Name must contain only characters and spaces.")

    @patch('python_project.messagebox.showwarning')
    @patch('python_project.full_name_entry')
    @patch('python_project.address_entry')
    @patch('python_project.birth_entry')
    @patch('python_project.phonenumber_entry')
    @patch('python_project.gender_combobox')
    def test_enter_student_special_characters_name(self, mock_gen, mock_phone, mock_birth, mock_addr, mock_name, mock_msg):
        mock_name.get.return_value = "Ali@Ahmed"
        mock_addr.get.return_value = "Cairo"
        mock_birth.get.return_value = "2000-01-01"
        mock_phone.get.return_value = "01000000000"
        mock_gen.get.return_value = "Male"

        python_project.enter_student_data()
        mock_msg.assert_called_with("Error", "Name must contain only characters and spaces.")

    @patch('python_project.result_box')
    @patch('python_project.sqlite3.connect')
    @patch('python_project.ID_entry')
    def test_search_spaces_around_id(self, mock_id, mock_sql, mock_box):
        mock_id.get.return_value = "  5  "
        mock_conn = MagicMock()
        mock_sql.return_value = mock_conn
        mock_conn.cursor.return_value.fetchone.return_value = (5, "Omar", "Giza", "2002-02-02", "0111", "Male")

        python_project.search_student()
        mock_box.config.assert_called()

    @patch('python_project.messagebox.showwarning')
    @patch('python_project.ID_entry')
    def test_delete_id_with_negative_number(self, mock_id, mock_msg):
        mock_id.get.return_value = "-5"
        python_project.delete()
        mock_msg.assert_called_with("Warning", "ID must be a number!")

    @patch('python_project.messagebox.showwarning')
    @patch('python_project.gender_combobox')
    @patch('python_project.phonenumber_entry')
    @patch('python_project.birth_entry')
    @patch('python_project.address_entry')
    @patch('python_project.full_name_entry')
    def test_enter_student_spaces_only_fields(self, mock_name, mock_addr, mock_birth, mock_phone, mock_gen, mock_msg):
        mock_name.get.return_value = "   "
        mock_addr.get.return_value = ""
        mock_birth.get.return_value = ""
        mock_phone.get.return_value = ""
        mock_gen.get.return_value = ""

        python_project.enter_student_data()
        mock_msg.assert_called_with("Error", "All fields are required.")

    @patch('python_project.messagebox.showwarning')
    @patch('python_project.full_name_entry')
    @patch('python_project.address_entry')
    @patch('python_project.birth_entry')
    @patch('python_project.phonenumber_entry')
    @patch('python_project.gender_combobox')
    def test_enter_student_phone_with_spaces(self, mock_gen, mock_phone, mock_birth, mock_addr, mock_name, mock_msg):
        mock_name.get.return_value = "Hassan"
        mock_addr.get.return_value = "Cairo"
        mock_birth.get.return_value = "2000-01-01"
        mock_phone.get.return_value = "0100 000 0000"
        mock_gen.get.return_value = "Male"

        python_project.enter_student_data()
        mock_msg.assert_called_with("Error", "Phone number must contain only numbers.")


if __name__ == "__main__":
    unittest.main()