{
    'name': 'Custom Item Management',
    'version': '17.0.1.0.0',
    'category': 'Inventory',
    'summary': 'Custom Item Management Module',
    'depends': ['base', 'product'],
    'data': [
    'security/ir.model.access.csv',
    'views/custom_item_views.xml',
],
    'installable': True,
    'application': True,
}
