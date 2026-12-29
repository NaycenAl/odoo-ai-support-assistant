from odoo import fields, models


class SupportTicket(models.Model):
    _name = "support.ticket"
    _description = "Ticket de support"
    _order = "create_date desc"

    name = fields.Char(string="Sujet", required=True)
    description = fields.Text(string="Demande du client", required=True)
    state = fields.Selection(
        [("new", "Nouveau"), ("replied", "Répondu"), ("closed", "Clôturé")],
        default="new",
        string="Statut",
    )
    customer_email = fields.Char(string="Email", required=True)
    category = fields.Selection([("facturation", 'Facturation'), ("technique", 'Technique'), ("autre", 'Autre')], string="Category")
    priority = fields.Selection([("normale", "Normal"), ("haute", "Haute")], string="Priorité")
    ai_summary= fields.Text(string="Ai Summary", readonly=True)
    ai_reply = fields.Text(string="Ai Reply")
