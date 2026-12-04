from odoo import fields, models

class ResPartner(models.Model):
    _inherit = 'res.partner'

    contract_reference = fields.Char(string="Contract Reference")