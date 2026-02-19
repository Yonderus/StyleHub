# -*- coding: utf-8 -*-
{
    # Nombre del modulo que se muestra en Odoo.
    "name": "Style Module",
    # Version del modulo.
    "version": "1.0",
    # Modulos requeridos para que este funcione.
    "depends": ["base"],
    # Autor del modulo.
    "author": "Javier Gisbert Talboom",
    # Archivos XML/CSV que se cargan al instalar el modulo.
    "data": [
        "security/ir.model.access.csv",
        "views/stylehub_estilista_views.xml",
        "views/stylehub_servicio_views.xml",
        "views/stylehub_cita_views.xml",
        "views/stylehub_contacto_views.xml",
        "views/stylehub_menus.xml",
    ],
    # Indica si aparece como aplicacion en el menu principal.
    "application": True,
}