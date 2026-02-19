# -*- coding: utf-8 -*-
from odoo import models, fields, api
from odoo.exceptions import ValidationError


# Modelo que representa un servicio ofrecido en StyleHub.
class StylehubServicio(models.Model):
    _name = "stylehub.servicio"
    _description = "Servicio de StyleHub"
    _order = "nombre"
    _rec_name = "nombre"

    # Datos principales del servicio.
    nombre = fields.Char(string="Nombre", required=True)
    # Especialidades relacionadas con el servicio.
    especialidad_ids = fields.Many2many(
        "stylehub.especialidad",
        string="Especialidades",
    )
    precio = fields.Monetary(
        string="Precio",
        required=True,
        default=0.0,
        currency_field="moneda_id",
    )
    duracion_horas = fields.Float(string="Duracion (h)", default=1.0)
    activo = fields.Boolean(string="Activo", default=True)
    # Moneda usada para el precio.
    moneda_id = fields.Many2one(
        "res.currency",
        string="Moneda",
        default=lambda self: self.env.company.currency_id,
        readonly=True,
    )

    @api.constrains("duracion_horas", "precio", "especialidad_ids")
    def _check_servicio_constraints(self):
        for servicio in self:
            if servicio.duracion_horas <= 0:
                raise ValidationError("La duracion debe ser mayor que 0.")
            if servicio.precio <= 0:
                raise ValidationError("El precio debe ser mayor que 0.")
            if not servicio.especialidad_ids:
                raise ValidationError("Debe asignar al menos una especialidad.")
