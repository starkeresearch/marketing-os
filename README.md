# Starke Marketing Automation (Odoo 19) - setup

1. Copy `starke_marketing` into your addons path, Apps > Update Apps List, install.
2. Website > Configuration > Settings > Custom Code (head), paste:
   <script>(function(){var m=location.search.match(/[?&]gclid=([^&]+)/);if(m)document.cookie="starke_gclid="+m[1]+";path=/;max-age=7776000;SameSite=Lax";})();</script>
   Build the RFQ page with the website form action "Create an Opportunity". UTM source, medium and campaign are captured by Odoo itself.
3. Settings > Technical > System Parameters: create `starke.gads_token` with a long random value.
4. Google Ads > Goals > Conversions > Uploads > Schedules: add an HTTPS source
   https://YOUR-ODOO/starke/gads_conversions.csv?token=YOUR_TOKEN  (create a conversion action named "PO Won").
5. Mark a lead's stage as Won when the customer PO is received; it flows to Google Ads on the next scheduled fetch.

Test on a staging database first. The form view inherits after the Salesperson field; adjust the XPath if your form is customised.

# n8n workflows (starke-n8n-workflows.json)
Import via n8n > Import from file, then attach credentials: Gmail, Odoo, and an Anthropic API key (header x-api-key).
A) RFQ email -> Claude extracts product, size, quantity, application -> Odoo CRM lead.
B) Every Monday -> Claude drafts 3 posts (keyword + direct answer first) -> emailed to you for approval.
Add your Buffer or Odoo Social step after approval in B.
