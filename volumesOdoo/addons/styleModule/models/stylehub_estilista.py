# -*- coding: utf-8 -*-
from odoo import models, fields, api
from odoo.exceptions import ValidationError


# Modelo que representa a cada estilista.
class StylehubEstilista(models.Model):
    _name = "stylehub.estilista"
    _description = "Estilista de StyleHub"
    _rec_name = "nombre"

    # Datos basicos del estilista.
    nombre = fields.Char(string="Nombre del Estilista", required=True)
    # Especialidades que puede realizar el estilista.
    especialidad_ids = fields.Many2many(
        "stylehub.especialidad",
        string="Especialidades",
    )
    
    activo = fields.Boolean(string="Activo", default=True)
    imagen = fields.Image(string="Foto de Perfil")

    @api.constrains("especialidad_ids")
    def _check_especialidades_obligatorias(self):
        for estilista in self:
            if not estilista.especialidad_ids:
                raise ValidationError(
                    "El estilista debe tener al menos una especialidad asignada."
                )