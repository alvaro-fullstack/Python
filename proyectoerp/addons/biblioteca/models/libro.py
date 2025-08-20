from odoo import models, fields # type: ignore

class Libro(models.Model):
    _name = 'biblioteca.libro'
    _description = 'Libro de la biblioteca'

    name = fields.Char(string='Título', required=True)
    autor = fields.Char(string='Autor')
    fecha_publicacion = fields.Date(string='Fecha de publicación')
    disponible = fields.Boolean(string='Disponible', default=True)
