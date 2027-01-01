# -*- coding: utf-8 -*-
##############################################################################
#
#    Odoo SA, Open Source Management Solution, third party addon
#    Copyright (C) 2022- Vertel AB (<https://vertel.se>).
#    Copyright (C) 2026 Arvas International AB.
#    Modified by Arvas International AB, June-October 2026: ported to Odoo 19.0.
#    See README.md. Original: https://github.com/vertelab/odoo-property
#
#    This program is free software: you can redistribute it and/or modify
#    it under the terms of the GNU Affero General Public License as
#    published by the Free Software Foundation, either version 3 of the
#    License, or (at your option) any later version.
#
#    This program is distributed in the hope that it will be useful,
#    but WITHOUT ANY WARRANTY; without even the implied warranty of
#    MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
#    GNU Affero General Public License for more details.
#
#    You should have received a copy of the GNU Affero General Public License
#    along with this program. If not, see <http://www.gnu.org/licenses/>.
#
##############################################################################

{
    'name': 'Property: Building',
    'version': '19.0.0.0.0',
    # Version ledger: 14.0 = Odoo version. 1 = Major. Non regressionable code. 2 = Minor. New features that are regressionable. 3 = Bug fixes
    'summary': 'Adds new variables to property model, useful for buildings.',
    # Categories can be used to filter modules in modules listing
    # Check https://github.com/odoo/odoo/blob/14.0/odoo/addons/base/data/ir_module_category_data.xml
    # for the full list
    'category': 'Sales',
    'description': """
    Adds new variables to property model, useful for buildings.
    """,
    #'sequence': '1',
    'author': 'Vertel AB',
    'website': 'https://github.com/FredrikArvas/odoo-property/tree/19.0/property_building',
    'images': ['static/description/banner.png'], # 560x280 px.
    'license': 'AGPL-3',
    'contributor': '',
    'maintainer': 'Arvas International AB',
    'repository': 'https://github.com/FredrikArvas/odoo-property',
    # Any module necessary for this one to work correctly

    "application": False,
    "installable": True,
    'depends': ['property_mgmt', 'uom'],
    "data": [
        "views/property_building.xml",
        "security/ir.model.access.csv",
    ],
}
# vim:expandtab:smartindent:tabstop=4:softtabstop=4:shiftwidth=4:
