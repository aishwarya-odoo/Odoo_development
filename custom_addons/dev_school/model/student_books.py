from odoo import fields, models


class SchoolStudentBook(models.Model):
    _name = "school.student.book"
    _description = "Student Book"

    name = fields.Char(string="Book Name", required=True)
    author = fields.Char(string="Author")
    book_code = fields.Char(string="Book Code")
    issue_date = fields.Date(string="Issue Date")
    return_date = fields.Date(string="Return Date")
    student_id = fields.Many2one(
        "school.student", string="Student", ondelete="cascade"
    )
    notes_student = fields.Text(string="Notes for Student")
