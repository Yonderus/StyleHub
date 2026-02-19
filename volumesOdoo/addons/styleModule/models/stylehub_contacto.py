# -*- coding: utf-8 -*-
from odoo import models, fields, api


# Extension del contacto para datos de StyleHub.
class ResPartner(models.Model):
    _inherit = "res.partner"

    # Relacion con las citas del cliente.
    stylehub_cita_ids = fields.One2many(
        "stylehub.cita",
        "cliente_id",
        string="Citas StyleHub",
    )
    # Contador de citas realizadas.
    stylehub_cita_realizada_cantidad = fields.Integer(
        string="Citas realizadas",
        compute="_compute_stylehub_cita_realizada",
        store=True,
    )
    # Marca al cliente como VIP segun el numero de citas realizadas.
    stylehub_es_vip = fields.Boolean(
        string="Cliente VIP",
        compute="_compute_stylehub_es_vip",
        store=True,
    )

    @api.depends("stylehub_cita_ids.estado")
    def _compute_stylehub_cita_realizada(self):
        for cliente in self:
            # Cuenta las citas en estado realizada.
            contador = 0
            for cita in cliente.stylehub_cita_ids:
                if cita.estado == "done":
                    contador += 1
            cliente.stylehub_cita_realizada_cantidad = contador

    @api.depends("stylehub_cita_realizada_cantidad")
    def _compute_stylehub_es_vip(self):
        for cliente in self:
            # Marca como VIP si tiene 5 o mas citas realizadas.
            cliente.stylehub_es_vip = cliente.stylehub_cita_realizada_cantidad >= 5
