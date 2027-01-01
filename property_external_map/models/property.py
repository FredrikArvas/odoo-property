# Copyright 2015-2016 Akretion (Alexis de Lattre <alexis.delattre@akretion.com>)
# Copyright 2016 Pedro M. Baeza <pedro.baeza@tecnativa.com>
# Copyright 2022- Vertel AB (<https://vertel.se>)
# Copyright 2026 Arvas International AB (modified June 2026)
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).
# Parts derived from OCA/partner-contact, module partner_external_map.
import logging

from odoo import _, api, models, fields
from odoo.exceptions import UserError

logger = logging.getLogger(__name__)


class PropertyProperty(models.Model):
    _inherit = 'property.property'

    latitude = fields.Char(string='Geo Latitude')
    longitude = fields.Char(string='Geo Longitude')

    property_lat_rt90 = fields.Char(string='Lat RT90', readonly=False)
    property_long_rt90 = fields.Char(string='Long RT90', readonly=False)
    property_lat_sweref99 = fields.Char(string='Lat SWEREF99', readonly=False)
    property_long_sweref99 = fields.Char(string='Long SWEREF99', readonly=False)
    property_lat_wgs8 = fields.Char(string='Lat WGS8', readonly=False)
    property_long_wgs8 = fields.Char(string='Long WGS8', readonly=False)

    @api.model
    def _geo_localize(self, street='', zip='', city='', state='', country=''):
        geo_obj = self.env['base.geocoder']
        search = geo_obj.geo_query_address(street=street, zip=zip, city=city, state=state, country=country)
        result = geo_obj.geo_find(search, force_country=country)
        if result is None:
            search = geo_obj.geo_query_address(city=city, state=state, country=country)
            result = geo_obj.geo_find(search, force_country=country)
        return result

    def geo_localize(self):
        for record in self.with_context(lang='en_US'):
            result = self._geo_localize(record.street,
                                        record.zip,
                                        record.city,
                                        record.state_id.name,
                                        record.country_id.name)
            if result:
                record.write({
                    'latitude': result[0],
                    'longitude': result[1],
                })
        return True

    def _address_as_string(self):
        self.ensure_one()
        addr = []
        if self.street:
            addr.append(self.street)
        if self.street2:
            addr.append(self.street2)
        if self.city:
            addr.append(self.city)
        if self.state_id:
            addr.append(self.state_id.name)
        if self.country_id:
            addr.append(self.country_id.name)
        if not addr:
            raise UserError(_("Address missing on property '%s'.") % self.name)
        return " ".join(addr)

    def open_map(self):
        self.ensure_one()
        if self.latitude and self.longitude:
            url = "https://www.google.com/maps?q=%.5f,%.5f" % (
                float(self.latitude), float(self.longitude)
            )
        elif self.city:
            import urllib.parse
            url = "https://www.google.com/maps/search/?api=1&query=" + urllib.parse.quote(
                self._address_as_string()
            )
        else:
            raise UserError(_("No address or coordinates available for this property."))
        return {
            "type": "ir.actions.act_url",
            "url": url,
            "target": "new",
        }
