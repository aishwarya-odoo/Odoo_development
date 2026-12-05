from odoo import fields, models


class SchoolStudent(models.Model):
    _name = "school.student"
    _inherit = ["mail.thread", "mail.activity.mixin"]
    _description = "Student"
    _rec_name = "roll_no"
    _order = "name desc"

    name = fields.Char(string="Name", required=True, tracking=True)
    roll_no = fields.Char(string="Roll No", required=True, tracking=True)
    age = fields.Integer(string="Age")
    gender = fields.Selection(
        [("male", "Male"), ("female", "Female"), ("other", "Other")],
        string="Gender",
    )
    grade = fields.Selection(
        [
            ("1", "Grade 1"),
            ("2", "Grade 2"),
            ("3", "Grade 3"),
            ("4", "Grade 4"),
            ("5", "Grade 5"),
        ],
        string="Grade",
        tracking=True,
    )
    gpa = fields.Float(string="GPA", tracking=True)
    state = fields.Selection(
        [
            ("draft", "Applied"),
            ("enrolled", "Enrolled"),
            ("graduated", "Graduated"),
        ],
        string="Status",
        default="draft",
        tracking=True,
    )
    parent_id = fields.Many2one(
        "res.partner", string="Parent / Guardian", tracking=True
    )
    emergency_contact_ids = fields.Many2many(
        "res.partner", string="Emergency Contacts"
    )
    book_ids = fields.One2many("school.student.book", "student_id", string="Books")
    notes_student = fields.Text(string="Notes for Student")

    def action_confirm_admission(self):
        for record in self:
            record.state = "enrolled"

    def action_mark_graduated(self):
        for record in self:
            record.state = "graduated"

    def action_reset_to_applied(self):
        for record in self:
            record.state = "draft"