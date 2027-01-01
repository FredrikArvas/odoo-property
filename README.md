# odoo-property (Odoo 19.0)

Property management modules for Odoo 19.0.

## Origin

These modules are a modified version of
[vertelab/odoo-property](https://github.com/vertelab/odoo-property),
Copyright (C) 2022- Vertel AB. They were ported to Odoo 19.0 and adapted by
Arvas International AB. Vertel does not maintain this version.

`property_external_map` also contains code derived from `partner_external_map` in
[OCA/partner-contact](https://github.com/OCA/partner-contact),
Copyright Akretion and Tecnativa.

## Changes from the original (June-October 2026)

| Module | Changes |
|---|---|
| all | Manifest version, website, maintainer and repository |
| `property_mgmt` | Odoo 19 fixes (group, search view and constraint definitions, `auto_join` removed); added partner roles; Swedish partner tab |
| `property_project` | Updated view inheritance for Odoo 19 |
| `property_external_map` | Dependency on `partner_external_map` removed; opens Google Maps directly |
| `property_building` | Contract integration removed |
| `property_helpdesk` | Manifest only |
| `property_maintanance` | Manifest only |

The commit history has the details.

## License

GNU Affero General Public License v3.0 or later, see [LICENSE](LICENSE).
If you use a modified version over a network, section 13 of the license requires
you to offer its source code to those users.
