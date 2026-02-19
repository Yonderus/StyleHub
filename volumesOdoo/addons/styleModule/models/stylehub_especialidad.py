# -*- coding: utf-8 -*-
from odoo import models, fields


# Modelo de especialidades para estilistas y servicios.
class StylehubEspecialidad(models.Model):
    _name = "stylehub.especialidad"
    _description = "Especialidad de StyleHub"
    _order = "nombre"
    _rec_name = "nombre"

    # Nombre de la especialidad.
    nombre = fields.Char(string="Nombre", required=True)
