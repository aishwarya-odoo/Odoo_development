from odoo import models, fields

class SaleInformation(models.Model):
    _name = "sale.information"
    _description = "Sale Information"

    _inherits = {
        "res.partner": "partner_id",
        "sale.order": "order_id",
    }

    partner_id = fields.Many2one(
        "res.partner",
        required=True,
        ondelete="cascade",
    )

    order_id = fields.Many2one(
        "sale.order",
        required=True,
        ondelete="cascade",
    )

    def action_open_partner(self):
        self.ensure_one()
        return {
            "type": "ir.actions.act_window",
            "name": "Contact",
            "res_model": "res.partner",
            "view_mode": "form",
            "res_id": self.partner_id.id,
            "target": "current",
        }

    def action_open_sale_order(self):
        self.ensure_one()
        return {
            "type": "ir.actions.act_window",
            "name": "Sales Order",
            "res_model": "sale.order",
            "view_mode": "form",
            "res_id": self.order_id.id,
            "target": "current",
        }
