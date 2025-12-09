from odoo import fields, models
from datetime import timedelta
from odoo.tools import date_utils

# Me ha ajudat la IA
class EstateProperty(models.Model):
    _name = "estate.property"
    _description = "Propiedad inmobiliaria"

    name = fields.Char(required=True)
    description = fields.Text()
    postcode = fields.Char()

    date_availability = fields.Date(
        copy=False,
        default=lambda self: date_utils.add(fields.Date.today(), months=3)
    )

    expected_price = fields.Float(required=True)

    selling_price = fields.Float(
        readonly=True,
        copy=False
    )

    bedrooms = fields.Integer(default=2)
    living_area = fields.Integer()
    facades = fields.Integer()
    garage = fields.Boolean()
    garden = fields.Boolean()
    garden_area = fields.Integer()

    garden_orientation = fields.Selection([
        ('norte', 'Norte'),
        ('sur', 'Sur'),
        ('este', 'Este'),
        ('oeste', 'Oeste')
    ])

    active = fields.Boolean(default=True)

    state = fields.Selection([
        ('nuevo', 'Nuevo'),
        ('oferta', 'Oferta recibida'),
        ('aceptada', 'Oferta aceptada'),
        ('vendida', 'Vendida'),
        ('cancelada', 'Cancelada')
    ], required=True, copy=False, default='nuevo')

