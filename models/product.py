from odoo import models, fields


class CustomItem(models.Model):
    _name = 'custom.item'
    _description = 'Custom Item'

    name = fields.Char(string='Item Name', required=True)
    item_code = fields.Char(string='Item Code')
    quantity = fields.Integer(string='Quantity')
    price = fields.Float(string='Price')
