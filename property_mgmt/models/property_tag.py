from odoo import fields, models


class PropertyTag(models.Model):
    _name = 'property.tag'
    _description = 'Property Tag'

    name = fields.Char(string='Tag', required=True, help='Name of the tag')

    _tag_name_uniq = models.Constraint(
        'unique (name)',
        'Tag name already exists!',
    )
