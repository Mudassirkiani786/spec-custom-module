from odoo import models, fields


class ProductTemplate(models.Model):
    _inherit = 'product.template'

    internal_note = fields.Char(string='Internal Note')
