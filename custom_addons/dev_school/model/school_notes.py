from odoo import fields, models


class DevSchoolNotes(models.Model):
    _name = "dev.school.notes"
    _description = "School Notes"

    note = fields.Text(string="Note")
    date = fields.Date(string="Date", default=fields.Date.today)