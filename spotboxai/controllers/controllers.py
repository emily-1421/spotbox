# -*- coding: utf-8 -*-
# from odoo import http


# class Spotboxai(http.Controller):
#     @http.route('/spotboxai/spotboxai', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/spotboxai/spotboxai/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('spotboxai.listing', {
#             'root': '/spotboxai/spotboxai',
#             'objects': http.request.env['spotboxai.spotboxai'].search([]),
#         })

#     @http.route('/spotboxai/spotboxai/objects/<model("spotboxai.spotboxai"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('spotboxai.object', {
#             'object': obj
#         })

