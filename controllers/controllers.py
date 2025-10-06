# -*- coding: utf-8 -*-
# from odoo import http


# class imsarHeader(http.Controller):
#     @http.route('/imsar_header/imsar_header', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/imsar_header/imsar_header/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('vsdsdita_header.listing', {
#             'root': '/imsar_header/imsar_header',
#             'objects': http.request.env['imsar_header.imsar_header'].search([]),
#         })

#     @http.route('/imsar_header/imsar_header/objects/<model("imsar_header.imsar_header"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('imsar_header.object', {
#             'object': obj
#         })

