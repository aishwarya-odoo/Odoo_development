from odoo import fields, models


class SchoolTeacher(models.Model):
    _name = "school.teacher"
    _inherit = ["dev.school.notes", "mail.thread", "mail.activity.mixin"]
    _description = "School Teacher"

    name = fields.Char(
        string="Teacher Name",
        required=True,
        tracking=True,
    )

    age = fields.Integer(string="Age", tracking=True)

    department = fields.Char(
        string="Department",
        tracking=True,
    )

