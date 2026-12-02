from odoo import api, fields, models
from odoo.http import request


class CrmLead(models.Model):
    _inherit = "crm.lead"

    gclid = fields.Char("Google Click ID", index=True, copy=False)

    @api.model_create_multi
    def create(self, vals_list):
        # Website RFQ forms: pick GCLID from the cookie set by the head snippet (see README)
        cookie = ""
        try:
            cookie = request.httprequest.cookies.get("starke_gclid", "") if request else ""
        except RuntimeError:
            pass
        for vals in vals_list:
            if cookie and not vals.get("gclid"):
                vals["gclid"] = cookie
        return super().create(vals_list)
