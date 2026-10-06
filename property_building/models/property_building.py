import logging
from odoo import models, fields, api, _

_logger = logging.getLogger(__name__)

AREA = 'Area'
HECTARE = 'Hectare'


def _get_hectare(env):
    return env["uom.uom"].sudo().search([('name', '=', HECTARE)], limit=1).id


class PropertyBuilding(models.Model):
    _inherit = 'property.property'

    area_type = fields.Selection(
        [
            ('apartment',   'Apartment'),
            ('commercial',  'Commercial'),
            ('garage',      'Garage'),
            ('industry',    'Industry'),
            ('office',      'Office'),
            ('parking',     'Parking'),
            ('public',      'Public Service'),
            ('residential', 'Residential'),
            ('storage',     'Storage space'),
            ('other',       'Other'),
        ],
        string="Area Type",
        required=True,
        default="other",
    )

    access_codes    = fields.Text(string="Access code for properties")
    bathrooms       = fields.Integer(string="Bathrooms")
    charging_posts  = fields.Integer(string="Charging posts", default=0)
    district        = fields.Char(string="District")
    employees       = fields.Integer(string="Employees")
    floor           = fields.Char(string="Floor")
    garage_spaces   = fields.Integer(string="Garage spaces", default=0)
    kitchens        = fields.Integer(string="Kitchen")
    object_id       = fields.Char(string="Object ID")
    project_number  = fields.Char(string="Project number")
    parking_spaces  = fields.Integer(string="Parking spaces", default=0)
    price           = fields.Float(string="Price")
    property_state_id = fields.Many2one(
        comodel_name='res.country.state',
        string='State',
        domain=[('country_id.phone_code', '=', '46')],
    )
    bedrooms        = fields.Integer(string="Bedrooms")
    rooms           = fields.Integer(string="Rooms")
    workplaces      = fields.Integer(string="Workplaces")

    size_uom = fields.Many2one(
        comodel_name="uom.uom",
        default=lambda self: self.env["uom.uom"].sudo().search(
            [('name', '=', HECTARE)], limit=1
        ).id,
    )
