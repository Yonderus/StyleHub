# -*- coding: utf-8 -*-
from datetime import timedelta

from odoo import models, fields, api
from odoo.exceptions import ValidationError


# Modelo principal de citas.
class StylehubCita(models.Model):
    _name = "stylehub.cita"
    _description = "Cita de StyleHub"
    _order = "fecha_inicio desc"
    _rec_name = "referencia"

    # Datos principales de la cita.
    referencia = fields.Char(string="Referencia", compute="_compute_referencia", store=True)
    cliente_id = fields.Many2one("res.partner", string="Cliente", required=True)
    estilista_id = fields.Many2one(
        "stylehub.estilista", string="Estilista", required=True
    )
    fecha_inicio = fields.Datetime(string="Inicio", required=True)
    fecha_fin = fields.Datetime(string="Fin", compute="_compute_fecha_fin", store=True)
    duracion_horas = fields.Float(
        string="Duracion (h)", compute="_compute_duracion_horas", store=True
    )
    linea_ids = fields.One2many(
        "stylehub.cita.linea",
        "cita_id",
        string="Servicios",
    )
    total = fields.Monetary(
        string="Total",
        compute="_compute_total",
        store=True,
        currency_field="moneda_id",
    )
    moneda_id = fields.Many2one(
        "res.currency",
        string="Moneda",
        default=lambda self: self.env.company.currency_id,
        readonly=True,
    )
    # Estado del proceso de la cita.
    estado = fields.Selection(
        [
            ("draft", "Borrador"),
            ("confirmed", "Confirmada"),
            ("done", "Realizada"),
            ("cancel", "Cancelada"),
        ],
        string="Estado",
        default="draft",
        required=True,
        copy=False,
    )

    @api.depends("cliente_id", "fecha_inicio")
    def _compute_referencia(self):
        # Genera una referencia simple con cliente y fecha.
        for cita in self:
            if cita.cliente_id and cita.fecha_inicio:
                fecha_inicio = fields.Datetime.to_string(cita.fecha_inicio)
                cita.referencia = f"{cita.cliente_id.name} - {fecha_inicio}"
            else:
                cita.referencia = ""

    @api.depends("linea_ids.duracion_horas")
    def _compute_duracion_horas(self):
        for cita in self:
            # Suma la duracion de todas las lineas de servicio.
            duracion_total = 0.0
            for linea in cita.linea_ids:
                duracion_total += linea.duracion_horas
            cita.duracion_horas = duracion_total

    @api.depends("fecha_inicio", "duracion_horas")
    def _compute_fecha_fin(self):
        # Calcula el fin de la cita usando la duracion total.
        for cita in self:
            if cita.fecha_inicio:
                cita.fecha_fin = cita.fecha_inicio + timedelta(
                    hours=cita.duracion_horas or 0.0
                )
            else:
                cita.fecha_fin = False

    @api.depends("linea_ids.subtotal")
    def _compute_total(self):
        for cita in self:
            # Total de todos los subtotales.
            total = 0.0
            for linea in cita.linea_ids:
                total += linea.subtotal
            cita.total = total

    @api.constrains("fecha_inicio", "fecha_fin", "estilista_id", "estado")
    def _check_solapamiento(self):
        # Evita que un estilista tenga dos citas solapadas.
        for cita in self:
            if cita.estado == "cancel":
                continue
            cita_solapada = self.search(
                [
                    ("id", "!=", cita.id),
                    ("estilista_id", "=", cita.estilista_id.id),
                    ("estado", "!=", "cancel"),
                    ("fecha_inicio", "<", cita.fecha_fin),
                    ("fecha_fin", ">", cita.fecha_inicio),
                ],
                limit=1,
            )
            if cita_solapada:
                raise ValidationError(
                    "El estilista ya tiene una cita en ese horario."
                )

    @api.constrains("linea_ids", "duracion_horas", "fecha_inicio", "fecha_fin")
    def _check_reglas_basicas(self):
        # Validaciones basicas para evitar citas incoherentes.
        for cita in self:
            if not cita.linea_ids:
                raise ValidationError(
                    "La cita debe tener al menos un servicio."
                )
            if (cita.duracion_horas or 0.0) <= 0.0:
                raise ValidationError(
                    "La duracion debe ser mayor que 0."
                )
            if cita.fecha_inicio and cita.fecha_fin:
                if cita.fecha_fin <= cita.fecha_inicio:
                    raise ValidationError(
                        "La fecha de fin debe ser posterior al inicio."
                    )

    # Acciones de botones del formulario.
    def action_confirmar(self):
        # Cambia el estado a confirmada.
        self.write({"estado": "confirmed"})

    def action_realizar(self):
        # Cambia el estado a realizada.
        self.write({"estado": "done"})

    def action_cancelar(self):
        # Cambia el estado a cancelada.
        self.write({"estado": "cancel"})

    def action_reabrir(self):
        # Vuelve a borrador.
        self.write({"estado": "draft"})

    @api.onchange("estilista_id")
    def _onchange_estilista_id(self):
        if not self.estilista_id or not self.estilista_id.especialidad_ids:
            return {"domain": {"linea_ids.servicio_id": []}}
        return {
            "domain": {
                "linea_ids.servicio_id": [
                    "|",
                    ("especialidad_ids", "=", False),
                    ("especialidad_ids", "in", self.estilista_id.especialidad_ids.ids),
                ]
            }
        }


# Modelo de lineas de servicios dentro de una cita.
class StylehubLineaCita(models.Model):
    _name = "stylehub.cita.linea"
    _description = "Linea de servicio"

    # Cada linea representa un servicio dentro de una cita.
    cita_id = fields.Many2one(
        "stylehub.cita",
        string="Cita",
        required=True,
        ondelete="cascade",
    )
    # Especialidades del estilista de la cita (para filtrar servicios).
    estilista_especialidad_ids = fields.Many2many(
        related="cita_id.estilista_id.especialidad_ids",
        readonly=True,
        store=False,
    )
    servicio_id = fields.Many2one(
        "stylehub.servicio", string="Servicio", required=True
    )
    cantidad = fields.Float(string="Cantidad", default=1.0)
    precio_unitario = fields.Monetary(
        string="Precio",
        currency_field="moneda_id",
    )
    duracion_horas = fields.Float(
        string="Duracion (h)", compute="_compute_duracion_horas", store=True
    )
    subtotal = fields.Monetary(
        string="Subtotal",
        compute="_compute_subtotal",
        store=True,
        currency_field="moneda_id",
    )
    moneda_id = fields.Many2one(
        "res.currency",
        related="cita_id.moneda_id",
        readonly=True,
        store=True,
    )

    @api.onchange("servicio_id")
    def _onchange_servicio_id(self):
        # Al elegir un servicio, copia su precio.
        for linea in self:
            if linea.servicio_id:
                linea.precio_unitario = linea.servicio_id.precio

    @api.depends("servicio_id", "cantidad")
    def _compute_duracion_horas(self):
        for linea in self:
            duracion_servicio = (
                linea.servicio_id.duracion_horas if linea.servicio_id else 0.0
            )
            cantidad = linea.cantidad or 0.0
            linea.duracion_horas = duracion_servicio * cantidad

    @api.depends("precio_unitario", "cantidad")
    def _compute_subtotal(self):
        for linea in self:
            precio = linea.precio_unitario or 0.0
            cantidad = linea.cantidad or 0.0
            linea.subtotal = precio * cantidad

    @api.constrains("cantidad", "precio_unitario")
    def _check_cantidad_y_precio(self):
        for linea in self:
            if (linea.cantidad or 0.0) <= 0.0:
                raise ValidationError(
                    "La cantidad debe ser mayor que 0."
                )
            if (linea.precio_unitario or 0.0) < 0.0:
                raise ValidationError(
                    "El precio no puede ser negativo."
                )
