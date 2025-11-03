###################################################################################
#
#    Copyright (C) 2018 ANSIS Pte Ltd
#
#    This program is free software: you can redistribute it and/or modify
#    it under the terms of the GNU Affero General Public License as
#    published by the Free Software Foundation, either version 3 of the
#    License, or (at your option) any later version.
#
#    This program is distributed in the hope that it will be useful,
#    but WITHOUT ANY WARRANTY; without even the implied warranty of
#    MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
#    GNU Affero General Public License for more details.
#
#    You should have received a copy of the GNU Affero General Public License
#    along with this program. If not, see <http://www.gnu.org/licenses/>.
#
###################################################################################

{
    'name': 'SG ANSIS',
    'summary': 'ANSIS Pte Ltd',
    'version': '18.0.1.0.0',
    'category': 'Extra',
    'license': 'LGPL-3',
    'author': 'ANSIS Pte Ltd',
    'website': 'https://www.ansis.com.sg',
    'contributors': [
        'Willy <odoo@ansis.com.sg>',
    ],
    'depends': [
        'web', 'account'
    ],
    'data': [
        # 'views/report/external_layout.xml',
        # 'views/report/partner_statement.xml',
        'views/report/invoice_report.xml',
    ],
    'images': [
        'static/description/banner.png'
    ],
    'external_dependencies': {
        'python': [],
        'bin': [],
    },
    'application': False,
    'installable': True,
    'auto_install': False,
}
