import csv
import io

from odoo import http
from odoo.http import request


class GadsFeed(http.Controller):
    """CSV for Google Ads > Conversions > Uploads > Schedules (HTTPS source).
    Set system parameter starke.gads_token, then use /starke/gads_conversions.csv?token=<value>"""

    @http.route("/starke/gads_conversions.csv", type="http", auth="public", csrf=False)
    def feed(self, token="", **kw):
        expected = request.env["ir.config_parameter"].sudo().get_param("starke.gads_token")
        if not expected or token != expected:
            return request.not_found()
        leads = request.env["crm.lead"].sudo().search([
            ("gclid", "!=", False), ("stage_id.is_won", "=", True), ("date_closed", "!=", False)])
        out = io.StringIO()
        w = csv.writer(out)
        w.writerow(["Google Click ID", "Conversion Name", "Conversion Time",
                    "Conversion Value", "Conversion Currency"])
        for l in leads:
            w.writerow([l.gclid, "PO Won", l.date_closed.strftime("%Y-%m-%d %H:%M:%S+0000"),
                        l.expected_revenue, l.company_currency.name or "INR"])
        return request.make_response(out.getvalue(), headers=[("Content-Type", "text/csv")])
